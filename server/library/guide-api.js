// Vellum คู่มือ (/guide) — คู่มือกฎหมายภาษาง่ายตามเรื่องในชีวิตจริง
// เนื้อหาเก็บเป็นไฟล์ JSON ใน server/library/guides/ (1 เรื่อง = 1 ไฟล์) · ตอนเปิดเซิร์ฟเวอร์ทำสารบัญ เนื้อหาเต็มอ่านทีละเรื่องตอนมีคนเปิด
// คู่มือที่ยังไม่ผ่านการตรวจ ("reviewed": false) แสดงเฉพาะแอดมิน คนทั่วไปมองไม่เห็น
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import crypto from 'node:crypto';
import { mountComic } from './comic-split.js';
import { buildSearch } from './guide-search.js';
import { mountParts, partNames } from './guide-parts.js';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DIR = path.join(__dirname, 'guides');
export const GUIDE_PAGE = path.join(__dirname, '..', '..', 'public', 'guide.html');

const str = (v, max) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
const arr = v => (Array.isArray(v) ? v : []);
const MOODS = ['wave', 'happy', 'sleep', 'party', 'sad', 'curious', 'stop', 'alert', 'inspect'];   // ท่าน้องม้วน (public/mascot.js)
// ท่าผสม "แขน+หน้า+ของถือ+การขยับ" (public/mascot.js) เช่น "point+smile+phone+bob"
const MOOD_PARTS = ['wave', 'point', 'up', 'thumb', 'cross', 'scratch', 'chin', 'cheer', 'cover', 'palm', 'open', 'bow',
  'smile', 'laugh', 'star', 'wink', 'hmm', 'think', 'shock', 'sad', 'cry', 'firm', 'relief', 'sleepy',
  'pen', 'mag', 'coin', 'phone', 'sign', 'umbrella', 'shield', 'cal', 'money', 'clip', 'cup', 'none',
  'sway', 'bob', 'hop', 'shake', 'spin', 'peek', 'lean', 'breathe'];
const okMood = m => typeof m === 'string' && (MOODS.includes(m) || (m.includes('+') && m.length <= 60 && m.split('+').every(t => MOOD_PARTS.includes(t))));
const PANEL_SCENES = ['pay', 'gfdeed', 'gfdinner', 'gfelder', 'gfcourt', 'sdbuy', 'sdasis', 'sdbroke', 'sdhold', 'ctlate', 'ctdefect', 'ctpay', 'ctquit', 'prqueue', 'prworker', 'prrent', 'prorder', 'nvswap', 'nvnewguy', 'nvvoid', 'nvmerge', 'rtgarage', 'rtbill', 'rtcare', 'rtbond', 'jdhouse', 'jdcall', 'jdsplit', 'jdrelease', 'vtrefuse', 'vtoffice', 'vtorder', 'vtwithdraw', 'pasign', 'paland', 'paover', 'parevoke', 'brsign', 'brdeal', 'brcond', 'brboth', 'fzshop', 'fzlost', 'fzback', 'fzcash', 'lnlend', 'lnscratch', 'lnreturn', 'lnyear', 'dpshop', 'dpchange', 'dpseller', 'dpproof', 'fdgift', 'fdcourt', 'fdclock', 'fdshare', 'tsletter', 'tspayto', 'tsboxes', 'tsdefend', 'cssummons', 'cscourt', 'csanswer', 'csabsent', 'enverdict', 'enhome', 'enpayslip', 'enmediate', 'cqcafe', 'cqbank', 'cqdate', 'cqcourt', 'bkletter', 'bkoffice', 'bkwallet', 'bkdawn', 'dscafe', 'dsdeal', 'dsswap', 'dsreceipt', 'sftable', 'sfnotice', 'sfstop', 'sfpayslip', 'ihhouse', 'ihscale', 'ihrefuse', 'ihorder', 'hwkitchen', 'hwledger', 'hwsplit', 'hwcourt', 'pwcounter', 'pwsafe', 'pwnotice', 'pwshop', 'wtphone', 'wtinbox', 'wtspent', 'wtbank', 'dpclock', 'dpstack', 'dpsign', 'dpcourt', 'hpdealer', 'hproad', 'hplot', 'hpdesk', 'gtsign', 'gtdemand', 'gtfree', 'gtrecover', 'mgbank', 'mgletter', 'mgauction', 'mgfamily', 'srdeed', 'srcalendar', 'srcash', 'srtrap', 'sxform', 'sxdeny', 'sxcourt', 'sxprep', 'ccroad', 'cchospital', 'ccbed', 'cclaw', 'olcalc', 'olscan', 'oldesk', 'olarchive', 'lblocker', 'lbparking', 'lbcoworker', 'lbreport', 'gvhall', 'gvguard', 'gvss', 'gvcheck', 'dcmirror', 'dcuniform', 'dcgender', 'dcdesk', 'shclock', 'shcalendar', 'shrota', 'shmeeting', 'nwkiosk', 'nwproof', 'nwfamily', 'nwshutter', 'rpdesk', 'rpchart', 'rpdiploma', 'rpbusstop', 'btstation', 'btcarwindow', 'btsite', 'btrainroad', 'vlkitchen', 'vlclinic', 'vlledger', 'vlhall', 'ceinbox', 'cequit', 'ceconsent', 'ceevidence', 'rfphone', 'rfcert', 'rfpost', 'rfstation', 'rtbox', 'rtpay', 'rtdorm', 'rtbus', 'mtletter', 'mtcamp', 'mtclass', 'mtdesk', 'sjnight', 'sjpantry', 'sjslips', 'sjrain', 'nopay', 'notice', 'labor', 'sign', 'repair', 'moveout', 'iou', 'rate', 'guarantee', 'hourglass', 'umbrella', 'hours', 'nothreat', 'complain', 'bankcall', 'mule', 'shared', 'tilt', 'cut', 'fence', 'sick', 'errand', 'vacation', 'holiday', 'workday', 'consent', 'rates', 'manager', 'payslip', 'trial', 'dismiss', 'day120', 'court', 'deductlist', 'pie', 'broken', 'vault', 'payday', 'orbit', 'hospital', 'nursery', 'jobcenter', 'retire', 'bridge', 'verdict', 'xray', 'donut', 'roadmap', 'lantern', 'grid120', 'jars', 'signs', 'guard', 'stroller', 'flapboard', 'stamp', 'receipt', 'certificate', 'crossroads', 'seesaw', 'barrier', 'balloon', 'chainlock', 'corkboard', 'cans', 'ledger', 'vesting', 'threeways', 'cloche', 'agegate', 'clock24', 'hazards', 'handoff', 'permit', 'permitcard', 'mailbox', 'sameenv', 'tenpct', 'drawer', 'founders', 'lanyards', 'talkline', 'megaphone', 'shield', 'puzzle', 'letter', 'twodoors', 'courtfree', 'claimlist', 'paintcal', 'popburst', 'neonshop', 'cutaway', 'sunsetglass', 'pixelstairs', 'splitretire', 'claydays', 'origami', 'retiremap', 'metroline', 'boardgame', 'sketchgraph', 'stainedladder', 'stickers', 'oneline', 'diary', 'glassphone', 'mosaic', 'constellation', 'venn', 'terminal', 'memphis', 'stitch', 'thermal', 'spotstage', 'neumorph', 'steelchain', 'lighthouse', 'redact', 'newspaper', 'forecast', 'queue', 'ledcount', 'safetynet', 'binder', 'kanban', 'mediaplayer', 'refcard', 'fridge', 'blueprint', 'smartwatch', 'woodcut', 'papercut', 'swissarrow', 'abacus', 'dashboard', 'skilltree', 'riso', 'lowpoly', 'seal', 'tearpad', 'lifebuoy', 'blocks', 'copier', 'popbook', 'vapor', 'slot', 'rocket', 'traffic', 'lofi', 'shadowplay', 'artdeco', 'isosite', 'cards', 'noir', 'vhs', 'watercolor', 'paperplane', 'baton', 'toytrain', 'treerings', 'aquarium', 'atomic', 'candyjar', 'scissors', 'pinata', 'roundtable', 'megachorus', 'magnifier', 'monitorwall', 'fingerprint', 'keyring', 'envelopeseal', 'scooterbump', 'stencilloop', 'crayondesk', 'mobilebalance', 'safetycard', 'punchclock', 'azulejo', 'anaglyph', 'lacquergold', 'diorama', 'vinylbanner', 'stringart', 'skeuo', 'heatcam', 'rubberhose', 'pinball', 'letterpress', 'clothesline', 'basrelief', 'sumie', 'batik', 'lanternglow', 'passbook', 'pressedflower', 'chiaroscuro', 'bedpov', 'savingjars', 'meetingroom', 'rainumbrella', 'docfolder', 'designerdesk', 'cafehandover', 'gallerywall', 'inventorbench', 'contractmorning', 'canteenboard', 'twostreams', 'farewellstation', 'kitchenform', 'inspectordesk', 'bankapp', 'payslipdesk', 'hourglassdesk', 'coinscale', 'advanceenvelope', 'breakroomvote', 'ballotbox', 'meetingtable', 'umbrellaguard', 'noticeboardteam', 'cashdrawer', 'twopaths', 'deductnote', 'policedesk', 'evidencebox', 'idcardtray', 'atmlocker', 'resignwalk', 'dormgate', 'returnrequest', 'wagestack', 'salesboard', 'allowancejars', 'calcdesk', 'payslipzoom', 'offerinbox', 'canceledstamp', 'daycounter', 'twowaydoor', 'offerfolder', 'summonsmail', 'courtcorridor', 'mediationtable', 'emptychair', 'helpdesk', 'bossorder', 'illegalorder', 'overtimeclock', 'clipboardstack', 'speakupnotes', 'phonefamily', 'finaljudgment', 'probationcard', 'termletter', 'returnwork', 'shopshutter', 'keyhandover', 'closedsign', 'estatebox', 'deadlinecal', 'ssbooklet', 'sspayslip', 'sssafe', 'sswarning', 'ssappcheck'];   // ฉากช่องการ์ตูน (public/guide-comic.js)
// ชื่อจากไฟล์แยกรายเรื่อง (public/guide-panels · guide-cards · guide-covers) เพิ่มให้อัตโนมัติ
const PARTS = partNames(path.join(__dirname, '..', '..', 'public'));
PANEL_SCENES.push(...PARTS.panels);
console.log(`[guide-parts] ไฟล์แยก: ฉาก ${PARTS.panels.length} · การ์ด ${PARTS.cards.length} · ปก ${PARTS.covers.length}`);

