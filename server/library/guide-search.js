// ค้นหาคู่มือแบบเข้าใจภาษาคน (Vellum Smart Search)
// ดัชนีในหน่วยความจำ: ชื่อเรื่อง / ข้อความปก / การ์ด / บทนำ+สรุป / หัวข้อตอน / คำถาม / คำตอบ / หมวด
// จัดอันดับ: น้ำหนักตามช่องที่ตรง × ความหายากของคำ (idf) × สัดส่วนคำค้นที่ตรง · ตัดผลที่อ่อนเทียบกับอันดับหนึ่ง
// ไม่เติมผลที่ไม่เกี่ยวข้อง: ถ้าไม่มีเรื่องที่ตรงพอ ตอบว่าไม่พบ พร้อมคำแนะนำ
import fs from 'node:fs';
import path from 'node:path';

const TH_DIG = '๐๑๒๓๔๕๖๗๘๙';
export const norm = t => String(t || '').replace(/\*\*/g, '').replace(/[​-‍﻿]/g, '').replace(/[๐-๙]/g, d => TH_DIG.indexOf(d)).toLowerCase().replace(/\s+/g, ' ').trim();
const ns = t => t.replace(/[\s\-–—_.,:;!?？"'“”‘’()[\]{}/\\]+/g, '');

// คำที่ไม่ใช่ใจความ (ประโยคถาม/คำเชื่อม)
const STOP = new Set(('ไม่ ทำ ไง ดี ได้ ไหม มั้ย จะ ยังไง อย่างไร ยังไงดี ทำยังไง ทำยังไงดี ทำอย่างไร ทำไงดี คือ มี ให้ ของ ที่ เรา ผม ฉัน หนู เขา แล้ว ก็ กับ และ หรือ แต่ เป็น อยู่ ไป มา ว่า ช่วย หน่อย ครับ ค่ะ คะ นะ บ้าง อะไร ทำไม เมื่อไร เมื่อไหร่ เท่าไร เท่าไหร่ กี่ ต้อง ควร อยาก เลย ยัง จริง เรื่อง กรณี ถ้า หาก โดย ซึ่ง จาก ใน บน ของเรา ตัวเอง คุณ เธอ มัน พวก การ ความ แบบ อัน ตอน นี้ นั้น โน้น รึ เปล่า หรือเปล่า หรือไม่ ได้ไหม ใช้ เอา เอาไป ทำให้ มีคน คนอื่น โดยไม่ ไม่ได้ แล้วก็ ทั้งที่ ตอนนี้ ล่ะ').split(' '));

// แนวคิดภาษาคน → คำในคู่มือ · syn = ความหมายเดียวกัน (น้ำหนักเต็ม) · rel = เรื่องที่เกี่ยวข้อง (น้ำหนักรอง)
// ใช้เฉพาะคำที่มีอยู่จริงในภาษากฎหมาย/คู่มือ ไม่สร้างเนื้อหาใหม่
const C = (k, syn, rel = []) => ({ k, syn, rel });
const CONCEPTS = [
  C(['คนตาย', 'ตาย', 'เสียชีวิต', 'ถึงแก่ความตาย', 'ผู้ตาย', 'ถึงแก่กรรม', 'เสีย ชีวิต', 'ศพ'], ['เสียชีวิต', 'ถึงแก่ความตาย', 'ผู้ตาย', 'ตาย', 'ถึงแก่กรรม'], ['มรดก', 'ทายาท', 'เจ้ามรดก', 'ผู้จัดการมรดก', 'พินัยกรรม', 'ค่าปลงศพ', 'ค่าทำศพ']),
  C(['มรดก', 'ทายาท', 'เจ้ามรดก', 'แบ่งมรดก', 'ผู้จัดการมรดก'], ['มรดก', 'ทายาท', 'เจ้ามรดก', 'ผู้จัดการมรดก'], ['พินัยกรรม', 'ผู้ตาย', 'เสียชีวิต']),
  C(['พินัยกรรม', 'สั่งเสีย'], ['พินัยกรรม'], ['มรดก', 'ทายาท']),
  C(['โกง', 'โดนโกง', 'ถูกโกง', 'หลอก', 'โดนหลอก', 'ถูกหลอก', 'ฉ้อโกง', 'หลอกลวง', 'มิจฉาชีพ', 'แก๊งคอลเซ็นเตอร์', 'คอลเซ็นเตอร์', 'สแกม', 'scam', 'ต้มตุ๋น'], ['ฉ้อโกง', 'หลอกลวง', 'มิจฉาชีพ', 'หลอก', 'โกง', 'คอลเซ็นเตอร์'], ['แจ้งความ', 'อายัดบัญชี', 'บัญชีม้า', 'โอนเงิน']),
  C(['เลิกจ้าง', 'ไล่ออก', 'ให้ออก', 'ปลดออก', 'โดนไล่', 'ถูกไล่ออก', 'ถูกเลิกจ้าง', 'โดนเลิกจ้าง', 'ตกงาน'], ['เลิกจ้าง', 'ไล่ออก', 'ให้ออก'], ['ค่าชดเชย', 'บอกกล่าวล่วงหน้า', 'นายจ้าง', 'ลูกจ้าง']),
  C(['เงินเดือน', 'ค่าจ้าง', 'ค่าแรง', 'ไม่จ่ายเงินเดือน', 'ค้างเงินเดือน', 'เงินเดือนออกช้า'], ['ค่าจ้าง', 'เงินเดือน', 'ค่าแรง'], ['นายจ้าง', 'ลูกจ้าง', 'ค้างจ่าย', 'พนักงานตรวจแรงงาน']),
  C(['นายจ้าง', 'เจ้านาย', 'บริษัท', 'หัวหน้า'], ['นายจ้าง'], ['ลูกจ้าง']),
  C(['ลูกจ้าง', 'พนักงาน', 'คนงาน'], ['ลูกจ้าง', 'พนักงาน'], ['นายจ้าง']),
  C(['ยึดบ้าน', 'ยึดทรัพย์', 'โดนยึด', 'ถูกยึด', 'บังคับคดี', 'ขายทอดตลาด', 'ยึด'], ['บังคับคดี', 'ยึดทรัพย์', 'ยึด', 'ขายทอดตลาด'], ['จำนอง', 'เจ้าพนักงานบังคับคดี', 'อายัด']),
  C(['บ้าน', 'ที่ดิน', 'บ้านพร้อมที่ดิน', 'อสังหา'], ['บ้าน', 'ที่ดิน'], []),
  C(['ไม่ได้ของ', 'ไม่ส่งของ', 'ไม่ได้รับของ', 'ไม่ได้รับสินค้า', 'ของไม่มา', 'สั่งของ', 'สั่งออนไลน์', 'ซื้อของออนไลน์', 'ซื้อออนไลน์'], ['ไม่ส่งของ', 'ไม่ได้รับสินค้า', 'ไม่ได้รับของ', 'ไม่ได้ของ', 'ของไม่มา', 'ไม่ส่งสินค้า'], ['ส่งมอบ', 'สั่งซื้อ', 'ซื้อออนไลน์', 'สั่งออนไลน์', 'ผู้ขาย', 'คืนเงิน', 'ฉ้อโกง']),
  C(['ซื้อ', 'ซื้อของ', 'ซื้อขาย'], ['ซื้อขาย', 'ซื้อ', 'ผู้ซื้อ'], ['ผู้ขาย']),
  C(['ยืมเงิน', 'ให้ยืม', 'กู้เงิน', 'กู้ยืม', 'ไม่คืนเงิน', 'ยืมไม่คืน', 'เบี้ยวหนี้', 'ติดหนี้'], ['กู้ยืม', 'ยืมเงิน', 'ให้ยืม', 'กู้เงิน'], ['ทวงหนี้', 'สัญญากู้', 'หลักฐานการกู้', 'อายุความ', 'ลูกหนี้', 'เจ้าหนี้']),
  C(['ทวงหนี้', 'ตามหนี้', 'ทวงเงิน', 'ทวง'], ['ทวงหนี้', 'ทวงถาม', 'ทวงเงิน'], ['ลูกหนี้', 'เจ้าหนี้']),
  C(['เพื่อน'], ['เพื่อน'], []),
  C(['ถูกฟ้อง', 'โดนฟ้อง', 'ฟ้อง', 'ฟ้องร้อง', 'หมายศาล', 'ขึ้นศาล', 'เป็นจำเลย', 'จำเลย'], ['ถูกฟ้อง', 'ฟ้อง', 'หมายศาล', 'จำเลย', 'ฟ้องร้อง'], ['คำให้การ', 'ศาล', 'คดี']),
  C(['สัญญาเช่า', 'ทำสัญญาเช่า', 'เช่าบ้าน', 'เช่าห้อง', 'ห้องเช่า', 'บ้านเช่า', 'ผู้ให้เช่า', 'ผู้เช่า', 'เช่า'], ['สัญญาเช่า', 'เช่า', 'ผู้เช่า', 'ผู้ให้เช่า', 'ค่าเช่า'], ['เงินประกัน', 'หอพัก']),
  C(['หอพัก', 'อพาร์ตเมนต์', 'อพาร์ทเมนท์', 'เจ้าของหอ'], ['หอพัก', 'อพาร์ตเมนต์'], ['เช่า', 'ผู้เช่า']),
  C(['สัญญา', 'ทำสัญญา', 'เซ็นสัญญา'], ['สัญญา'], []),
  C(['เงินประกัน', 'มัดจำ', 'เงินค้ำ', 'เงินมัดจำ'], ['เงินประกัน', 'มัดจำ'], []),
  C(['ลาคลอด', 'คลอดลูก', 'ตั้งครรภ์', 'ท้อง'], ['ลาคลอด', 'คลอด', 'ตั้งครรภ์'], []),
  C(['บัตรเครดิต', 'บัตรกดเงินสด'], ['บัตรเครดิต', 'บัตรกดเงินสด'], []),
  C(['คอนโด', 'ห้องชุด', 'อาคารชุด', 'นิติบุคคลอาคารชุด'], ['ห้องชุด', 'อาคารชุด', 'คอนโด'], []),
  C(['มอเตอร์ไซค์', 'มอไซค์', 'จักรยานยนต์'], ['จักรยานยนต์', 'มอเตอร์ไซค์'], []),
  C(['ค้ำประกัน', 'คนค้ำ', 'ผู้ค้ำ', 'เซ็นค้ำ'], ['ค้ำประกัน', 'ผู้ค้ำ'], []),
  C(['สามี', 'ผัว'], ['สามี'], ['คู่สมรส']), C(['ภรรยา', 'เมีย'], ['ภรรยา'], ['คู่สมรส']), C(['แฟน', 'คู่รัก'], ['แฟน', 'คู่รัก'], []),
  C(['หย่า', 'เลิกกัน', 'หย่าร้าง'], ['หย่า'], ['สินสมรส', 'ค่าเลี้ยงดู']),
  C(['ขายออนไลน์', 'ขายของออนไลน์', 'แม่ค้าออนไลน์', 'ร้านออนไลน์'], ['ขายออนไลน์', 'ร้านออนไลน์'], []),
  C(['ประกันสังคม', 'สปส'], ['ประกันสังคม'], []),
  C(['โอนเงินผิด', 'โอนผิด', 'โอนผิดบัญชี'], ['โอนผิด', 'โอนเงินผิด'], ['ลาภมิควรได้']),
  C(['ล่วงเวลา', 'โอที', 'ot', 'ค่าล่วงเวลา'], ['ล่วงเวลา', 'โอที'], []),
  C(['ลาออก', 'ออกจากงาน', 'ใบลาออก'], ['ลาออก'], []),
  C(['ชำรุด', 'ของเสีย', 'พัง', 'ของพัง', 'บกพร่อง', 'รอยร้าว', 'ร้าว'], ['ชำรุดบกพร่อง', 'ชำรุด', 'บกพร่อง', 'เสียหาย'], []),
  C(['รูป', 'รูปภาพ', 'ภาพถ่าย', 'เอารูปไปใช้'], ['รูป', 'ภาพ', 'ภาพถ่าย'], ['ลิขสิทธิ์']),
  C(['ลิขสิทธิ์', 'ก็อป', 'ละเมิดลิขสิทธิ์'], ['ลิขสิทธิ์'], []),
  C(['อุบัติเหตุ', 'รถชน', 'ชน'], ['อุบัติเหตุ', 'รถชน', 'ชน'], ['ค่าสินไหมทดแทน', 'ละเมิด', 'ประกันภัย']),
  C(['หมิ่นประมาท', 'ด่า', 'ใส่ร้าย', 'โพสต์ด่า'], ['หมิ่นประมาท', 'ดูหมิ่น'], []),
  C(['ไม่ยอมออก', 'ไม่ยอมย้ายออก', 'ขับไล่', 'ไล่ที่'], ['ขับไล่', 'ย้ายออก', 'ไม่ยอมออก'], []),
];
const TRIG = [];   // [คำกระตุ้นแบบไม่มีช่องว่าง, concept] เรียงยาว→สั้น กันจับคำสั้นทับคำยาว
CONCEPTS.forEach(c => c.k.forEach(w => TRIG.push([ns(norm(w)), c])));
TRIG.sort((a, b) => b[0].length - a[0].length);

const W = { title: 10, cover: 7, card: 5, q: 4, sec: 3, cat: 2.5, intro: 2.5, ans: 1 };
const FIELDS = Object.keys(W);
const TYPE_LABEL = { problem: 'ปัญหากฎหมาย', know: 'ความรู้ทางกฎหมาย', doc: 'ตัวอย่างเอกสาร', qa: 'สถานการณ์ในชีวิตประจำวัน', law: 'มาตรากฎหมาย' };

// คำค้นยอดนิยม (เฉพาะคำที่ค้นแล้วเจอจริงจะถูกแสดง)
const POPULAR = ['โดนโกงเงิน', 'ถูกเลิกจ้าง', 'นายจ้างไม่จ่ายเงินเดือน', 'มรดก', 'เพื่อนยืมเงินไม่คืน', 'ทำสัญญาเช่า', 'เงินประกันห้องเช่า', 'ซื้อของออนไลน์ไม่ได้ของ', 'โอนเงินผิดบัญชี', 'ถูกฟ้อง', 'โดนยึดบ้าน', 'ค้ำประกัน', 'ลาคลอด', 'ทวงหนี้'];

function lev(a, b, max) {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  let prev = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const cur = [i]; let best = i;
    for (let j = 1; j <= b.length; j++) { cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); if (cur[j] < best) best = cur[j]; }
    if (best > max) return max + 1; prev = cur;
  }
  return prev[b.length];
}

