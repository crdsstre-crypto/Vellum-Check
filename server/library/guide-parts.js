// ภาพและปกของคู่มือแยกเป็นไฟล์เล็กรายเรื่อง — เพิ่มเรื่องใหม่ = อัปโหลดไฟล์ใหม่ ไม่ต้องแก้ไฟล์ใหญ่ (guide-comic.js / guide-scenes.js / guide.css เก็บไว้เป็นของเดิม)
//   public/guide-panels/<slug>.panels.js   ภาพช่องการ์ตูน  VCPanels({ ชื่อฉาก: function (k) {...}, ... });
//   public/guide-cards/<slug>.card.js      ภาพการ์ด       VCCards({ ชื่อการ์ด: function (k) {...} });
//   public/guide-covers/<slug>.cover.css   แบบปก          .gd-cover[data-layout="ชื่อปก"] ...
// เซิร์ฟเวอร์รวมให้เอง: /guide-cards.js · /guide-covers.css (no-cache + ETag ไม่ต้องเพิ่มเลข ?v=) · ภาพช่องการ์ตูนส่งผ่าน comic-split.js
// ชื่อฉาก/การ์ด/ปกในไฟล์เหล่านี้ถูกเพิ่มเข้ารายชื่อที่อนุญาตของ guide-api.js อัตโนมัติ
//
// v2 (30 พ.ย. 69) ทำให้หน้าคู่มือโหลดเร็วขึ้นบนเครื่องเซิร์ฟเวอร์ CPU ต่ำ — เดิมคนแรกหลังเปิดเครื่องรอ 1–2 นาที เพราะ
//   (1) รันไฟล์ภาพทุกไฟล์ (~2,700 ไฟล์ ~50MB) ใน vm ทีละ context หลายรอบ (ตอนเปิดเครื่อง + ตอนขอ /guide-cards.js + ตอนขอภาพการ์ตูน)
//   (2) บีบ /guide-cards.js และ /guide-covers.css ด้วย brotli ระดับ 11 แบบบล็อกเซิร์ฟเวอร์ (ไฟล์ละ ~6MB)
// ตอนนี้: หาชื่อด้วย regex (ผลตรงกับการรันจริงทุกชื่อ) · รวม /guide-cards.js แบบต่อไฟล์ ไม่ต้องรัน (ตรวจแค่ว่า syntax ถูก)
//   · ภาพการ์ตูนรันเฉพาะไฟล์ที่มีคนขอ (comic-split.js) · บีบระดับเร็วก่อน แล้วค่อยอัปเกรดเป็นระดับ 11 เบื้องหลังแบบไม่บล็อก
//   · ตัดคอมเมนต์ใน /guide-covers.css · เตรียมไฟล์รวมไว้ตั้งแต่เปิดเครื่อง
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import zlib from 'node:zlib';
import crypto from 'node:crypto';