// แบบหนังสือที่ Vellum เรียบเรียง (tools/guide-maker/letters.py) · ตัดความยาวทุกช่อง
const cleanLetter = l => ({ from: str(l.from, 120), to: str(l.to, 160), subj: str(l.subj, 160), ref: str(l.ref, 200), att: arr(l.att).map(x => str(x, 120)).filter(Boolean).slice(0, 5), body: arr(l.body).map(x => str(x, 700)).filter(Boolean).slice(0, 6), close: str(l.close, 120) });
function cleanCite(c) {
  const law = str(c?.law, 200), sec = str(c?.sec, 30), label = str(c?.label, 120);
  if (law && sec) return { law, sec, easy: str(c.easy, 600) };
  if (label) return { label, note: str(c.note, 300) };   // อ้างอิงที่ยังไม่มีในคลัง (แสดงเป็นป้ายสีเทา)
  return null;
}

function cleanGuide(g, file) {
  const slug = str(g?.slug, 60);
  if (!/^[a-z0-9-]{2,60}$/.test(slug)) throw new Error(`${file}: slug ต้องเป็น a-z 0-9 และ - เท่านั้น`);
  const title = str(g.title, 160);
  if (!title) throw new Error(`${file}: ไม่มี title`);
  const sections = arr(g.sections).map(s => ({
    title: str(s?.title, 120),
    // ช่องการ์ตูนต้นหัวข้อ (ไม่บังคับ) · scene ตามที่มีใน public/guide-comic.js · say ใส่ **คำ** เพื่อเน้น
    panel: s?.panel && (PANEL_SCENES.includes(s.panel.scene) || /^[a-z0-9]{1,40}$/.test(String(s.panel.scene || '')))   // ฉากจากไฟล์แยกรายเรื่อง: ยอมรับชื่อรูปแบบถูกต้องเสมอ (ภาพที่หาไม่เจอ หน้าเว็บจะข้ามเอง)
      ? { scene: s.panel.scene, mood: okMood(s.panel.mood) ? s.panel.mood : 'happy', say: str(s.panel.say, 140),
      layout: ['left', 'right', 'center'].includes(s.panel.layout) ? s.panel.layout : 'left', bubble: ['talk', 'think', 'shout', 'caption'].includes(s.panel.bubble) ? s.panel.bubble : 'talk' } : null,
    items: arr(s?.items).map(it => ({ q: str(it?.q, 200), a: str(it?.a, 1200), cite: arr(it?.cite).map(cleanCite).filter(Boolean).slice(0, 4), ...(it?.letter && typeof it.letter === 'object' ? { letter: cleanLetter(it.letter) } : {}) }))
      .filter(it => it.q && it.a),
  })).filter(s => s.title && s.items.length);
  if (!sections.length) throw new Error(`${file}: ไม่มีเนื้อหาใน sections`);
  const video = g.video && /^\/videos\/[A-Za-z0-9._\/-]+\.(mp4|webm)$/.test(str(g.video.url, 300))
    ? { url: str(g.video.url, 300), poster: /^\/videos\/[A-Za-z0-9._\/-]+\.(jpg|jpeg|png|webp)$/.test(str(g.video.poster, 300)) ? str(g.video.poster, 300) : '' }
    : null;
  return {
    slug, title,
    category: str(g.category, 60) || 'ทั่วไป',
    categoryIcon: str(g.categoryIcon, 8),          // อีโมจิหน้าหมวด เช่น 🏠
    categoryNote: str(g.categoryNote, 160),        // คำอธิบายใต้ชื่อหมวดในหน้ารวม
    scene: ['condo', 'cardgiftdeed', 'cardusedcar', 'cardhammer', 'cardqueue', 'cardnovate', 'cardwrench', 'cardtwin', 'cardescrow', 'cardproxy', 'cardbroker', 'carddepot', 'cardlend', 'carddeposit', 'cardfence', 'cardbaton', 'cardsummons', 'seizetag', 'chequebook', 'brokenchain', 'paidstamp', 'swapjars', 'memorybox', 'ringledger', 'goldscale', 'paperboatcoin', 'hourglassnote', 'carkeyfob', 'cosignpen', 'houseabacus', 'landdeed', 'appealtray', 'helmetroad', 'punchclockflat', 'lockerkeys', 'stampedfolder', 'hangerrail', 'rosterboard', 'bamboomat', 'resumedesk', 'suitcasemap', 'medkitflat', 'linenchat', 'terrazzocall', 'returnkeys', 'camofold', 'twolanyards', 'office', 'money', 'debt', 'scam', 'contract', 'leave', 'overtime', 'probation', 'payroll', 'social', 'worksite', 'cradle', 'farewell', 'chalk', 'pvd', 'youth', 'border', 'union', 'court', 'wallet', 'porch', 'truck', 'bokeh', 'groovy', 'conveyor', 'shutter', 'chess', 'isoroom', 'foodcart', 'typewriter', 'fireworks', 'nightshift', 'crumple', 'merger', 'giftbox', 'cctv', 'scooter', 'timecard', 'vinyl', 'gouache', 'pastel', 'teaportrait', 'designerportrait', 'fundjar', 'phoneportrait', 'committeeportrait', 'accusedportrait', 'docflatlay', 'paypieces', 'offerplane', 'summonsdoormat', 'ordersticky', 'absencenote', 'storefrontkey', 'stampbook'].concat(PARTS.cards).includes(g.scene) ? g.scene : 'condo',   // ฉากในรูปการ์ด
    mood: okMood(g.mood) ? g.mood : 'curious',   // ท่าน้องม้วน
    coverLayout: ['right', 'polkaframe', 'pricesticker', 'gridpaper', 'rosette', 'arrowloop', 'rivetplate', 'doublemat', 'wavypostmark', 'giftbow', 'rayburst', 'keytag', 'scallopedge', 'stitchpatch', 'waxseal', 'bakertwine', 'summonsclip', 'cornertape', 'chequeedge', 'tallymark', 'receiptspike', 'jigsawedge', 'lacedoily', 'knotframe', 'velvetbox', 'returnarrow', 'tornticket', 'plateframe', 'signline', 'creased', 'deedseal', 'calendarpage', 'roadsign', 'calcbody', 'lockertag', 'docket', 'dressform', 'flipclock', 'napkin', 'scorecard', 'luggagetag', 'stitched', 'corkpin', 'redacted', 'clipboard', 'dogtag', 'badge', 'banner', 'polaroid', 'ticket', 'notebook', 'arch', 'phone', 'postage', 'torn', 'film', 'stack', 'pane', 'tape', 'hex', 'folder', 'ribbon', 'bubble', 'envelope', 'window', 'coin', 'diploma', 'tag', 'hazard', 'mirror', 'split', 'gift', 'lens', 'bandage', 'punch', 'rollup', 'carbon', 'bloom', 'wristband', 'artboard', 'savingsbook', 'banknote', 'ballot', 'evidence', 'flatlay', 'receiptroll', 'ticketstub', 'airmail', 'bubbleframe', 'hangtag', 'postcard', 'perforated'].concat(PARTS.covers).includes(g.coverLayout) ? g.coverLayout : '',   // ปก: "right" = ภาพวงกลมอยู่ขวา · "banner" = ภาพกว้างเต็มบน
    cardText: str(g.cardText, 300),                // คำอธิบายบนการ์ด · ใส่ **คำ** เพื่อไฮไลต์
    coverLines: arr(g.coverLines).map(x => str(x, 60)).filter(Boolean).slice(0, 2),   // ข้อความบนปก (บรรทัดที่ 2 เป็นสีส้ม)
    order: Number.isFinite(g.order) ? g.order : 999,
    minutes: Number.isFinite(g.minutes) ? Math.max(1, Math.min(60, Math.round(g.minutes))) : null,
    updated: /^\d{4}-\d{2}-\d{2}$/.test(str(g.updated, 10)) ? str(g.updated, 10) : '',
    reviewed: g.reviewed === true,
    reviewer: str(g.reviewer, 120),
    intro: str(g.intro, 600),
    summary: arr(g.summary).map(x => str(x, 600)).filter(Boolean).slice(0, 6),
    sections,
    redFlags: arr(g.redFlags).map(f => ({ text: str(f?.text, 300), note: str(f?.note, 400) })).filter(f => f.text).slice(0, 8),
    cta: g.cta && str(g.cta.text, 200) ? { text: str(g.cta.text, 200), button: str(g.cta.button, 60) || 'ตรวจสัญญา', href: /^\/[A-Za-z0-9_\-\/?=&#.]*$/.test(str(g.cta.href, 200)) ? str(g.cta.href, 200) : '/' } : null,
    video,
  };
}

// ---------- สารบัญ + อ่านไฟล์ทีละเรื่อง ----------
// รองรับคู่มือหลักหมื่นเรื่อง: ตอนเปิดเซิร์ฟเวอร์อ่านทุกไฟล์ครั้งเดียวเพื่อตรวจและทำ "สารบัญ" (ข้อมูลการ์ด + คำค้น)
// แล้วทิ้งเนื้อหาเต็มไป · เนื้อหาเต็มอ่านจากไฟล์เฉพาะตอนมีคนเปิด และจำไว้ล่าสุด CACHE_MAX เรื่อง
// (ถ้าวันหนึ่งย้ายไป Postgres แก้แค่ buildIndex/readGuide หน้าเว็บไม่ต้องแก้)
const CACHE_MAX = 200;
// ชื่อกฎหมาย/เลขมาตราแบบเทียบกันได้ระหว่างคู่มือกับคลัง (ตัดปี พ.ศ. วงเล็บ ช่องว่าง เลขไทย)
const TDIG = s => String(s || '').replace(/[๐-๙]/g, d => '๐๑๒๓๔๕๖๗๘๙'.indexOf(d));
export const lawKey = t => TDIG(t).replace(/\(.*?\)/g, '').replace(/พุทธศักราช/g, 'พ.ศ.').replace(/\s*พ\.ศ\.\s*\d{4}.*$/, '').replace(/[\s"“”]+/g, '');
export const secKey = t => TDIG(t).replace(/^\s*(มาตรา|ม\.)\s*/, '').replace(/\s+/g, '');
const plain = t => String(t || '').replace(/\*\*/g, '').toLowerCase();
const cardOf = g => ({ slug: g.slug, title: g.title, category: g.category, categoryIcon: g.categoryIcon, categoryNote: g.categoryNote, scene: g.scene, mood: g.mood, cardText: g.cardText, minutes: g.minutes, updated: g.updated, reviewed: g.reviewed, intro: g.intro || g.summary[0] || '', hasVideo: !!g.video });

export function buildIndex() {
  const list = [], cites = new Map();   // cites: "ชื่อกฎหมาย|มาตรา" → [[slug, ข้อที่]]
  const seen = new Set();
  let files = [];
  try { files = fs.readdirSync(DIR).filter(f => f.endsWith('.json')); }
  catch { console.warn('[guides] ไม่พบโฟลเดอร์ guides'); }
  for (const f of files) {
    try {
      const g = cleanGuide(JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8')), f);
      if (seen.has(g.slug)) throw new Error(`${f}: slug "${g.slug}" ซ้ำกับไฟล์อื่น`);
      seen.add(g.slug);
      // คำค้น: ชื่อเรื่อง ข้อความการ์ด บทนำ สรุป หัวข้อตอน และคำถามทุกข้อ
      const words = [g.title, g.cardText, g.intro, ...g.summary, ...g.sections.flatMap(s => [s.title, ...(s.items || []).map(i => i.q)])];
      list.push({ card: cardOf(g), order: g.order, file: f, find: plain(words.join(' ')).slice(0, 2000) });
      let qn = 0;
      for (const sec of g.sections) for (const it of sec.items) { qn++; for (const c of it.cite) if (c.law && c.sec) { const k = lawKey(c.law) + '|' + secKey(c.sec); if (!cites.has(k)) cites.set(k, []); cites.get(k).push([g.slug, qn]); } }   // จำกัดขนาดคำค้นต่อเรื่อง กันหน่วยความจำบวมเมื่อมีหลายหมื่นเรื่อง
    } catch (e) { console.error('[guides] ข้ามไฟล์', f, '—', e.message); }
  }
  // ในแต่ละหมวด เรื่องใหม่ (order มาก) ขึ้นก่อน
  list.sort((a, b) => a.card.category.localeCompare(b.card.category, 'th') || b.order - a.order || a.card.title.localeCompare(b.card.title, 'th'));
  const bySlug = new Map(list.map(x => [x.card.slug, x]));
  console.log(`[guides] สารบัญคู่มือ ${list.length} เรื่อง`);
  return { list, bySlug, cites };
}

const cache = new Map();   // slug → เนื้อหาเต็ม (จำล่าสุด CACHE_MAX เรื่อง)
export function readGuide(index, slug) {
  const x = index.bySlug.get(slug);
  if (!x) return null;
  if (cache.has(slug)) { const g = cache.get(slug); cache.delete(slug); cache.set(slug, g); return g; }
  let g;
  try { g = cleanGuide(JSON.parse(fs.readFileSync(path.join(DIR, x.file), 'utf8')), x.file); }
  catch (e) { console.error('[guides] อ่านไม่ได้', x.file, '—', e.message); return null; }
  if (g.slug !== slug) return null;
  cache.set(slug, g);
  if (cache.size > CACHE_MAX) cache.delete(cache.keys().next().value);
  return g;
}

// ค้นหา/แบ่งหน้า: ?q=คำค้น&cat=หมวด&offset=0&limit=24
// ตอบ { cats:[{name,icon,note,count,offset,items}], total, all:[{name,icon,count}] }
//   cats = หมวดที่มีผลลัพธ์ (ถ้าระบุ cat จะมีหมวดเดียว) · items = การ์ดช่วง offset..offset+limit ของหมวดนั้น
//   all = ทุกหมวดพร้อมจำนวนทั้งหมด (ไม่สนคำค้น) ใช้ทำปุ่มเลือกหมวด
// คำพ้อง: พิมพ์คำไหนในกลุ่มก็เจอเรื่องที่ใช้อีกคำ (เช่น "ไล่ออก" เจอ "เลิกจ้าง")
const SYN = [
  ['เลิกจ้าง', 'ไล่ออก', 'ให้ออก', 'ปลดออก', 'โดนไล่'], ['ค่าจ้าง', 'เงินเดือน', 'ค่าแรง'], ['เงินประกัน', 'มัดจำ', 'เงินค้ำ'],
  ['ห้องเช่า', 'หอพัก', 'อพาร์ตเมนต์', 'อพาร์ทเมนท์', 'เช่าห้อง', 'เจ้าของหอ', 'ผู้ให้เช่า'], ['มิจฉาชีพ', 'แก๊งคอลเซ็นเตอร์', 'คอลเซ็นเตอร์', 'หลอกลวง', 'สแกม', 'scam'],
  ['ทวงหนี้', 'ตามหนี้', 'ทวงเงิน'], ['ลาคลอด', 'คลอดลูก', 'ตั้งครรภ์', 'ท้อง'], ['บัตรเครดิต', 'บัตรกดเงินสด'], ['คอนโด', 'ห้องชุด', 'อาคารชุด'],
  ['มอเตอร์ไซค์', 'มอไซค์', 'จักรยานยนต์'], ['ค้ำประกัน', 'คนค้ำ', 'ผู้ค้ำ'], ['สามี', 'ผัว'], ['ภรรยา', 'เมีย'], ['แฟน', 'คู่รัก'],
  ['ขายออนไลน์', 'ขายของออนไลน์', 'แม่ค้าออนไลน์', 'ร้านออนไลน์'], ['ประกันสังคม', 'สปส'], ['โอนเงินผิด', 'โอนผิด', 'โอนผิดบัญชี'],
  ['ล่วงเวลา', 'โอที', 'ot', 'ค่าล่วงเวลา'], ['ลาออก', 'ออกจากงาน', 'ใบลาออก'], ['พินัยกรรม', 'สั่งเสีย'], ['ชำรุด', 'ของเสีย', 'พัง'],
];
const SYN_OF = new Map(); SYN.forEach(g => g.forEach(w => SYN_OF.set(w, g)));
const alts = t => SYN_OF.get(t) || [t];
export function searchGuides(index, { q = '', cat = '', offset = 0, limit = 24, admin = false, pub = new Set(), loose = false, votesOf = null, lvOf = null, lv = '' } = {}) {
  const terms = plain(q).split(/\s+/).filter(Boolean).slice(0, 8).map(alts);
  const groups = new Map(), all = new Map();
  for (const x of index.list) {
    const c = x.card;
    if (!admin && !c.reviewed && !pub.has(c.slug)) continue;
    if (!all.has(c.category)) all.set(c.category, { name: c.category, icon: '', count: 0 });
    const A = all.get(c.category); A.count++; if (!A.icon && c.categoryIcon) A.icon = c.categoryIcon;
    if (cat && c.category !== cat) continue;
    if (lv && admin && lvOf && lvOf(c.slug) !== lv) continue;
    if (terms.length && !(loose ? terms.some(g => g.some(t => x.find.includes(t))) : terms.every(g => g.some(t => x.find.includes(t))))) continue;
    if (!groups.has(c.category)) groups.set(c.category, { name: c.category, icon: '', note: '', count: 0, offset, items: [] });
    const G = groups.get(c.category);
    if (!G.icon && c.categoryIcon) G.icon = c.categoryIcon;
    if (!G.note && c.categoryNote) G.note = c.categoryNote;
    if (G.count >= offset && G.items.length < limit) G.items.push(admin ? { ...c, published: c.reviewed || pub.has(c.slug), votes: votesOf ? votesOf(c.slug) : undefined, lv: lvOf ? lvOf(c.slug) : '' } : c);
    G.count++;
  }
  const cats = [...groups.values()];
  return { cats, total: cats.reduce((n, G) => n + G.count, 0), all: [...all.values()] };
}

// ส่ง JSON แบบบีบอัด (brotli/gzip) — ไฟล์ js/css บีบโดย fastStatic อยู่แล้ว แต่ข้อมูลคู่มือจาก API ยังส่งเต็มขนาด
// คู่มือหนึ่งเรื่อง ~26KB → ~4–5KB · ใช้ zlib ของ Node ไม่ต้องลงแพ็กเกจ · บีบไม่สำเร็จจะส่งแบบเดิม
function sendJson(req, res, obj, status = 200) {
  const raw = Buffer.from(JSON.stringify(obj));
  const ae = String(req.headers['accept-encoding'] || '');
  const enc = raw.length < 1024 ? null : /\bbr\b/.test(ae) ? 'br' : /\bgzip\b/.test(ae) ? 'gzip' : null;
  let body = raw;
  if (enc) {
    try { body = enc === 'br' ? zlib.brotliCompressSync(raw, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 5 } }) : zlib.gzipSync(raw, { level: 6 }); }
    catch { body = raw; }
  }
  res.status(status);
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Vary', 'Accept-Encoding');
  if (body !== raw) res.setHeader('Content-Encoding', enc);
  res.setHeader('Content-Length', body.length);
  res.end(body);
}

export function mountGuides(app, { getUserFromRequest, isAdmin, pool }) {
  const index = buildIndex();
  // ผลตรวจอัตโนมัติ (tools/guide-maker/audit.py → guides-audit.json) แสดงเฉพาะแอดมิน
  let audit = { guides: {}, summary: null, at: '' };
  try { audit = JSON.parse(fs.readFileSync(path.join(__dirname, 'guides-audit.json'), 'utf8')); } catch {}
  const lvOf = slug => audit.guides?.[slug]?.lv || '';
  // เปิดให้คนทั่วไปอ่าน (แอดมินกดจากหน้าเว็บ) — เก็บในตาราง lib_guide_publish เพราะไฟล์บน Render หายทุกครั้งที่ deploy
  // แยกจาก "reviewed" (ตรวจโดยนักกฎหมาย) · เรื่องที่เปิดแต่ยังไม่ตรวจ หน้าเว็บยังขึ้นป้าย "รอนักกฎหมายตรวจ" ตามจริง
  const pub = new Set();
  let pubReady = false;
  (async () => {
    if (!pool) return;
    for (let i = 1; i <= 5; i++) {
      try {
        await pool.query(`CREATE TABLE IF NOT EXISTS lib_guide_publish (slug TEXT PRIMARY KEY, published BOOLEAN NOT NULL, by_email TEXT, at TIMESTAMPTZ NOT NULL DEFAULT now())`);
        const r = await pool.query('SELECT slug FROM lib_guide_publish WHERE published');
        r.rows.forEach(x => pub.add(x.slug)); pubReady = true;
        console.log(`[guides] เปิดให้คนทั่วไปอ่าน ${pub.size} เรื่อง (จากฐานข้อมูล)`); return;
      } catch (e) { console.error(`[guides] อ่านสถานะเผยแพร่ไม่ได้ (${i}/5):`, e.message); await new Promise(r => setTimeout(r, i * 4000)); }
    }
  })();
  // ช่วงตรวจข้อมูลใหม่ทีละเรื่อง (11 ธ.ค. 2569): ถ้า lockdown เปิดอยู่ คนทั่วไปเห็นเฉพาะเรื่องที่อยู่ใน guides-verified.json
  // (เทียบตัวบทแล้ว) · แอดมินยังเห็นทุกเรื่อง · ปุ่มเผยแพร่ในหน้าเว็บไม่มีผลจนกว่าจะปิด lockdown
  let VER = { lockdown: false, verified: {} };
  try { VER = JSON.parse(fs.readFileSync(path.join(__dirname, 'guides-verified.json'), 'utf8')); VER.verified = VER.verified || {}; console.log(`[guides] lockdown=${!!VER.lockdown} เทียบตัวบทแล้ว ${Object.keys(VER.verified).length} เรื่อง`); } catch (e) { console.error('[guides] อ่าน guides-verified.json ไม่ได้:', e.message); }
  const shown = { has: slug => VER.lockdown ? !!VER.verified[slug] : pub.has(slug) };
  const visible = c => !!c && (c.reviewed || shown.has(c.slug));
  // 👍👎 ช่วยได้ไหม — กันกดมั่ว: 1 เครื่อง 1 เสียงต่อเรื่อง (เปลี่ยนใจได้), จำกัดต่อ IP, ต้องอยู่ในหน้าอย่างน้อย 20 วิ,
  // เก็บแค่รหัสแฮช (ไม่เก็บ IP จริง) · แสดงผลต่อสาธารณะเมื่อมีอย่างน้อย 10 เสียง
  const votes = new Map();   // slug → { up, down, why: {reason: n} }
  const SALT = process.env.VOTE_SALT || process.env.SESSION_SECRET || 'vellum-guide-votes';
  const hash = t => crypto.createHash('sha256').update(SALT + '|' + t).digest('hex').slice(0, 32);
  const ipHits = new Map();   // ipHash → [เวลา] (ในหน่วยความจำ ล้างทุกชั่วโมง)
  setInterval(() => ipHits.clear(), 3600e3).unref?.();
  const tally = (slug, v, why, d = 1) => { const t = votes.get(slug) || { up: 0, down: 0, why: {} }; if (v > 0) t.up += d; else { t.down += d; if (why) t.why[why] = (t.why[why] || 0) + d; } votes.set(slug, t); };
  let votesReady = false;
  (async () => {
    if (!pool) return;
    for (let i = 1; i <= 5; i++) {
      try {
        await pool.query(`CREATE TABLE IF NOT EXISTS lib_guide_votes (slug TEXT NOT NULL, voter TEXT NOT NULL, ip TEXT, vote SMALLINT NOT NULL, reason TEXT, at TIMESTAMPTZ NOT NULL DEFAULT now(), PRIMARY KEY (slug, voter))`);
        const r = await pool.query('SELECT slug, vote, reason FROM lib_guide_votes');
        r.rows.forEach(x => tally(x.slug, x.vote, x.reason)); votesReady = true; return;
      } catch (e) { console.error(`[guides] อ่านโหวตไม่ได้ (${i}/5):`, e.message); await new Promise(r => setTimeout(r, i * 4000)); }
    }
  })();
  const WHY = ['อ่านยาก', 'ไม่ตรงปัญหา', 'ข้อมูลน่าจะผิด', 'สั้นไป'];
  app.post('/api/guides/:slug/vote', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    const origin = String(req.headers.origin || '');
    if (origin && origin.replace(/^https?:\/\//, '') !== String(req.headers.host || '')) return res.status(403).json({ error: 'คำขอไม่ถูกต้อง' });
    const slug = String(req.params.slug), x = index.bySlug.get(slug);
    if (!x || !visible(x.card)) return res.status(404).json({ error: 'ไม่พบคู่มือนี้' });
    if (!pool || !votesReady) return res.status(503).json({ error: 'ยังบันทึกไม่ได้ ลองใหม่อีกสักครู่' });
    const b = req.body || {}, v = b.v === 1 ? 1 : b.v === -1 ? -1 : 0;
    const vid = /^[a-z0-9]{16,40}$/.test(String(b.vid || '')) ? String(b.vid) : '';
    if (!v || !vid) return res.status(400).json({ error: 'ข้อมูลไม่ครบ' });
    if (!(Number(b.secs) >= 20)) return res.status(429).json({ error: 'อ่านอีกสักนิดก่อนนะ แล้วค่อยให้คะแนน' });
    const ip = hash(String(req.headers['x-forwarded-for'] || req.socket?.remoteAddress || '').split(',')[0].trim());
    const hits = (ipHits.get(ip) || []).filter(t => Date.now() - t < 3600e3);
    if (hits.length >= 30) return res.status(429).json({ error: 'ให้คะแนนถี่เกินไป ลองใหม่ภายหลัง' });
    hits.push(Date.now()); ipHits.set(ip, hits);
    const why = v < 0 && WHY.includes(b.why) ? b.why : null, voter = hash('v|' + vid);
    try {
      const old = await pool.query('SELECT vote, reason FROM lib_guide_votes WHERE slug = $1 AND voter = $2', [slug, voter]);
      // IP เดียวกันโหวตเรื่องเดียวกันได้ไม่เกิน 3 เครื่อง (บ้าน/ออฟฟิศใช้เน็ตร่วมกันได้ แต่ปั๊มด้วยการล้างเครื่องไม่ได้)
      if (!old.rows.length) { const c = await pool.query('SELECT count(*)::int AS n FROM lib_guide_votes WHERE slug = $1 AND ip = $2', [slug, ip]); if (c.rows[0].n >= 3) return res.status(429).json({ error: 'เครือข่ายนี้ให้คะแนนเรื่องนี้ครบแล้ว ขอบคุณครับ' }); }
      await pool.query(`INSERT INTO lib_guide_votes (slug, voter, ip, vote, reason, at) VALUES ($1, $2, $3, $4, $5, now())
                        ON CONFLICT (slug, voter) DO UPDATE SET vote = EXCLUDED.vote, reason = EXCLUDED.reason, at = now()`, [slug, voter, ip, v, why]);
      if (old.rows.length) tally(slug, old.rows[0].vote, old.rows[0].reason, -1);
      tally(slug, v, why);
      res.json({ ok: true });
    } catch (e) { console.error('[guides] vote:', e.message); res.status(500).json({ error: 'บันทึกไม่สำเร็จ' }); }
  });
  // ✅ อ่านจบต่อบัญชี (lib_guide_reads) — ซิงก์ "อ่านแล้ว" ให้ตรงกันทุกเครื่อง (มือถือ/คอม/โน้ตบุ๊ก) · 1 แถวต่อผู้ใช้ต่อเรื่อง (ไม่ซ้ำ)
  // pct เก็บค่าสูงสุด · done_at ตั้งครั้งแรกที่ถึง 100 แล้วไม่เปลี่ยน (อ่านซ้ำไม่หายและไม่นับซ้ำ)
  let readsReady = false;
  (async () => {
    if (!pool) return;
    for (let i = 1; i <= 5; i++) {
      try {
        await pool.query(`CREATE TABLE IF NOT EXISTS lib_guide_reads (user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE, slug TEXT NOT NULL,
          pct SMALLINT NOT NULL DEFAULT 0, done_at TIMESTAMPTZ, updated_at TIMESTAMPTZ NOT NULL DEFAULT now(), PRIMARY KEY (user_id, slug))`);
        readsReady = true; return;
      } catch (e) { console.error(`[guides] สร้างตารางอ่านจบไม่ได้ (${i}/5):`, e.message); await new Promise(r => setTimeout(r, i * 4000)); }
    }
  })();
  const jout = (res, code, o) => { res.statusCode = code; res.setHeader('Content-Type', 'application/json; charset=utf-8'); res.end(JSON.stringify(o)); };
  const SNAP = ['slug', 'title', 'category', 'categoryIcon', 'scene', 'mood', 'cardText', 'intro', 'minutes', 'updated', 'reviewed'];
  const snapCard = c => Object.fromEntries(SNAP.map(k => [k, c[k]]));
  app.get('/api/guides/me/reads', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    let u = null; try { u = await getUserFromRequest(req); } catch {}
    if (!u) return jout(res, 401, { error: 'ยังไม่ได้เข้าสู่ระบบ' });
    if (!readsReady) return jout(res, 503, { error: 'ยังไม่พร้อม' });
    try {
      const r = await pool.query('SELECT slug, pct, done_at, updated_at FROM lib_guide_reads WHERE user_id = $1 ORDER BY updated_at DESC LIMIT 2000', [u.id]);
      jout(res, 200, { who: crypto.createHash('sha256').update('reads|' + u.id).digest('hex').slice(0, 12), reads: r.rows.map(x => { const g = index.bySlug.get(x.slug); return { slug: x.slug, p: x.pct, done: x.done_at, t: +new Date(x.updated_at), c: g ? snapCard(g.card) : null }; }) });
    } catch (e) { console.error('[guides] reads:', e.message); jout(res, 500, { error: 'โหลดไม่สำเร็จ' }); }
  });
  app.post('/api/guides/me/reads', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    const origin = String(req.headers.origin || '');
    if (origin && origin.replace(/^https?:\/\//, '') !== String(req.headers.host || '')) return jout(res, 403, { error: 'คำขอไม่ถูกต้อง' });
    let u = null; try { u = await getUserFromRequest(req); } catch {}
    if (!u) return jout(res, 401, { error: 'ยังไม่ได้เข้าสู่ระบบ' });
    if (!readsReady) return jout(res, 503, { error: 'ยังไม่พร้อม' });
    const items = arr(req.body?.items).slice(0, 400).map(x => ({ slug: String(x?.slug || ''), p: Math.max(0, Math.min(100, Math.round(Number(x?.p) || 0))) }))
      .filter((x, i, A) => x.p > 0 && index.bySlug.has(x.slug) && A.findIndex(y => y.slug === x.slug) === i);
    if (!items.length) return jout(res, 200, { ok: true, n: 0 });
    try {
      await pool.query(`INSERT INTO lib_guide_reads (user_id, slug, pct, done_at, updated_at)
          SELECT $1, t.slug, t.p, CASE WHEN t.p >= 100 THEN now() END, now() FROM unnest($2::text[], $3::int[]) AS t(slug, p)
        ON CONFLICT (user_id, slug) DO UPDATE SET pct = GREATEST(lib_guide_reads.pct, EXCLUDED.pct),
          done_at = COALESCE(lib_guide_reads.done_at, EXCLUDED.done_at), updated_at = now()`, [u.id, items.map(x => x.slug), items.map(x => x.p)]);
      jout(res, 200, { ok: true, n: items.length });
    } catch (e) { console.error('[guides] save reads:', e.message); jout(res, 500, { error: 'บันทึกไม่สำเร็จ' }); }
  });
  const voteOut = (slug, admin) => { const t = votes.get(slug) || { up: 0, down: 0, why: {} }; const n = t.up + t.down; return admin ? t : n >= 10 ? { up: t.up, down: t.down } : { few: true }; };
  const viewerIsAdmin = async req => { try { const u = await getUserFromRequest(req); return !!u && isAdmin(u); } catch { return false; } };
  const int = (v, d, lo, hi) => { const n = parseInt(v, 10); return Number.isFinite(n) ? Math.max(lo, Math.min(hi, n)) : d; };

  app.get('/api/guides', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    const admin = await viewerIsAdmin(req);
    const qs = req.query || {};
    const opt = { q: str(qs.q, 80), cat: str(qs.cat, 80), offset: int(qs.offset, 0, 0, 1e7), limit: int(qs.limit, 24, 1, 60), admin, pub: shown, votesOf: s => votes.get(s), lvOf, lv: ['red', 'yellow', 'green'].includes(qs.lv) ? qs.lv : '' };
    let out = searchGuides(index, opt);
    if (!out.total && /\s/.test(opt.q.trim())) { out = searchGuides(index, { ...opt, loose: true }); out.loose = true; }
    if (!out.total && opt.q.trim().length >= 4 && !opt.cat) {   // พิมพ์เป็นประโยคติดกัน → ใช้การจับคำแบบถามด้วยภาษาคน
      const { scored } = rankAsk(opt.q, admin);
      if (scored.length) { const items = scored.slice(opt.offset, opt.offset + opt.limit).map(([, x]) => x.card);
        out = { cats: [{ name: 'ที่ตรงกับปัญหาของคุณ', icon: '🔎', note: 'เรียงจากเรื่องที่น่าจะตรงที่สุด', count: items.length, offset: opt.offset, items }], total: items.length, all: out.all, loose: true }; }
    }   // หลายคำแล้วไม่เจอ → เอาเรื่องที่ตรงบางคำ
    if (admin) {   // แอดมิน: จำนวนที่เปิดให้คนทั่วไปอ่านแล้ว (รวม/รายหมวด)
      const byCat = {}; let n = 0;
      for (const x of index.list) if (visible(x.card)) { n++; byCat[x.card.category] = (byCat[x.card.category] || 0) + 1; }
      out.pub = { total: n, all: index.list.length, byCat, ready: pubReady };
      out.audit = audit.summary ? { at: audit.at, levels: audit.summary.levels } : null;
    }
    sendJson(req, res, { ...out, isAdmin: admin });
  });

  // ค้นหาแบบเข้าใจภาษาคน (Smart Search) · ผลเรียงตามความเกี่ยวข้อง ไม่จัดกลุ่มตามหมวด · ไม่เติมผลที่ไม่เกี่ยวข้อง
  let finder = null;
  const getFinder = () => { if (!finder) { const t = Date.now(); finder = buildSearch(index, DIR); console.log(`[guides] ดัชนีค้นหา ${finder.size} เรื่อง (${Date.now() - t}ms)`); } return finder; };
  setTimeout(() => { try { getFinder().suggest('', { visible: c => visible(c), admin: false }); } catch (e) { console.error('[guides] สร้างดัชนีค้นหาไม่ได้:', e.message); } }, 1500).unref?.();
  app.get('/api/guides/search', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    try {
      const admin = await viewerIsAdmin(req), qs = req.query || {};
      const q = str(qs.q, 100); if (!q) return sendJson(req, res, { total: 0, items: [], empty: true });
      const type = ['problem', 'know', 'doc', 'qa', 'law'].includes(qs.type) ? qs.type : '';
      const out = getFinder().search(q, { cat: str(qs.cat, 80), type, sort: qs.sort === 'latest' ? 'latest' : '', since: str(qs.since, 10), offset: int(qs.offset, 0, 0, 1e5), limit: int(qs.limit, 20, 1, 40), admin, visible: c => visible(c),
        decorate: c => admin ? { ...c, published: visible(c), lv: lvOf(c.slug) } : c });
      sendJson(req, res, { ...out, isAdmin: admin });
    } catch (e) { console.error('[guides] search:', e.message); sendJson(req, res, { error: 'ระบบค้นหาขัดข้อง' }, 500); }
  });
  app.get('/api/guides/suggest', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    try {
      const admin = await viewerIsAdmin(req);
      sendJson(req, res, getFinder().suggest(str((req.query || {}).q, 60), { visible: c => visible(c), admin }));
    } catch (e) { console.error('[guides] suggest:', e.message); sendJson(req, res, { error: 'ระบบแนะนำคำค้นขัดข้อง' }, 500); }
  });

  // ถามด้วยภาษาคน: "นายจ้างไม่จ่ายโอที" → ตัดคำไทย + คำพ้อง → คู่มือที่ตรงที่สุด + มาตราที่คู่มือเหล่านั้นอ้างบ่อย
  const SEG = (() => { try { return new Intl.Segmenter('th', { granularity: 'word' }); } catch { return null; } })();
  const STOP = new Set(['ไม่', 'ทำ', 'ไง', 'ดี', 'ได้', 'ไหม', 'มั้ย', 'จะ', 'ยังไง', 'อย่างไร', 'คือ', 'มี', 'ให้', 'ของ', 'ที่', 'เรา', 'ผม', 'ฉัน', 'หนู', 'เขา', 'แล้ว', 'ก็', 'กับ', 'และ', 'หรือ', 'แต่', 'เป็น', 'อยู่', 'ไป', 'มา', 'ว่า', 'โดน', 'ถูก', 'ช่วย', 'หน่อย', 'ครับ', 'ค่ะ', 'คะ', 'นะ', 'บ้าง', 'อะไร', 'ทำไม', 'เมื่อไร', 'เท่าไร', 'กี่', 'ต้อง', 'ควร', 'อยาก', 'เลย', 'ยัง', 'จริง', 'คน', 'เรื่อง', 'กรณี']);
  const askTerms = q => {
    const raw = plain(q).replace(/[?？!.,"'“”()]/g, ' ');
    const groups = [], seen = new Set();
    const add = (g, w) => { const k = g.join('|'); if (!seen.has(k)) { seen.add(k); groups.push({ alts: g, w }); } };
    for (const g of SYN) if (g.some(w => raw.includes(w))) add(g, 3);   // วลีที่รู้จัก (กันตัดคำผิด เช่น โอที)
    const words = SEG ? [...SEG.segment(raw)].filter(x => x.isWordLike).map(x => x.segment.trim()) : raw.split(/\s+/);
    for (let i = 0; i < words.length; i++) {
      const w = words[i]; if (!w || STOP.has(w)) continue;
      if (w.length >= 2 && !SYN.some(g => g.some(x => x.includes(w)) && groups.some(G => G.alts === g))) add(alts(w), w.length >= 4 ? 2 : 1);
      const pair = w + (words[i + 1] || ''); if (words[i + 1] && pair.length >= 4 && !STOP.has(words[i + 1])) add([pair], 2.5);
    }
    return groups.slice(0, 12);
  };
  const rankAsk = (q, admin) => {
    const groups = askTerms(q);
    const scored = [];
    for (const x of index.list) {
      if (!admin && !visible(x.card)) continue;
      let sc = 0, strong = 0;
      const tt = plain(x.card.title + ' ' + (x.card.cardText || ''));
      for (const G of groups) if (G.alts.some(a => x.find.includes(a))) { sc += G.w * (G.alts.some(a => tt.includes(a)) ? 2.2 : 1); if (G.w >= 2) strong++; }
      sc *= 1 + 0.25 * strong;
      if (sc && strong) scored.push([sc, x]);
    }
    scored.sort((a, b) => b[0] - a[0] || a[1].order - b[1].order);
    return { groups, scored };
  };
  app.get('/api/guides/ask', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    const admin = await viewerIsAdmin(req);
    const q = str((req.query || {}).q, 120); if (!q) return sendJson(req, res, { guides: [], secs: [], terms: [] });
    const { groups, scored } = rankAsk(q, admin);
    const top = scored.slice(0, 15);
    const secs = new Map();
    // มาตราที่คู่มือชุดบนอ้าง (ถ่วงตามคะแนนคู่มือ)
    const topSet = new Map(top.map(([sc, x]) => [x.card.slug, sc]));
    for (const [k, arr] of index.cites) for (const [slug] of arr) if (topSet.has(slug)) { const v = secs.get(k) || { n: 0, g: new Set() }; if (!v.g.has(slug)) { v.g.add(slug); v.n += topSet.get(slug); } secs.set(k, v); }
    const secOut = [...secs].sort((a, b) => b[1].n - a[1].n).slice(0, 6).map(([k, v]) => { const [law, sec] = k.split('|'); return { law, sec, guides: v.g.size }; });
    sendJson(req, res, { terms: (() => { const syn = groups.filter(g => g.w === 3).map(g => g.alts[0]); const w = groups.filter(g => g.w === 2 && g.alts[0].length >= 4 && !syn.some(x => x.includes(g.alts[0]) || g.alts[0].includes(x))).map(g => g.alts[0]); return [...new Set([...syn, ...w])].slice(0, 5); })(), total: Math.min(scored.length, 60), guides: top.slice(0, 6).map(([, x]) => x.card), secs: secOut });
  });

  // จำนวนคู่มือต่อกฎหมาย (ใช้ติดป้ายในรายการคลังกฎหมาย) · { lawKey: จำนวนเรื่อง }
  let lcCache = { at: 0, pub: null, adm: null };
  app.get('/api/guides/law-counts', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    const admin = await viewerIsAdmin(req), k = admin ? 'adm' : 'pub';
    if (!lcCache[k] || Date.now() - lcCache.at > 60e3) {
      const per = new Map();
      for (const [key, arr] of index.cites) { const lk = key.split('|')[0]; for (const [slug] of arr) { const x = index.bySlug.get(slug); if (!x || !(admin || visible(x.card))) continue; if (!per.has(lk)) per.set(lk, new Set()); per.get(lk).add(slug); } }
      lcCache = { ...lcCache, at: Date.now(), [k]: Object.fromEntries([...per].map(([a, b]) => [a, b.size])) };
    }
    sendJson(req, res, { counts: lcCache[k] });
  });

  // คลังกฎหมาย ↔ คู่มือ: กฎหมายฉบับนี้/มาตรานี้ มีคู่มือภาษาง่ายเรื่องไหนอธิบาย
  // ?law=ชื่อกฎหมาย → { total, secs:{มาตรา:จำนวนเรื่อง}, guides:[การ์ด 8 เรื่องที่อ้างบ่อยสุด] }
  // ?law=…&sec=… → { items:[{ slug, title, category, categoryIcon, q, id }] }
  // 🖼 ภาพประกอบของกฎหมายหลายฉบับในคำขอเดียว (หน้าแรกคลัง): ฉากการ์ดของคู่มือที่อ้างฉบับนั้นมากที่สุด
  app.get('/api/guides/law-scenes', async (req, res) => {
    const admin = await viewerIsAdmin(req);
    res.setHeader('Cache-Control', admin ? 'no-store' : 'public, max-age=300');
    const laws = String((req.query || {}).laws || '').split('|').slice(0, 24).map(x => x.trim()).filter(Boolean), out = {};
    for (const law of laws) {
      const lk = lawKey(str(law, 200)); if (!lk) continue;
      const per = new Map();
      for (const [k, arr] of index.cites) { if (!k.startsWith(lk + '|')) continue; for (const a of arr) { const x = index.bySlug.get(a[0]); if (x && (admin || visible(x.card)) && x.card.scene) per.set(a[0], (per.get(a[0]) || 0) + 1); } }
      const best = [...per].sort((a, b) => b[1] - a[1])[0];
      if (best) { const c = index.bySlug.get(best[0]).card; out[law] = { slug: c.slug, scene: c.scene }; }
    }
    sendJson(req, res, { scenes: out });
  });
  app.get('/api/guides/by-law', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    const admin = await viewerIsAdmin(req);
    const lk = lawKey(str((req.query || {}).law, 200)), sk = secKey(str((req.query || {}).sec, 30));
    if (!lk) return sendJson(req, res, { error: 'ไม่ได้ระบุกฎหมาย' }, 400);
    const ok = slug => { const x = index.bySlug.get(slug); return x && (admin || visible(x.card)) ? x.card : null; };
    const qOf = (slug, n) => { const g = readGuide(index, slug); return g ? g.sections.flatMap(s => s.items)[n - 1]?.q || '' : ''; };
    if (sk) {
      const seen = new Set(), items = [];
      for (const [slug, n] of index.cites.get(lk + '|' + sk) || []) {
        const c = ok(slug); if (!c || seen.has(slug + n)) continue; seen.add(slug + n);
        items.push({ slug, title: c.title, category: c.category, categoryIcon: c.categoryIcon, id: 'q' + n, q: items.length < 12 ? qOf(slug, n) : '' });
        if (items.length >= 30) break;
      }
      return sendJson(req, res, { items });
    }
    const secs = {}, per = new Map();
    for (const [k, arr] of index.cites) {
      if (!k.startsWith(lk + '|')) continue;
      const set = new Set(arr.map(a => a[0]).filter(ok)); if (!set.size) continue;
      secs[k.slice(lk.length + 1)] = set.size;
      set.forEach(sl => per.set(sl, (per.get(sl) || 0) + 1));
    }
    const guides = [...per].sort((a, b) => b[1] - a[1]).slice(0, 8).map(([sl]) => ok(sl));
    sendJson(req, res, { total: per.size, secs, guides });
  });

  app.get('/api/guides/:slug', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    const g = readGuide(index, String(req.params.slug));
    const admin = await viewerIsAdmin(req);
    if (!g || (!visible(g) && !admin)) return sendJson(req, res, { error: 'ไม่พบคู่มือนี้' }, 404);
    sendJson(req, res, { ...g, published: visible(g), votes: voteOut(g.slug, admin), lawChanged: audit.guides?.[g.slug]?.lawChanged || null, checkedAt: VER.verified?.[g.slug] || null, ...(admin ? { audit: audit.guides?.[g.slug] || null, auditAt: audit.at } : {}), isAdmin: admin });
  });

  // แอดมิน: เปิด/ปิดให้คนทั่วไปอ่าน · body { slugs:[...] } หรือ { category:"..." } และ { on:true|false }
  app.post('/api/guides/admin/publish', async (req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    const origin = String(req.headers.origin || '');
    if (origin && origin.replace(/^https?:\/\//, '') !== String(req.headers.host || '')) return res.status(403).json({ error: 'คำขอไม่ได้มาจากหน้าเว็บนี้' });
    let user = null; try { user = await getUserFromRequest(req); } catch {}
    if (!user) return res.status(401).json({ error: 'ยังไม่ได้เข้าสู่ระบบ' });
    if (!isAdmin(user)) return res.status(403).json({ error: 'บัญชีนี้ไม่มีสิทธิ์แอดมิน' });
    if (VER.lockdown) return res.status(409).json({ error: 'ช่วงตรวจข้อมูลใหม่: เรื่องจะเผยแพร่เมื่อเทียบตัวบทแล้วเท่านั้น (ดู guides-verified.json)' });
    if (!pool || !pubReady) return res.status(503).json({ error: 'ฐานข้อมูลยังไม่พร้อม ลองใหม่อีกสักครู่' });
    const b = req.body || {}, on = b.on === true;
    let slugs = Array.isArray(b.slugs) ? b.slugs.map(x => str(x, 60)).filter(x => index.bySlug.has(x)) : [];
    const cat = str(b.category, 60);
    if (cat) slugs = index.list.filter(x => x.card.category === cat && (!b.onlyGreen || lvOf(x.card.slug) === 'green')).map(x => x.card.slug);
    slugs = [...new Set(slugs)].slice(0, 5000);
    if (!slugs.length) return res.status(400).json({ error: 'ไม่พบเรื่องที่เลือก' });
    try {
      await pool.query(`INSERT INTO lib_guide_publish (slug, published, by_email, at) SELECT unnest($1::text[]), $2, $3, now()
                        ON CONFLICT (slug) DO UPDATE SET published = EXCLUDED.published, by_email = EXCLUDED.by_email, at = now()`, [slugs, on, String(user.email || '')]);
      slugs.forEach(x => on ? pub.add(x) : pub.delete(x));
      res.json({ ok: true, count: slugs.length, on, total: index.list.filter(x => visible(x.card)).length });
    } catch (e) { console.error('[guides] publish:', e.message); res.status(500).json({ error: 'บันทึกไม่สำเร็จ ลองใหม่อีกครั้ง' }); }
  });

  mountComic(app, path.dirname(GUIDE_PAGE));
  mountParts(app, path.dirname(GUIDE_PAGE));   // ภาพการ์ด/ปกแยกรายเรื่อง (/guide-cards.js, /guide-covers.css)   // ภาพการ์ตูนแยกรายฉาก (/guide-comic-core.js, /guide-comic-scenes.js)

  // หน้าคู่มือ: ใส่ชื่อเรื่อง/คำอธิบาย/รูปพรีวิวของเรื่องนั้นลงใน <head> → ส่งลิงก์ใน LINE/Facebook แล้วขึ้นชื่อเรื่องจริง
  // (เรื่องที่ยังไม่ผ่านการตรวจใช้ข้อมูลกลางของหน้าเรียนรู้ ไม่เปิดเผยชื่อฉบับร่าง) · อ่านไม่ได้ก็ส่งไฟล์เดิม
  const OG_IMG = { 'ค้าขายและแบรนด์': 'trade', 'เงินและหนี้': 'money', 'งานและนายจ้าง': 'work', 'ที่อยู่อาศัย': 'home', 'ภัยออนไลน์': 'scam', 'สัญญาทั่วไป': 'contract' };
  const ha = t => String(t || '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  let tpl = null, tplAt = 0;
  const template = () => {
    try { const st = fs.statSync(GUIDE_PAGE); if (!tpl || st.mtimeMs !== tplAt) { tpl = fs.readFileSync(GUIDE_PAGE, 'utf8'); tplAt = st.mtimeMs; } } catch { tpl = null; }
    return tpl;
  };
  const page = (req, res) => {
    res.setHeader('Cache-Control', 'no-cache');
    const html = template();
    if (!html) return res.sendFile(GUIDE_PAGE);
    const host = /^[a-z0-9.-]+(:\d+)?$/i.test(String(req.headers.host || '')) ? req.headers.host : 'vellumcheck.com';
    const origin = (req.secure || /^https/.test(String(req.headers['x-forwarded-proto'] || '')) || !/^localhost|^127\./.test(host) ? 'https://' : 'http://') + host;
    const slug = req.params.slug ? String(req.params.slug) : '';
    const x = slug ? index.bySlug.get(slug) : null;
    const c = x && visible(x.card) ? x.card : null;
    const title = c ? `${c.title} · เรียนรู้ · Vellum` : 'เรียนรู้กฎหมายแบบภาษาง่าย · Vellum';
    const desc = c ? plain(c.cardText || c.intro).replace(/\s+/g, ' ').slice(0, 180) || 'คู่มือกฎหมายภาษาง่าย พร้อมตัวบทจริงทุกข้อ'
      : 'คู่มือกฎหมายภาษาง่ายตามเรื่องในชีวิตจริง อ่านง่าย พร้อมลิงก์ไปตัวบทจริงทุกข้อ';
    const img = `${origin}/og-guide-${(c && OG_IMG[c.category]) || 'all'}.jpg`;
    const url = `${origin}/guide${c ? '/' + c.slug : ''}`;
    const meta = `<meta property="og:type" content="${c ? 'article' : 'website'}">\n<meta property="og:site_name" content="Vellum เรียนรู้">\n<meta property="og:locale" content="th_TH">\n`
      + `<meta property="og:title" content="${ha(c ? c.title : 'รู้ก่อนเซ็น เรื่องที่คุณเจอ · Vellum เรียนรู้')}">\n<meta property="og:description" content="${ha(desc)}">\n`
      + `<meta property="og:url" content="${ha(url)}">\n<meta property="og:image" content="${ha(img)}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n`
      + `<meta name="twitter:card" content="summary_large_image">\n<link rel="canonical" href="${ha(url)}">\n`;
    const out = html.replace(/<title>[^<]*<\/title>/, `<title>${ha(title)}</title>`)
      .replace(/<meta name="description" content="[^"]*">/, `<meta name="description" content="${ha(desc)}">\n${meta}`);
    res.setHeader('Content-Type', 'text/html; charset=utf-8');
    res.end(out);
  };
  app.get('/guide', page);
  app.get('/guide/:slug', page);
}