export function buildSearch(index, dir) {
  const SEG = (() => { try { return new Intl.Segmenter('th', { granularity: 'word' }); } catch { return null; } })();
  const words = s => SEG ? [...SEG.segment(s)].filter(x => x.isWordLike).map(x => x.segment.trim()).filter(Boolean) : s.split(/\s+/);
  const docs = [];
  const vocab = new Map();   // คำในชื่อเรื่อง/คำถาม → ความถี่ (ใช้แก้คำพิมพ์ผิด)
  for (const x of index.list) {
    let g; try { g = JSON.parse(fs.readFileSync(path.join(dir, x.file), 'utf8')); } catch { continue; }
    const items = (g.sections || []).flatMap(s => s.items || []);
    const f = {
      title: norm(g.title), cover: norm((g.coverLines || []).join(' ')), card: norm(g.cardText), cat: norm(`${g.category} ${g.categoryNote || ''}`),
      intro: norm([g.intro, ...(g.summary || [])].join(' ')), sec: norm((g.sections || []).map(s => s.title).join(' ')),
      q: norm(items.map(i => i.q).join(' | ')), ans: norm(items.map(i => i.a).join(' ')).slice(0, 9000),
    };
    const fn = {}; FIELDS.forEach(k => { fn[k] = ns(f[k]); });
    const qs = items.map((it, i) => ({ id: 'q' + (i + 1), q: String(it.q || ''), n: ns(norm(it.q)), a: norm(it.a).slice(0, 600) }));
    const doc = items.some(it => it.letter) || items.some(it => /ตัวอย่าง(หนังสือ|ข้อความ|ถ้อยคำ|จดหมาย)|แบบฟอร์ม|เขียนอย่างไร|ร่าง/.test(it.q || ''));
    docs.push({ x, f, fn, qs, type: /[?？]\s*$/.test(g.title || '') ? 'problem' : 'know', doc, cites: items.flatMap((it, i) => (it.cite || []).filter(c => c && c.law && c.sec).map(c => ({ law: String(c.law), sec: String(c.sec), id: 'q' + (i + 1) }))) });
    for (const w of words(f.title + ' ' + items.map(i => norm(i.q)).join(' '))) if (w.length >= 3 && !STOP.has(w)) vocab.set(w, (vocab.get(w) || 0) + 1);
  }
  const N = docs.length || 1;
  const dfCache = new Map();
  const df = a => { if (dfCache.has(a)) return dfCache.get(a); let n = 0; for (const d of docs) if (FIELDS.some(k => d.fn[k].includes(a))) n++; dfCache.set(a, n); if (dfCache.size > 5000) dfCache.clear(); return n; };
  const idf = a => Math.sqrt(Math.log(1 + N / (df(a) + 1)));

  // คำค้น → กลุ่มคำ [{ label, alts:[{t, w}] }]
  function parse(q) {
    let raw = ns(norm(q).replace(/[?？!.,"'“”()]/g, ' '));
    const groups = [], fixes = [];
    // 1) แนวคิดที่รู้จัก (จับคำยาวก่อน แล้วตัดออกจากคำค้น)
    for (const [t, c] of TRIG) {
      if (t.length < 2 || !raw.includes(t)) continue;
      raw = raw.split(t).join(' ');
      if (groups.some(G => G.c === c)) continue;
      const alts = new Map();
      c.syn.forEach(s => alts.set(ns(norm(s)), 1)); c.rel.forEach(s => { const k = ns(norm(s)); if (!alts.has(k)) alts.set(k, 0.35); });
      alts.set(t, 1.25);   // ถ้อยคำที่ผู้ใช้พิมพ์เองตรงตัว ให้น้ำหนักมากกว่าคำพ้องเล็กน้อย
      groups.push({ label: c.k[0], c, alts: [...alts].map(([t, w]) => ({ t, w })) });
      // คำประสมที่มีแนวคิดอื่นซ้อนอยู่ เช่น "ยึดบ้าน" = ยึด + บ้าน → ต้องเกี่ยวกับบ้านด้วย
      for (const [t2, c2] of TRIG) if (t2.length >= 3 && t2 !== t && t.includes(t2) && c2 !== c && !c.k.some(w => ns(norm(w)) === t2) && !groups.some(G => G.c === c2)) {
        const a2 = new Map(); c2.syn.forEach(x => a2.set(ns(norm(x)), 1)); a2.set(t2, 1.25);
        groups.push({ label: c2.k[0], c: c2, alts: [...a2].map(([t, w]) => ({ t, w })) });
      }
    }
    // 1.5) ก้อนที่เหลือพิมพ์ผิดเล็กน้อยจากคำที่รู้จัก (เช่น "เลิกจ่าง" → "เลิกจ้าง")
    raw = raw.split(/\s+/).filter(Boolean).map(part => {
      if (part.length < 4) return part;
      let best = null;
      for (const [t, c] of TRIG) { if (t.length < 4) continue; const max = t.length >= 7 ? 2 : 1; const d = lev(part, t, max); if (d <= max && (!best || d < best.d)) best = { t, c, d }; }
      if (!best || groups.some(G => G.c === best.c)) return part;
      fixes.push([part, best.t]);
      const alts = new Map(); best.c.syn.forEach(x => alts.set(ns(norm(x)), 1)); best.c.rel.forEach(x => { const k = ns(norm(x)); if (!alts.has(k)) alts.set(k, 0.35); });
      groups.push({ label: best.c.k[0], c: best.c, alts: [...alts].map(([t, w]) => ({ t, w })) });
      return '';
    }).join(' ');
    // 2) คำที่เหลือ: ตัดคำ ตัดคำไม่สำคัญ
    for (const part of raw.split(/\s+/).filter(Boolean)) {
      for (let w of words(part)) {
        if (w.length < 2 || STOP.has(w) || /^\d$/.test(w)) continue;
        if (groups.some(G => G.alts.some(a => a.t === w))) continue;
        if (!df(w) && w.length >= 3) {   // พิมพ์ผิดเล็กน้อย → คำที่ใกล้ที่สุดในคลัง
          const max = w.length >= 7 ? 2 : 1; let best = null;
          for (const [v, n] of vocab) { if (v[0] !== w[0] && max === 1) continue; const d = lev(w, v, max); if (d <= max && (!best || d < best.d || (d === best.d && n > best.n))) best = { v, d, n }; }
          if (best) { fixes.push([w, best.v]); w = best.v; }
        }
        groups.push({ label: w, alts: [{ t: w, w: 1 }] });
      }
    }
    return { groups: groups.slice(0, 10), fixes };
  }

  function scoreDoc(d, groups) {
    let sc = 0, hit = 0, strong = 0, head = 0, best = 0; const hl = new Set(), where = new Set();
    for (const G of groups) {
      let g = 0, gField = 0;
      for (const a of G.alts) {
        if (!a.t) continue;
        let fb = 0, f2 = 0, fk = '';
        for (const k of FIELDS) if (d.fn[k].includes(a.t)) { const w = W[k]; if (w > fb) { f2 = fb; fb = w; fk = k; } else if (w > f2) f2 = w; }
        if (!fb) continue;
        hl.add(a.t);
        const v = a.w * (fb + 0.3 * f2) * idf(a.t);
        if (v > g) { g = v; gField = fb; if (a.w >= 1) where.add(fk); }
      }
      if (g) { sc += g; hit++; if (gField >= W.intro) strong++; if (gField >= W.card) head++; if (gField > best) best = gField; }
    }
    if (!hit) return null;
    const cov = hit / groups.length, sCov = strong / groups.length;
    // ทุกคำค้นอยู่ในชื่อเรื่อง/ปก/การ์ด → ตรงปัญหาที่สุด
    return { s: sc * Math.pow(cov, 1.6) * (0.3 + 0.7 * sCov) * (1 + 0.6 * head / groups.length), cov, strong, best, hl: [...hl], where: [...where] };
  }

  const snippetOf = (d, hl) => {
    // ประโยคที่ตรงคำค้นที่สุด: การ์ด → คำถาม (พร้อมคำตอบย่อ) → บทนำ
    const has = s => { const n = ns(s); return hl.filter(t => n.includes(t)).length; };
    const card = d.x.card.cardText || d.x.card.intro || '';
    let bestQ = null, bq = 0; for (const q of d.qs) { const n = hl.filter(t => q.n.includes(t)).length; if (n > bq) { bq = n; bestQ = q; } }
    return { text: String(card).replace(/\*\*/g, '').slice(0, 220), q: bestQ && bq >= Math.max(1, has(card)) ? { id: bestQ.id, q: bestQ.q } : null };
  };

  function search(q, { cat = '', type = '', sort = '', since = '', offset = 0, limit = 20, visible = () => true, admin = false, decorate = c => c } = {}) {
    const { groups, fixes } = parse(q);
    if (!groups.length) return { total: 0, items: [], groups: [], fixes, facets: { types: {}, cats: [] }, qa: [], secs: [], empty: true };
    let res = [];
    for (const d of docs) { if (!admin && !visible(d.x.card)) continue; const r = scoreDoc(d, groups); if (r) res.push([r, d]); }
    // ต้องตรงในส่วนที่เป็นใจความ (ไม่ใช่แค่โผล่ในคำตอบ) และครอบคลุมคำค้นพอ
    const need = groups.length >= 3 ? 0.6 : groups.length === 2 ? 0.5 : 1;
    let strongRes = res.filter(([r]) => r.best >= W.intro && r.cov >= need);
    let loose = false;
    if (!strongRes.length) { strongRes = res.filter(([r]) => r.cov >= need && r.s > 0); loose = strongRes.length > 0; }
    strongRes.sort((a, b) => b[0].s - a[0].s || b[1].x.order - a[1].x.order);
    const top = strongRes.length ? strongRes[0][0].s : 0;
    res = strongRes.filter(([r]) => r.s >= top * 0.3);
    if (res.length > 60) res = res.filter(([r]) => r.s >= top * 0.42);
    // ตัวกรอง/สรุปจำนวน (ก่อนแบ่งหน้า)
    // ตัวกรองวันที่อัปเดต (ก่อนนับจำนวนต่อหมวด/ประเภท จะได้ตรงกับที่เห็น)
    if (/^\d{4}-\d{2}-\d{2}$/.test(since)) res = res.filter(([, d]) => String(d.x.card.updated || '') >= since);
    if (sort === 'latest') res = [...res].sort((a, b) => String(b[1].x.card.updated || '').localeCompare(String(a[1].x.card.updated || '')) || b[0].s - a[0].s);
    const types = { problem: 0, know: 0, doc: 0 }, cats = new Map();
    for (const [, d] of res) { types[d.type]++; if (d.doc) types.doc++; const c = d.x.card; const k = cats.get(c.category) || { name: c.category, icon: c.categoryIcon || '', count: 0 }; k.count++; cats.set(c.category, k); }
    let list = res;
    if (cat) list = list.filter(([, d]) => d.x.card.category === cat);
    if (type === 'problem' || type === 'know') list = list.filter(([, d]) => d.type === type);
    if (type === 'doc') list = list.filter(([, d]) => d.doc);
    // สถานการณ์ (คำถามย่อยในคู่มือ) และมาตรา จากเรื่องชุดบน
    const topDocs = list.slice(0, 40);
    const qa = [];
    for (const [r, d] of topDocs) for (const it of d.qs) {
      let s = 0, hitG = 0;
      for (const G of groups) { const m = G.alts.filter(a => it.n.includes(a.t)); if (m.length) { hitG++; s += Math.max(...m.map(a => a.w)); } }
      if (hitG && hitG / groups.length >= need) qa.push({ s: s * (1 + r.s / (top || 1)), slug: d.x.card.slug, title: d.x.card.title, category: d.x.card.category, categoryIcon: d.x.card.categoryIcon, id: it.id, q: it.q });
    }
    qa.sort((a, b) => b.s - a.s);
    const secMap = new Map();
    for (const [r, d] of list.slice(0, 12)) for (const c of d.cites) { const k = c.law + '|' + c.sec; const v = secMap.get(k) || { law: c.law, sec: c.sec, n: 0, slug: d.x.card.slug, id: c.id }; v.n += r.s; secMap.set(k, v); }
    const secs = [...secMap.values()].sort((a, b) => b.n - a.n).slice(0, 8).map(({ law, sec, slug, id }) => ({ law, sec, slug, id }));
    types.qa = Math.min(qa.length, 30); types.law = secs.length;
    const page = (type === 'qa' || type === 'law') ? [] : list.slice(offset, offset + limit);
    return {
      total: list.length, offset, loose,
      items: page.map(([r, d]) => ({ ...decorate(d.x.card), match: { where: r.where, hl: r.hl, strong: r.cov === 1 && r.best >= W.card, snip: snippetOf(d, r.hl), type: d.type, doc: d.doc } })),
      groups: groups.map(G => ({ label: G.label, alts: G.alts.filter(a => a.w >= 1).map(a => a.t).slice(0, 6) })), fixes,
      facets: { types, cats: [...cats.values()].sort((a, b) => b.count - a.count) },
      qa: qa.slice(0, type === 'qa' ? 30 : 6).map(({ s, ...o }) => o), secs,
    };
  }

  const popCache = { pub: null, adm: null };   // แยกตามสิทธิ์ (แอดมินเห็นฉบับร่างด้วย) · คำนวณใหม่ทุก 10 นาที
  function suggest(q, { visible, admin }) {
    const nq = ns(norm(q)), key = admin ? 'adm' : 'pub';
    if (!popCache[key] || Date.now() - popCache[key].at > 600e3) popCache[key] = { at: Date.now(), list: POPULAR.filter(p => search(p, { visible, admin, limit: 1 }).total > 0) };
    const popularCache = popCache[key];
    if (!nq) return { popular: popularCache.list.slice(0, 8), terms: [], titles: [], cats: [] };
    const terms = new Map();
    for (const c of CONCEPTS) for (const w of c.k) { const n = ns(norm(w)); if (n !== nq && (n.startsWith(nq) || (nq.length >= 2 && n.includes(nq)))) terms.set(w, (terms.get(w) || 0) + 2); }
    for (const p of popularCache.list) if (ns(p).includes(nq) && ns(p) !== nq) terms.set(p, (terms.get(p) || 0) + 3);
    if (nq.length >= 2) for (const [v, n] of vocab) if (v.startsWith(nq) && v !== nq) terms.set(v, (terms.get(v) || 0) + Math.min(2, n / 5));
    // พิมพ์ยังไม่จบคำ (เช่น "คนต") → ใช้คำที่น่าจะพิมพ์ต่อเป็นคำค้นของรายการคู่มือ
    const ranked = [...terms].sort((x, y) => y[1] - x[1]).map(([t]) => t);
    const known = TRIG.some(([t]) => t === nq) || vocab.has(nq);
    const r = search(!known && ranked[0] ? ranked[0] : q, { visible, admin, limit: 5 });
    return {
      popular: [],
      terms: ranked.slice(0, 6), via: !known && ranked[0] ? ranked[0] : '',
      titles: r.items.map(c => ({ slug: c.slug, title: c.title, category: c.category, categoryIcon: c.categoryIcon })),
      cats: r.facets.cats.slice(0, 3), total: r.total, fixes: r.fixes,
    };
  }
  return { search, suggest, size: N, TYPE_LABEL };
}
