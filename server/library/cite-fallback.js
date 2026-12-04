// ตัวบทสำรองสำหรับ /api/lib/cite: ถ้าคลัง (ฐานข้อมูล) ยังไม่มีกฎหมายหรือมาตรานั้น
// ใช้ฉบับรวมจากเว็บไซต์สำนักงานคณะกรรมการกฤษฎีกาที่เก็บไว้ใน tools/guide-maker/laws/*.txt (ข้อความกฎหมาย ไม่มีลิขสิทธิ์ ตามมาตรา ๗ พ.ร.บ.ลิขสิทธิ์)
// โหลดแบบขี้เกียจ: อ่าน/แยกมาตราเฉพาะไฟล์ที่ถูกเรียกใช้ แล้วเก็บไว้ในหน่วยความจำ
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseLaw, titleInfo, sectionKey } from './parse.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DIR = path.join(__dirname, '..', '..', 'tools', 'guide-maker', 'laws');
const MONTHS = { มค: 'ม.ค.', กพ: 'ก.พ.', มีค: 'มี.ค.', เมย: 'เม.ย.', พค: 'พ.ค.', มิย: 'มิ.ย.', กค: 'ก.ค.', สค: 'ส.ค.', กย: 'ก.ย.', ตค: 'ต.ค.', พย: 'พ.ย.', ธค: 'ธ.ค.' };
let index = null;
const parsed = new Map();

function loadIndex() {
  if (index) return index;
  index = [];
  let files = [];
  try { files = fs.readdirSync(DIR).filter(f => f.endsWith('.txt')); } catch { return index; }
  for (const f of files) {
    const key = f.split('-')[0].replace(/^(พรบ|พรก)\./, '').replace(/ฯ/g, '').replace(/\d+$/, '').trim();
    const m = /-(\d{1,2})(มค|กพ|มีค|เมย|พค|มิย|กค|สค|กย|ตค|พย|ธค)(\d{2})\.txt$/.exec(f);
    const checked = m ? `${m[1]} ${MONTHS[m[2]]} 25${m[3]}` : null;
    const prev = index.find(x => x.key === key);
    if (prev) { if (/กฤษฎีกา/.test(f) && !/กฤษฎีกา/.test(prev.file)) Object.assign(prev, { file: f, checked }); continue; }
    index.push({ key, file: f, checked });
  }
  index.sort((a, b) => b.key.length - a.key.length);
  return index;
}

function lawFile(lawName) {
  const norm = titleInfo(lawName).titleNorm.replace(/\s*พ\.ศ\.\s*\d{4}.*$/, '').replace(/\s+/g, '');
  return loadIndex().find(x => x.key.length >= 4 && norm.includes(x.key.replace(/\s+/g, ''))) || null;
}

function secsOf(entry) {
  if (parsed.has(entry.file)) return parsed.get(entry.file);
  let map = new Map();
  try {
    const p = parseLaw(fs.readFileSync(path.join(DIR, entry.file), 'utf8'));
    const main = new Set(p.blocks.filter(b => b.main).map(b => b.id));
    for (const u of p.units) if (u.kind === 'section' && main.has(u.block) && !map.has(u.key)) map.set(u.key, u);
  } catch { map = new Map(); }
  parsed.set(entry.file, map);
  return map;
}

// คืนตัวบทมาตราเดียว หรือ null ถ้าไม่มีทั้งในไฟล์
export function fallbackCite(lawName, num, suffix) {
  const entry = lawFile(lawName);
  if (!entry) return null;
  const u = secsOf(entry).get(sectionKey(num, suffix || ''));
  if (!u) return null;
  return {
    slug: null, inLibrary: false, title: titleInfo(lawName).title, status: 'unverified', isCurrent: false,
    number: u.number, key: u.key, body: String(u.body).replace(/\[[๐-๙0-9]+\]/g, ''), amended: /\[[๐-๙0-9]+\]/.test(String(u.body)),
    asOf: null, sourceNote: 'ฉบับรวมจากเว็บไซต์สำนักงานคณะกรรมการกฤษฎีกา' + (entry.checked ? ` (คัดลอกเมื่อ ${entry.checked})` : '') + ' · ยังไม่ได้นำเข้าคลัง',
  };
}