const DIRS = { panels: ['guide-panels', '.panels.js'], cards: ['guide-cards', '.card.js'], covers: ['guide-covers', '.cover.css'] };
const NAME = /^[a-z0-9]{1,40}$/;
// ชื่อฟังก์ชันระดับบนสุดใน VCPanels({...}) / VCCards({...}) — รูปแบบที่ทุกไฟล์ใช้: ขึ้นบรรทัดหรือหลัง { , แล้ว ชื่อ: function (
const KEY_RE = /(?:^|[{,])\s*"?([a-z0-9]{1,40})"?\s*:\s*function\s*\(/gm;

// หาไฟล์ตามนามสกุลทั้งในโฟลเดอร์หลัก (public/guide-panels ฯลฯ) และที่อื่นในโปรเจกต์ (ลึกไม่เกิน 3 ชั้น) — กันอัปโหลดผิดโฟลเดอร์แล้วภาพหาย
const SKIP = new Set(['node_modules', '.git', 'videos', 'fonts', 'img', 'images']);
let scanMemo = { at: 0, root: '', files: [] };
function scanAll(root) {
  const now = Date.now();
  if (scanMemo.root === root && now - scanMemo.at < 60000) return scanMemo.files;   // ไฟล์เปลี่ยนเฉพาะตอน deploy · เดิม 5 วินาที ทำให้ stat หลายพันไฟล์แทบทุกคำขอ
  const out = [];
  const walk = (dir, depth) => {
    let ents; try { ents = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; }
    for (const e of ents) {
      if (e.isDirectory()) { if (depth < 3 && !SKIP.has(e.name) && !e.name.startsWith('.')) walk(path.join(dir, e.name), depth + 1); }
      else if (/\.(panels\.js|card\.js|cover\.css)$/.test(e.name)) out.push(path.join(dir, e.name));
    }
  };
  walk(root, 0);
  scanMemo = { at: now, root, files: out };
  return out;
}
const listMemo = new Map();
export function listParts(publicDir, kind) {
  const all = scanAll(path.join(publicDir, '..')), mk = publicDir + '|' + kind, mm = listMemo.get(mk);
  if (mm && mm.all === all) return mm.v;
  const v = listPartsRaw(publicDir, kind); listMemo.set(mk, { all, v }); return v;
}
function listPartsRaw(publicDir, kind) {
  const ext = DIRS[kind][1], seen = new Set(), files = [];
  for (const p of scanAll(path.join(publicDir, '..'))) {
    const f = path.basename(p);
    if (!f.endsWith(ext) || seen.has(f)) continue;   // ชื่อซ้ำ ใช้ไฟล์แรกที่เจอ
    seen.add(f);
    try { const st = fs.statSync(p); files.push({ file: f, path: p, mtime: st.mtimeMs, size: st.size }); } catch {}
  }
  files.sort((a, b) => a.file.localeCompare(b.file));
  return { sig: files.map(x => x.file + ':' + x.mtime + ':' + x.size).join('|'), files };
}

// อ่านไฟล์ + จำผลรายไฟล์ (ข้อความ ชื่อ และ syntax ถูกไหม) ตาม mtime/size — เพิ่มเรื่องใหม่ อ่านเฉพาะไฟล์ใหม่
const fileMemo = new Map();   // path → { key, names, ok } (ไม่เก็บข้อความไว้ในหน่วยความจำ — ฉากการ์ตูนรวมกว่า 45MB · อ่านจากดิสก์เมื่อใช้)
const readText = p => { try { return fs.readFileSync(p, 'utf8'); } catch { return ''; } };
function fileInfo(x, checkSyntax) {
  const key = x.mtime + ':' + x.size;
  let m = fileMemo.get(x.path);
  if (!m || m.key !== key) { m = { key, names: null, ok: undefined }; fileMemo.set(x.path, m); }
  let text = null;
  const get = () => (text ??= readText(x.path));
  if (!m.names) m.names = [...new Set([...get().matchAll(KEY_RE)].map(r => r[1]))];
  if (checkSyntax && m.ok === undefined) {
    try { new vm.Script(get(), { filename: x.file }); m.ok = true; }
    catch (e) { m.ok = false; console.error('[guide-parts] ไฟล์มี syntax ผิด ข้ามไฟล์นี้', x.file, e.message); }
  }
  return { names: m.names, ok: m.ok, get text() { return get(); } };
}
const readAll = l => l.files.map(x => ({ ...x, text: fileInfo(x).text }));

// ชื่อ → ไฟล์ (ไม่ต้องรันไฟล์) · ชื่อซ้ำ ใช้ไฟล์หลังสุดตามลำดับชื่อไฟล์ (เหมือนการรวมแบบเดิม)
const idxMemo = new WeakMap();
export function partIndex(publicDir, kind) {
  const l = listParts(publicDir, kind); if (idxMemo.has(l)) return idxMemo.get(l);
  const names = new Map();
  for (const x of l.files) for (const n of fileInfo(x).names) names.set(n, x);
  const r = { sig: l.sig, names, files: l.files }; idxMemo.set(l, r); return r;
}

// รันไฟล์ภาพแบบแยกส่วน เก็บซอร์สของแต่ละฟังก์ชัน → Map(ชื่อ → ซอร์ส) · ไฟล์ไหนพังข้ามไฟล์นั้น
// ใช้ context เดียวร่วมกัน (เร็วกว่าสร้างใหม่ทุกไฟล์ราว 3 เท่า)
export function evalParts(parts, fnName) {
  const out = new Map(); globalThis.__vcPartErr = [];
  const ctx = vm.createContext({ window: {}, [fnName]: o => { for (const n of Object.keys(o || {})) if (NAME.test(n) && typeof o[n] === 'function') out.set(n, String(o[n])); } });
  for (const p of parts) {
    try { new vm.Script(p.text, { filename: p.file }).runInContext(ctx, { timeout: 15000 }); }
    catch (e) { console.error('[guide-parts] อ่านไฟล์ไม่ได้', p.file, e.message); globalThis.__vcPartErr.push(p.file + ': ' + e.message); }
  }
  return out;
}

// ซอร์สของฟังก์ชันจากไฟล์เดียว (รันเฉพาะไฟล์นั้น แล้วจำไว้) — ใช้ตอนมีคนขอภาพการ์ตูนฉากนั้น
const fnMemo = new Map();   // path → { key, src: Map }
export function partSource(x, fnName, name) {
  const key = x.mtime + ':' + x.size;
  let m = fnMemo.get(x.path);
  if (!m || m.key !== key) {
    m = { key, src: evalParts([{ file: x.file, text: fileInfo(x).text }], fnName) };
    fnMemo.set(x.path, m);
    if (fnMemo.size > 300) fnMemo.delete(fnMemo.keys().next().value);
  }
  return m.src.get(name);
}

// ของเดิม (ยังเรียกได้) — รันทุกไฟล์ภาพการ์ตูน ช้า ไม่ใช้ในเส้นทางหลักแล้ว
export function panelSources(publicDir) {
  const l = listParts(publicDir, 'panels'), parts = readAll(l);
  return { sig: l.sig, src: evalParts(parts, 'VCPanels'), text: parts.map(p => p.text).join('\n') };
}

export function partNames(publicDir) {
  const covers = [];
  for (const x of listParts(publicDir, 'covers').files) for (const m of fileInfo(x).text.matchAll(/data-layout="([a-z0-9]{1,40})"/g)) covers.push(m[1]);
  return {
    panels: [...partIndex(publicDir, 'panels').names.keys()],
    cards: [...partIndex(publicDir, 'cards').names.keys()],
    covers: [...new Set(covers)],
  };
}

// ตัดคอมเมนต์และช่องว่างเกินใน CSS ปก (ไฟล์รวม ~5MB เหลือเล็กลงมาก เบราว์เซอร์อ่านเร็วขึ้น)
const slimCss = t => t.replace(/\/\*[\s\S]*?\*\//g, '').replace(/\n\s*\n+/g, '\n').trim();

export function mountParts(app, publicDir) {
  const cache = {};
  function bodyOf(kind, l) {
    if (kind === 'cards') {
      // ต่อไฟล์ตรง ๆ ไม่ต้องรันบนเซิร์ฟเวอร์ · แต่ละไฟล์ห่อ try ไว้ ไฟล์เดียวพังตอนทำงานไม่ทำให้การ์ดอื่นหาย · ไฟล์ syntax ผิดถูกข้าม
      const head = '(function(){var S=window.VCScenes;if(!S||!S.add)return;var R=/^[a-z0-9]{1,40}$/,VCCards=function(o){var r={},n;for(n in o)if(R.test(n)&&typeof o[n]==="function")r[n]=o[n];S.add(r);};\n';
      const parts = l.files.map(x => [x, fileInfo(x, true)]).filter(([, m]) => m.ok).map(([x, m]) => 'try{\n' + m.text.trim() + '\n}catch(e){console.warn("[guide-cards]",' + JSON.stringify(x.file) + ',e);}');
      return head + parts.join('\n') + '\n})();\n';
    }
    return l.files.map(x => slimCss(fileInfo(x).text)).filter(Boolean).join('\n') + '\n';
  }
  function get(kind) {
    const l = listParts(publicDir, kind);
    if (cache[kind] && cache[kind].sig === l.sig) return cache[kind];
    const raw = Buffer.from(bodyOf(kind, l));
    // v3 (6 ธ.ค.): ไม่บีบ brotli แบบบล็อก/ระดับ 11 แล้ว (ไฟล์การ์ดรวม ~4.6MB กิน CPU+หน่วยความจำจนเครื่องรีสตาร์ต)
    // gzip ก่อน (เร็ว) แล้ว brotli ระดับ 5 เบื้องหลัง · ไม่เก็บไฟล์ดิบไว้ เมื่อบีบเสร็จ
    const c = cache[kind] = { sig: l.sig, raw, br: null, gz: zlib.gzipSync(raw, { level: 6 }), etag: '"' + crypto.createHash('sha1').update(raw).digest('hex').slice(0, 16) + '"' };
    zlib.brotliCompress(raw, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 5, [zlib.constants.BROTLI_PARAM_SIZE_HINT]: raw.length } }, (err, out) => {
      if (!err && cache[kind] === c) { c.br = out; c.raw = null; }
    });
    return c;
  }
  const route = (url, kind, type) => app.get(url, (req, res) => {
    let c; try { c = get(kind); } catch (e) { res.statusCode = 500; return res.end('/* ' + e.message + ' */'); }
    res.setHeader('Content-Type', type);
    res.setHeader('Cache-Control', 'no-cache');
    res.setHeader('ETag', c.etag);
    res.setHeader('Vary', 'Accept-Encoding');
    if (req.headers['if-none-match'] === c.etag) { res.statusCode = 304; return res.end(); }
    const ae = String(req.headers['accept-encoding'] || ''), enc = /\bbr\b/.test(ae) ? 'br' : /\bgzip\b/.test(ae) ? 'gzip' : null;
    const b = enc === 'br' && c.br ? c.br : enc && c.gz ? c.gz : c.raw || zlib.gunzipSync(c.gz);
    const used = b === c.br ? 'br' : b === c.gz ? 'gzip' : null;
    if (used) res.setHeader('Content-Encoding', used);
    res.statusCode = 200;
    res.setHeader('Content-Length', b.length);
    res.end(req.method === 'HEAD' ? undefined : b);
  });
  route('/guide-cards.js', 'cards', 'text/javascript; charset=utf-8');
  // ตรวจว่าเซิร์ฟเวอร์เห็นไฟล์แยกไฟล์ไหนบ้าง: เปิด /guide-parts-status ในเบราว์เซอร์
  app.get('/guide-parts-status', (req, res) => {
    const root = path.join(publicDir, '..'), rel = p => path.relative(root, p);
    const o = {};
    for (const k of Object.keys(DIRS)) o[k] = listParts(publicDir, k).files.map(x => rel(x.path));
    o.names = partNames(publicDir);
    o.bad = [...fileMemo.entries()].filter(([, m]) => m.ok === false).map(([p]) => rel(p));
    o.comic = globalThis.__vcComicState || 'ยังไม่ได้สร้าง (เปิดหน้าคู่มือก่อน 1 ครั้ง)';
    res.setHeader('Content-Type', 'application/json; charset=utf-8'); res.setHeader('Cache-Control', 'no-store');
    res.end(JSON.stringify(o, null, 2));
  });
  route('/guide-covers.css', 'covers', 'text/css; charset=utf-8');
  // เตรียมไฟล์รวมไว้ตั้งแต่เปิดเครื่อง — คนแรกที่เปิดหน้าคู่มือไม่ต้องรอ
  setTimeout(() => { for (const k of ['covers', 'cards']) { try { get(k); } catch (e) { console.error('[guide-parts] เตรียมไฟล์ไม่สำเร็จ', k, e.message); } } }, 200).unref?.();
}
