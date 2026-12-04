// เอกสารอ้างอิงทางกฎหมาย (Official Legal Document) ของมาตราหนึ่ง
// ใช้ข้อมูลจริงที่มีอยู่แล้วเท่านั้น: เชิงอรรถราชกิจจานุเบกษาในตัวบทกฤษฎีกา + ทะเบียน official-sources.json
// ไม่สร้าง URL เอง: ลิงก์ PDF มาจากทะเบียน (ต้องเป็น *.go.th และมีวันที่ตรวจ) เท่านั้น
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseGazette, thToArabic, titleInfo, DOC_TYPES } from './parse.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
let REG = null;
function registry() {
  if (REG) return REG;
  try { REG = JSON.parse(fs.readFileSync(path.join(__dirname, 'official-sources.json'), 'utf8')).laws || {}; }
  catch { REG = {}; }
  return REG;
}
const GOV = /^https:\/\/([a-z0-9-]+\.)*go\.th\//i;
const okUrl = u => typeof u === 'string' && GOV.test(u) && u.length < 600;
const baseOf = t => String(t).replace(/\s*\(\s*ฉบับ\s*Update\s*ล่าสุด\s*\)/i, '').replace(/\s+/g, ' ').replace(/\s*(พ\.ศ\.|พุทธศักราช).*$/, '').trim();
const normAct = t => thToArabic(String(t)).replace(/พุทธศักราช/g, 'พ.ศ.').replace(/[\s"“”]+/g, '').replace(/[()]/g, '');

const KRIS = 'สำนักงานคณะกรรมการกฤษฎีกา';
const RKJ = 'ราชกิจจานุเบกษา · สำนักเลขาธิการคณะรัฐมนตรี';
export const RKJ_HOME = 'https://ratchakitcha.soc.go.th/';
export const KRIS_HOME = 'https://www.krisdika.go.th/';

/**
 * @param {object} a
 *   title       ชื่อกฎหมายในคลัง
 *   gazette     ข้อความอ้างอิงราชกิจจาฯ ฉบับแรก (string) หรือ object จาก parseGazette
 *   amendments  [{ title, gazette (string|object), date }]
 *   footnotes   { n: text }
 *   notes       เลขเชิงอรรถของมาตรานี้ ['5','6']
 *   secKey      key มาตรา (เช่น '14', '6/1')
 *   sourceUrl, importedAt, isCurrent, verifiedAt
 */
export function buildDocs(a) {
  const info = titleInfo(a.title || '');
  const reg = registry()[baseOf(a.title || '')] || {};
  const regDocs = Array.isArray(reg.docs) ? reg.docs.filter(d => d && okUrl(d.pdf) && d.checkedAt) : [];
  const pick = (kind, title) => regDocs.find(d => d.kind === kind && (!d.match || normAct(title).includes(normAct(d.match))));
  const gz = g => (g && typeof g === 'object') ? g : (g ? parseGazette(g) : null);
  const pdfOf = r => r ? { url: r.pdf, checkedAt: r.checkedAt, pages: r.pages || null } : null;

  // ประวัติแก้ไขที่แตะมาตรานี้: เชิงอรรถเช่น "มาตรา ๑๔ แก้ไขเพิ่มเติมโดยพระราชบัญญัติ... พ.ศ. ๒๕๕๑"
  const secNotes = [];
  for (const n of a.notes || []) {
    const t = String((a.footnotes || {})[thToArabic(n)] || '').trim();
    if (!t || /^ราชกิจจานุเบกษา/.test(t)) continue;
    const m = /(แก้ไขเพิ่มเติม|เพิ่ม|ยกเลิก)(?:โดย|เพิ่มเติมโดย)\s*((?:พระราชบัญญัติ|พระราชกำหนด|ประกาศ|คำสั่ง|รัฐธรรมนูญ)[^\[]+?)(?:\s*$|\s*\[)/.exec(t);
    secNotes.push({ text: t.slice(0, 300), action: m ? m[1] : null, act: m ? m[2].trim() : null });
  }

  const amends = (a.amendments || []).map(x => {
    const g = gz(x.gazette);
    const touches = secNotes.some(s => s.act && normAct(s.act).startsWith(normAct(x.title).slice(0, 40)));
    return { kind: 'amendment', title: x.title, agency: RKJ, gazette: g, date: (g && g.date) || x.date || null, touches, pdf: pdfOf(pick('amendment', x.title)) };
  }).sort((p, q) => String(p.date || '').localeCompare(String(q.date || '')));

  const og = gz(a.gazette);
  const docs = [];
  docs.push({ kind: 'original', title: info.title, agency: RKJ, gazette: og, date: og && og.date, pdf: pdfOf(pick('original', info.title)) });
  docs.push(...amends);
  docs.push({
    kind: 'consolidated', title: info.title + ' (ฉบับรวมบทบัญญัติที่แก้ไขแล้ว)', agency: KRIS,
    url: okUrl(reg.pageUrl) ? reg.pageUrl : (okUrl(a.sourceUrl) ? a.sourceUrl : KRIS_HOME), exact: okUrl(reg.pageUrl) || okUrl(a.sourceUrl),
    checkedAt: a.importedAt || null, pdf: pdfOf(pick('consolidated', info.title)),
  });
  for (const d of regDocs.filter(d => d.kind === 'supporting')) docs.push({ kind: 'supporting', title: String(d.title || 'เอกสารประกอบ').slice(0, 200), agency: String(d.agency || '').slice(0, 120), pdf: pdfOf(d) });

  // หน้าของมาตรานี้ใน PDF: มีเฉพาะที่ทะเบียนระบุไว้หลังเปิดตรวจ · ไม่งั้นบอกได้แค่หน้าแรกของฉบับในราชกิจจาฯ
  for (const d of docs) if (d.pdf && d.pdf.pages && a.secKey && d.pdf.pages[a.secKey]) d.secPage = Number(d.pdf.pages[a.secKey]) || null;

  return {
    law: { title: info.title, docType: DOC_TYPES[info.docType] || 'กฎหมาย', yearBE: info.yearBE },
    docs, secNotes,
    trust: {
      source: KRIS, gazette: RKJ, checkedAt: a.importedAt || null,
      status: a.isCurrent ? 'verified' : 'imported', verifiedAt: a.verifiedAt || null,
      footnotes: Object.keys(a.footnotes || {}).length,
    },
    links: { ratchakitcha: RKJ_HOME, krisdika: KRIS_HOME },
  };
}
