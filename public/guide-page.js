/* Vellum เรียนรู้ — /guide (รายการ) และ /guide/<slug> (อ่าน — ปิดฟัง/ดูคลิปไว้ก่อน)
   เนื้อหามาจาก /api/guides · ตัวบทมาตรามาจาก /api/lib/cite · ใส่ลงหน้าด้วย esc() เสมอ
   เสียงอ่านใช้ Web Speech API ของเบราว์เซอร์ (ไม่มีค่าใช้จ่าย ไม่ส่งข้อมูลออกนอกเครื่อง) */
(() => {
  'use strict';

  // iOS: หลังคีย์บอร์ดปิด หน้าจออาจเลื่อนค้างจนหัวเว็บโดนตัด → จัดหน้ากลับที่เดิมครั้งเดียว (ไม่ขยับหัวเว็บระหว่างเลื่อน)
  (() => {
    const vv = window.visualViewport; if (!vv) return;
    document.addEventListener('focusout', e => { if (!e.target?.matches?.('input,textarea')) return; setTimeout(() => { if (vv.offsetTop > 1 && vv.scale <= 1.01 && !document.activeElement?.matches?.('input,textarea')) window.scrollTo(window.scrollX, window.scrollY); }, 350); });
  })();
  const $main = document.getElementById('main');
  const LS = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch {} } };
  const TH = '๐๑๒๓๔๕๖๗๘๙';
  const toTh = s => String(s).replace(/[0-9]/g, d => TH[d]);
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const MONTHS = ['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.', 'ส.ค.', 'ก.ย.', 'ต.ค.', 'พ.ย.', 'ธ.ค.'];
  const thDate = iso => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || ''); return m ? `${Number(m[3])} ${MONTHS[Number(m[2]) - 1]} ${Number(m[1]) + 543}` : ''; };
  const keyId = k => 's-' + String(k).replace(/[^0-9a-zก-๙-]+/gi, '-');
  const lawShort = name => name === 'ประมวลกฎหมายแพ่งและพาณิชย์' ? 'ป.พ.พ.' : name === 'ประมวลกฎหมายอาญา' ? 'ป.อ.' : name === 'ประมวลกฎหมายวิธีพิจารณาความแพ่ง' ? 'ป.วิ.พ.'
    : name.startsWith('พระราชบัญญัติจัดตั้งศาลแรงงาน') ? 'พ.ร.บ.ศาลแรงงาน'
    : name.startsWith('พระราชกำหนดมาตรการป้องกันและปราบปรามอาชญากรรมทางเทคโนโลยี') ? 'พ.ร.ก.อาชญากรรมทางเทคโนโลยี'
    : name.replace(/^พระราชบัญญัติ\s*(ว่าด้วย)?/, 'พ.ร.บ.').replace(/^พระราชกำหนด\s*/, 'พ.ร.ก.').replace(/\s*(พ\.ศ\.|พุทธศักราช)\s*[0-9๐-๙]{4}.*$/, '');

  // เปิดเรื่องเร็วขึ้น: ชี้/แตะการ์ดแล้วโหลดข้อมูลเรื่องนั้นล่วงหน้า เก็บไว้ 90 วินาที
  const PF = 'gdPf:';
  function prefetchGuide(slug) {
    const k = PF + slug; try { const o = JSON.parse(sessionStorage.getItem(k) || 'null'); if (o && Date.now() - o.t < 60000) return; } catch {}
    fetch('/api/guides/' + encodeURIComponent(slug), { credentials: 'same-origin' }).then(r => r.ok ? r.text() : null).then(t => { if (t) try { sessionStorage.setItem(k, JSON.stringify({ t: Date.now(), d: t })); } catch {} }).catch(() => {});
  }
  document.addEventListener('pointerover', e => { const a = e.target.closest?.('a[href^="/guide/"]'); if (a) { const m = /^\/guide\/([a-z0-9-]+)/.exec(a.getAttribute('href')); if (m) prefetchGuide(m[1]); } }, { passive: true });
  document.addEventListener('touchstart', e => { const a = e.target.closest?.('a[href^="/guide/"]'); if (a) { const m = /^\/guide\/([a-z0-9-]+)/.exec(a.getAttribute('href')); if (m) prefetchGuide(m[1]); } }, { passive: true });
  async function get(url) {
    const pm = /^\/api\/guides\/([a-z0-9-]+)$/.exec(url);
    if (pm) { try { const k = PF + pm[1], o = JSON.parse(sessionStorage.getItem(k) || 'null'); sessionStorage.removeItem(k); if (o && Date.now() - o.t < 90000) return JSON.parse(o.d); } catch {} }
    const res = await fetch(url, { credentials: 'same-origin' });
    let d = null; try { d = await res.json(); } catch {}
    if (!res.ok) throw Object.assign(new Error(d?.error || 'โหลดข้อมูลไม่สำเร็จ'), { status: res.status });
    return d;
  }
  const errBox = e => `<div class="lb-band" role="alert"><div><b>${esc(e.message)}</b><br><a href="/guide">กลับไปหน้าเรียนรู้</a></div></div>`;

  // ---------- เสียงอ่าน ----------
  const tts = (() => {
    const ok = 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window;
    let chunks = [], idx = 0, playing = false, rate = 1, token = 0, ui = null, voice = null;
    const pickVoice = () => { if (!ok) return; const v = speechSynthesis.getVoices(); voice = v.find(x => /^th(-|_|$)/i.test(x.lang)) || null; if (ui) ui.noVoice(v.length > 0 && !voice); };
    if (ok) { pickVoice(); speechSynthesis.addEventListener?.('voiceschanged', pickVoice); }
    const split = text => {   // ตัดเป็นท่อนสั้น ๆ (iPhone ตัดเสียงถ้ายาวเกิน)
      const out = []; let cur = '';
      for (const w of String(text).split(/(\s+)/)) { if ((cur + w).length > 160 && cur.trim()) { out.push(cur.trim()); cur = ''; } cur += w; }
      if (cur.trim()) out.push(cur.trim());
      return out;
    };
    const total = () => chunks.reduce((n, c) => n + c.text.length, 0) || 1;
    const done = () => chunks.slice(0, idx).reduce((n, c) => n + c.text.length, 0);
    const secs = n => Math.round(n / (13 * rate));
    const mmss = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
    const mark = el => { document.querySelectorAll('.gd-reading').forEach(x => x.classList.remove('gd-reading')); if (el) { el.classList.add('gd-reading'); const r = el.getBoundingClientRect(); if (r.top < 60 || r.bottom > innerHeight - 20) el.scrollIntoView({ block: 'center', behavior: 'smooth' }); } };
    const paint = () => { if (!ui) return; ui.progress(done() / total(), mmss(secs(done())), mmss(secs(total())), playing); };
    function speakAt(i) {
      const my = ++token;
      if (i >= chunks.length) { playing = false; idx = 0; mark(null); paint(); return; }
      idx = i; const c = chunks[i];
      const u = new SpeechSynthesisUtterance(c.text);
      u.lang = 'th-TH'; if (voice) u.voice = voice; u.rate = rate;
      u.onend = () => { if (my === token && playing) speakAt(i + 1); };
      u.onerror = ev => { if (my !== token) return; if (ev.error === 'interrupted' || ev.error === 'canceled') return; playing = false; paint(); ui?.fail(); };
      mark(c.el); paint();
      speechSynthesis.speak(u);
    }
    return {
      ok,
      bind(newUi) { ui = newUi; pickVoice(); },
      load(list) { chunks = []; for (const { text, el } of list) for (const t of split(text)) chunks.push({ text: t, el }); idx = 0; playing = false; paint(); },
      toggle() { if (!ok) return; if (playing) { playing = false; token++; speechSynthesis.cancel(); mark(null); paint(); } else { speechSynthesis.cancel(); playing = true; speakAt(idx); } },
      stop() { if (!ok) return; playing = false; token++; speechSynthesis.cancel(); idx = 0; mark(null); paint(); },
      setRate(r) { rate = r; if (playing) { token++; speechSynthesis.cancel(); speakAt(idx); } else paint(); },
      once(text) {   // อ่านข้อความเดียว (เช่นตัวบทในแผ่นมาตรา) — หยุดเสียงหลักก่อน
        if (!ok) return; playing = false; token++; speechSynthesis.cancel(); mark(null); paint();
        const parts = split(text); let k = 0; const my = ++token;
        const next = () => { if (my !== token || k >= parts.length) return; const u = new SpeechSynthesisUtterance(parts[k++]); u.lang = 'th-TH'; if (voice) u.voice = voice; u.rate = rate; u.onend = next; speechSynthesis.speak(u); };
        next();
      },
    };
  })();
  addEventListener('pagehide', () => { try { speechSynthesis.cancel(); } catch {} });

  // ---------- รายการ "เรียนรู้" ----------
  // **คำ** ในข้อความการ์ด = ไฮไลต์ (escape ก่อนเสมอ แล้วค่อยแปลงเป็น <mark>)
  const hl = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<mark>$1</mark>');
  // ข้อความในวงเล็บแบบ "(ข้อสังเกตของผม)" "(คำแนะนำเป็นของผม)" = คำอธิบายของ Vellum ไม่ใช่ถ้อยคำตามตัวบท → ป้ายแยกให้เห็นชัด
  const OWN_RE = /\s*\(([^()]*?(?:ของผม|คำแนะนำของ|ข้อสังเกตของ)[^()]*?)\)/g;
  // คำอธิบายของเรา: ระบายพื้นฟ้าเฉพาะช่วงที่เป็นของ Vellum + ป้ายบอกชนิด (คนอ่านจะได้ไม่งงว่าทั้งประโยคหรือแค่บางส่วน)
  const OWN_KIND = t => /ตัวอย่าง|ร่าง/.test(t) ? 'ตัวอย่าง' : /คำนวณ/.test(t) ? 'การคำนวณ' : /ตีความ|การอ่าน|ปรับใช้|เข้าใจ/.test(t) ? 'การตีความ' : /สังเกต/.test(t) ? 'ข้อสังเกต' : /สรุป/.test(t) ? 'สรุป' : 'คำแนะนำ';
  const OWN_START = {
    'คำแนะนำ': '(?<!สม|ตาม|อัน)ควร|แนะนำ|ให้ถาม|ปรึกษา|ติดต่อ|ทางที่ดี|ทางที่ปลอดภัย|ทางปฏิบัติ|ถ้าจะ|ระหว่างนี้|อย่า|ลอง|เตรียม|เก็บหลักฐาน|☐|☑',
    'การตีความ': 'จึง|น่าจะ|อาจ|ต้องดู|ดังนั้น|เท่ากับ|แปลว่า|หมายความว่า|ผมเข้าใจ',
    'ข้อสังเกต': 'แต่|ทั้งนี้|อย่างไรก็ตาม|(?<!สม|ตาม)ควร|น่าจะ|อาจ',
    'ตัวอย่าง': 'ตัวอย่าง|เช่น|สมมุติ|สมมติ|"|“',
    'การคำนวณ': 'ตัวอย่าง|เช่น|คือ|คิดเป็น|=|ถ้า',
    'สรุป': ''
  };
  const ownTag = h => {
    let out = '', last = 0, m;
    OWN_RE.lastIndex = 0;
    while ((m = OWN_RE.exec(h))) {
      const inner = m[1], kind = OWN_KIND(inner), pre = h.slice(last, m.index);
      // หมายเหตุที่มีเนื้อหาในตัวเอง เช่น "(สิทธิไม่ตอบคำถาม… — ข้อสังเกตของผม)" → ระบายเฉพาะในวงเล็บ ไม่ลามไปประโยคหน้า
      const selfTxt = inner.replace(/\s*[—–-]?\s*(?:ส่วนหลัง|ส่วนนี้|ข้อนี้)?\s*(?:เป็น)?\s*(?:การ)?(?:คำแนะนำ|ตีความ|ข้อสังเกต|ตัวอย่าง|สรุป|คำนวณ|การอ่าน)[^—–]*ของผม.*$/, '').trim();
      if (selfTxt.length > 24 && /[—–]/.test(inner)) { out += pre + ` <span class="gd-ownx"><span class="gd-own" title="ส่วนนี้เป็น${kind}ของ Vellum ไม่ใช่ถ้อยคำตัวบท">💬 ${kind}</span>${selfTxt}</span>`; last = m.index + m[0].length; continue; }
      // ช่วงประโยคเดียวกัน: ย้อนไปถึงตัวคั่น · → ☐ ☑ หรือ ) ก่อนหน้า
      let seg = Math.max(...['·', '→', '☐', '☑'].map(x => pre.lastIndexOf(x) + (pre.lastIndexOf(x) >= 0 ? x.length : 0)), 0);
      const whole = /^(ข้อนี้|ทั้งข้อ|สรุป|เช็กลิสต์|ขั้นตอน)/.test(inner);
      let st = seg;
      if (!whole) {
        const back = /^ส่วนหลัง|^ส่วนท้าย/.test(inner), body = pre.slice(seg);
        const inTag = i => { const L = body.slice(0, i); return (L.match(/<(mark|b)[ >]/g) || []).length > (L.match(/<\/(mark|b)>/g) || []).length || L.lastIndexOf('<') > L.lastIndexOf('>'); };
        const find = (words, last) => { if (!words) return -1; const re = new RegExp('(?:' + words + ')', 'g'); let k, at = -1; while ((k = re.exec(body))) { if (inTag(k.index) && !/^<(mark|b)/.test(body.slice(k.index))) continue; at = k.index; if (!last) break; } return at; };
        let at = find(OWN_START[kind], back);
        if (at < 0) at = find('ตัวอย่าง|เช่น|ถ้า|(?<!สม|ตาม)ควร|จึง|ให้ถาม|ปรึกษา', back);
        if (at > 0) { const sp = body.slice(0, at).search(/\s\S*$/); at = sp >= 0 ? sp : 0; }   // ถอยไปต้นคำ/วลี (เช่น "ร้านจึงควร")
        if (at >= 0) st = seg + at;
      }
      { const L0 = pre.slice(0, st); if (L0.lastIndexOf('<') > L0.lastIndexOf('>')) st = L0.lastIndexOf('<'); }   // ห้ามเริ่มกลางแท็ก HTML
      { const L = pre.slice(0, st); for (const tg of ['mark', 'b']) if ((L.match(new RegExp('<' + tg + '[ >]', 'g')) || []).length > (L.match(new RegExp('</' + tg + '>', 'g')) || []).length) st = L.lastIndexOf('<' + tg); }
      const lead = pre.slice(0, st), own = pre.slice(st).replace(/^\s+/, ' ');
      const extra = inner.replace(/^(ส่วนหลัง|ส่วนแรก|ส่วนท้าย|ข้อนี้|ส่วนนี้)?\s*(เป็น)?/, '').replace(/ของผม/g, 'ของ Vellum').replace(/<[^>]+>/g, '').replace(/"/g, '&quot;');
      out += lead + ` <span class="gd-ownx"><span class="gd-own" title="ส่วนนี้เป็น${kind}ของ Vellum ไม่ใช่ถ้อยคำตัวบท${extra ? ' — ' + extra : ''}">💬 ${kind}</span>${own.trim()}</span>`;
      last = m.index + m[0].length;
    }
    return out + h.slice(last);
  };
  const hlA = s => ownTag(esc(s).replace(/\*\*(.+?)\*\*/g, '<mark class="gd-hl">$1</mark>'));   // คำสำคัญในคำตอบ/สรุป
  // ป้ายคำตอบ: คำถามแบบ "…ไหม?" ที่คำตอบขึ้นต้นด้วย ได้/ไม่ได้/ต้อง/ไม่ต้อง ตามด้วยเว้นวรรค → ป้ายสีนำหน้า แล้วตัดคำซ้ำออก
  const VD = { 'ได้': ['ok', '✅ ได้'], 'ไม่ได้': ['no', '❌ ไม่ได้'], 'ต้อง': ['must', '⚠️ ต้อง'], 'ไม่ต้อง': ['free', '🆗 ไม่ต้อง'] };
  const ansHtml = (q, a) => {
    const m = /(ไหม|หรือไม่|หรือเปล่า)\s*[?？]?\s*$/.test(String(q || '')) && /^(\*\*)?(ไม่ได้|ได้|ไม่ต้อง|ต้อง)(\*\*)?(\s+|$)/.exec(String(a || ''));
    if (!m) return hlA(a);
    const rest = (m[1] && !m[3] ? '**' : '') + String(a).slice(m[0].length);
    return `<span class="gd-vd ${VD[m[2]][0]}">${VD[m[2]][1]}</span>${hlA(rest)}`;
  };
  // สรุป: ไอคอนตามชนิดข้อ (เวลา/เงิน/ข้อควรระวัง) ไม่งั้นเป็นเลขข้อ — ไม่ตัดสินว่า "ทำได้/ไม่ได้" แทนผู้อ่าน
  const SUM_T = /(ภายใน|ไม่เกิน|อย่างน้อย|ล่วงหน้า|นับแต่|ภายหลัง)\s*\**\s*[0-9๐-๙]+\s*(วัน|เดือน|ปี|ชั่วโมง)/, SUM_M = /[0-9๐-๙][0-9๐-๙,]*\s*(บาท|เท่า)/, SUM_W = /(เว้นแต่|ระวัง|ห้าม|จำคุก|ระวางโทษ|โทษปรับ|ทั้งจำทั้งปรับ)/;
  const sumType = t => SUM_T.test(t) ? 't' : SUM_M.test(t) ? 'm' : SUM_W.test(t) ? 'w' : '';
  const sumKind = t => { const k = sumType(t); return k ? ` class="k-${k}"` : ''; };
  const SI = { t: '<svg viewBox="0 0 24 24"><circle cx="12" cy="13" r="7.5"/><path d="M12 9.5V13l2.4 1.6M9.5 3.5h5"/></svg>',
    m: '<svg viewBox="0 0 24 24"><rect x="3.5" y="6.5" width="17" height="11" rx="2.5"/><circle cx="12" cy="12" r="2.6"/><path d="M7 9.5v.01M17 14.5v.01"/></svg>',
    w: '<svg viewBox="0 0 24 24"><path d="M12 4.5 21 19.5H3z"/><path d="M12 10v4.2M12 17v.01"/></svg>' };
  const sumIcon = (t, i) => SI[sumType(t)] || `<b>${i + 1}</b>`;
  const hlB = s => esc(s || '').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');   // กรอบคำพูดการ์ตูน
  // เลือกท่าผสมของน้องม้วนให้ไม่ซ้ำ (ชื่อท่าเดิม → ท่าผสมในตระกูลเดียวกัน แบบคงที่ตาม slug)
  const pickMood = (mood, seed, prev) => (window.VCMascot && VCMascot.pick) ? VCMascot.pick(mood || 'curious', seed, prev) : mood;
  const mascot = (mood, size) => (window.VCMascot && typeof VCMascot.svg === 'function') ? VCMascot.svg(mood || 'curious', size) : '';
  const MOB = () => matchMedia('(max-width: 1023.98px)').matches;
  const scene = (name, key) => (window.VCScenes ? VCScenes.svg(name, key) : '');
  // ภาพช่องการ์ตูนโหลดเฉพาะฉากที่คู่มือเรื่องนี้ใช้ (server/library/comic-split.js) · โหลดไม่ได้ใน 8 วิ ก็แสดงหน้าต่อโดยไม่มีภาพ
  const comicReady = names => new Promise(ok => {
    const C = window.VCComic;
    if (!C || !C.add || !C.ver) return ok();   // ใช้ไฟล์เต็ม หรือไม่มีระบบภาพ
    const need = [...new Set(names.filter(Boolean))].filter(n => !C.has(n)).sort();
    if (!need.length) return ok();
    const el = document.createElement('script');
    el.src = '/guide-comic-scenes.js?s=' + encodeURIComponent(need.join(',')) + '&v=' + encodeURIComponent(C.ver);
    const t = setTimeout(ok, 8000);
    el.onload = el.onerror = () => { clearTimeout(t); ok(); };
    document.head.appendChild(el);
  });

  // หน้ารวม: วาดรูปการ์ดเมื่อเลื่อนมาใกล้ (เผื่อ 400px) และหยุดอนิเมชันของการ์ดที่อยู่นอกจอ → การ์ดเป็นร้อยใบก็ไม่หนักเครื่อง
  let cardIO = null;
  function lazyCards() {
    const imgs = [...$main.querySelectorAll('.gd-lc-img[data-sc]')];
    const draw = el => {
      if (el.dataset.done) return;
      el.dataset.done = '1';
      const k = el.dataset.k, sc = el.dataset.sc;
      // มือถือ: ไม่วาดภาพเบลอซ้อนหลัง (หนัก → iPhone เลื่อนเร็วแล้วจอว่าง) ใช้พื้นสีพาสเทลแทน
      el.innerHTML = (MOB() ? '' : `<div class="gd-lc-amb">${scene(sc, 'a' + k)}</div>`) + `<div class="gd-lc-frame">${scene(sc, 'c' + k)}<span class="gd-lc-mz">${mascot(el.dataset.mz, 74)}</span></div>`;
      const vis = el.getBoundingClientRect(); if (vis.top < innerHeight && vis.bottom > 0) { el.classList.add('gd-pop'); setTimeout(() => el.classList.remove('gd-pop'), 600); }
    };
    if (!('IntersectionObserver' in window)) { imgs.forEach(draw); return; }
    cardIO?.disconnect();
    cardIO = new IntersectionObserver(es => es.forEach(e => {
      const card = e.target.closest('.gd-lc');
      if (e.isIntersecting) { draw(e.target); card?.classList.remove('is-off'); } else card?.classList.add('is-off');
    }), { rootMargin: '1200px 0px' });
    imgs.forEach(el => cardIO.observe(el));
    // วาดล่วงหน้าตอนเครื่องว่าง ทีละ 4 ใบ → เลื่อนเร็วแค่ไหนรูปก็พร้อมแล้ว
    const idle = window.requestIdleCallback || (f => setTimeout(() => f({ timeRemaining: () => 8 }), 60));
    const rest = imgs.slice(); const pump = d => { let n = 0; while (rest.length && n < 4 && d.timeRemaining() > 3) { draw(rest.shift()); n++; } if (rest.length) idle(pump); };
    if (!MOB()) idle(pump);   // มือถือ: ไม่วาดล่วงหน้าทั้งหมด (DOM/หน่วยความจำหนัก → iPhone เลื่อนแล้วจอดำ) วาดเมื่อใกล้จอพอ
  }

  // หน้ารวม: ขอการ์ดจากเซิร์ฟเวอร์ทีละ 24 ใบต่อหมวด (ปุ่ม "ดูเพิ่ม") และค้นหาที่เซิร์ฟเวอร์ → คู่มือหลักหมื่นเรื่องก็ไม่หนักเครื่อง
  const PAGE = 24;
  let cardK = 0;
  const listUrl = (o) => '/api/guides?' + new URLSearchParams(Object.entries({ limit: PAGE, ...o }).filter(([, v]) => v !== '' && v != null)).toString();
  // แถบอ่านแล้ว/อ่านจบ + ป้ายมีอัปเดต (เฉพาะเรื่องที่กดดาวไว้ แล้วคู่มือถูกแก้หลังจากเปิดอ่าน/กดดาวครั้งล่าสุด)
  const cardExtra = g => {
    const pc = progOf(g.slug), sv = savedList().find(x => x.slug === g.slug);
    if (sv && g.updated && sv.updated !== g.updated && !g._snap) syncSaved(g);
    const upd = sv && g.updated && sv.seenUpd && g.updated > sv.seenUpd;
    return (upd ? '<span class="gd-lcnew">🆕 มีอัปเดต</span>' : '');
  };
  // ป้ายสถานะบนการ์ด: ✓ อ่านแล้ว / อ่านแล้ว x% / ยังไม่อ่าน (อัปเดตในที่ได้ด้วย paintReads)
  function readBadge(pc) {
    return pc >= 100 ? '<span class="gd-lcread done" aria-label="อ่านเรื่องนี้จบแล้ว"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="9"/><path d="M5.8 10.4l2.8 2.7 5.6-6"/></svg><b>อ่านแล้ว</b></span>'
      : pc >= 3 ? `<span class="gd-lcread part" style="--p:${Math.min(100, pc)}%" aria-label="อ่านแล้ว ${pc}%"><i aria-hidden="true"></i><b>อ่านแล้ว ${toTh(pc)}%</b></span>`
      : '<span class="gd-lcread un" aria-label="ยังไม่ได้อ่านเรื่องนี้"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="6.5"/></svg><b>ยังไม่อ่าน</b></span>';
  }
  function paintReads() {
    document.querySelectorAll('a.gd-lc[href^="/guide/"]').forEach(a => {
      const slug = decodeURIComponent(a.getAttribute('href').slice(7)), pc = progOf(slug);
      a.classList.toggle('is-done', pc >= 100);
      const old = a.querySelector('.gd-lcread'), t = document.createElement('i'); t.innerHTML = readBadge(pc);
      if (old) old.replaceWith(t.firstChild); else (a.querySelector('.gd-lc-foot') || a).appendChild(t.firstChild);
      const go = a.querySelector('.gd-lc-go'); if (go) go.textContent = pc >= 100 ? 'อ่านอีกครั้ง →' : pc >= 3 ? 'อ่านต่อ →' : 'อ่านคู่มือ →';
    });
    const st = document.querySelector('[data-rstat]'); if (st) { st.innerHTML = rstatHtml(+st.dataset.rstat || 0); st.querySelector('.gd-rs-bar i')?.classList.add('on'); st.classList.remove('is-open'); }
  }
  // 📊 ภาพรวมการเรียนรู้ (หน้ารวม): อ่านจบ · ยังไม่ได้อ่าน · ความสำเร็จ — ตัวเลขจริงจากความคืบหน้าในเครื่อง/บัญชี
  //   ตัวเลขนับขึ้นตอนเปิด · แถบความคืบหน้าเลื่อนนุ่ม · แตะแต่ละช่องดูรายละเอียด
  function rstatData(total) {
    const e = Object.entries(progAll()), doneL = e.filter(([, x]) => x.p >= 100).sort((a, b) => b[1].t - a[1].t), partL = e.filter(([, x]) => x.p >= 3 && x.p < 100).sort((a, b) => b[1].t - a[1].t);
    const done = Math.min(total || 1e9, doneL.length), left = Math.max(0, total - done), pct = total ? Math.round(done * 1000 / total) / 10 : 0;
    return { total, done, left, pct, doneL, partL };
  }
  const RS_IC = {
    done: '<svg viewBox="0 0 24 24"><path d="M4 5.5c2.7-1 5.4-1 8 .8 2.6-1.8 5.3-1.8 8-.8V19c-2.7-1-5.4-1-8 .8-2.6-1.8-5.3-1.8-8-.8z"/><path d="m8.6 12.2 2.2 2.2 4.6-4.8"/></svg>',
    left: '<svg viewBox="0 0 24 24"><path d="M4 5.5c2.7-1 5.4-1 8 .8 2.6-1.8 5.3-1.8 8-.8V19c-2.7-1-5.4-1-8 .8-2.6-1.8-5.3-1.8-8-.8zM12 6.3v13.5"/></svg>',
    pct: '<svg viewBox="0 0 24 24"><path d="M4 19.5h16M7 16v-4M11.5 16V8.5M16 16V5.5"/></svg>' };
  function rstatHtml(total) {
    const d = rstatData(total), fmt = n => n.toLocaleString('en-US');
    const tile = (k, n, shown, l) => `<button type="button" class="gd-rs-i is-${k}" data-rs="${k}" aria-expanded="false" aria-controls="gd-rs-more"><span class="gd-rs-ic" aria-hidden="true">${RS_IC[k]}</span><b data-to="${n}" data-dec="${k === 'pct' ? 1 : 0}">${shown}</b><small>${l}</small></button>`;
    return `<div class="gd-rs-h"><span class="gd-rs-t">ภาพรวมการเรียนรู้ของคุณ</span><span class="gd-rs-live"><i aria-hidden="true"></i>${acct ? 'ซิงก์ทุกเครื่อง' : 'อัปเดตอัตโนมัติ'}</span></div>
      <div class="gd-rs-row">${tile('done', d.done, fmt(d.done), 'อ่านจบแล้ว')}${tile('left', d.left, fmt(d.left), 'ยังไม่ได้อ่าน')}${tile('pct', d.pct, d.pct + '%', 'ความสำเร็จ')}</div>
      <div class="gd-rs-p"><span>ความคืบหน้าโดยรวม</span><em>${d.done ? `${fmt(d.done)} / ${fmt(d.total)}` : 'เริ่มอ่านเรื่องแรกได้เลย'}</em></div>
      <span class="gd-rs-bar" aria-hidden="true"><i style="--w:${Math.min(100, Math.max(d.done ? 1.2 : 0, d.pct))}%"></i></span>
      <div class="gd-rs-more" id="gd-rs-more" hidden></div>`;
  }
  function rstatAnim(el) {
    if (!el) return;
    const bar = el.querySelector('.gd-rs-bar i');
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) { bar?.classList.add('on'); return; }
    el.querySelectorAll('b[data-to]').forEach(b => {
      const to = +b.dataset.to, dec = +b.dataset.dec, t0 = performance.now(), dur = 900, suf = dec ? '%' : '';
      if (!to) return;
      const step = t => { const k = Math.min(1, (t - t0) / dur), v = to * (1 - Math.pow(1 - k, 3)); b.textContent = (dec ? v.toFixed(1) : Math.round(v).toLocaleString('en-US')) + suf; if (k < 1) requestAnimationFrame(step); else b.textContent = (dec ? String(to) : to.toLocaleString('en-US')) + suf; };
      b.textContent = '0' + suf; requestAnimationFrame(step);
    });
    requestAnimationFrame(() => requestAnimationFrame(() => bar?.classList.add('on')));
  }
  document.addEventListener('click', e => {
    const t = e.target.closest?.('[data-rs]'); if (!t) return;
    const box = t.closest('.gd-rstat'), more = box?.querySelector('.gd-rs-more'); if (!more) return;
    const k = t.dataset.rs, open = t.getAttribute('aria-expanded') === 'true';
    box.querySelectorAll('[data-rs]').forEach(x => x.setAttribute('aria-expanded', 'false'));
    if (open) { more.hidden = true; box.classList.remove('is-open'); return; }
    const d = rstatData(+box.dataset.rstat || 0), fmt = n => n.toLocaleString('en-US');
    const li = ([slug, x]) => `<a href="/guide/${esc(slug)}">${esc(x.c?.title || slug)}</a>`;
    more.innerHTML = k === 'done'
      ? (d.doneL.length ? `<p>อ่านจบแล้ว <b>${fmt(d.done)}</b> เรื่อง · ล่าสุด</p><div class="gd-rs-l">${d.doneL.slice(0, 3).map(li).join('')}</div>` : '<p>ยังไม่มีเรื่องที่อ่านจบ — อ่านจนถึงท้ายเรื่องแล้วจะขึ้นที่นี่</p>') + '<a class="gd-rs-go" href="/guide?mine=history">ดูประวัติการอ่านทั้งหมด →</a>'
      : k === 'left'
      ? (d.partL.length ? `<p>อ่านค้างไว้ <b>${d.partL.length}</b> เรื่อง · อ่านต่อได้เลย</p><div class="gd-rs-l">${d.partL.slice(0, 3).map(li).join('')}</div>` : `<p>เหลืออีก <b>${fmt(d.left)}</b> เรื่องให้สำรวจ</p>`) + '<button type="button" class="gd-rs-go" data-rs-list>เลือกเรื่องจากรายการ →</button>'
      : `<p>อ่านจบ <b>${fmt(d.done)}</b> จาก ${fmt(d.total)} เรื่อง${d.total ? ` · อีก <b>${fmt(Math.max(1, Math.ceil((Math.floor(d.pct) + 1) * d.total / 100) - d.done))}</b> เรื่องจะถึง ${Math.floor(d.pct) + 1}%` : ''}</p><a class="gd-rs-go" href="/guide?mine=history">ดูระดับและความสำเร็จของฉัน →</a>`;
    t.setAttribute('aria-expanded', 'true'); more.hidden = false; more.dataset.k = k; box.classList.add('is-open');
    more.querySelector('[data-rs-list]')?.addEventListener('click', () => document.querySelector('.gd-res')?.scrollIntoView({ behavior: 'smooth', block: 'start' }));
  });
  function syncSaved(g) { const a = savedList(); const x = a.find(y => y.slug === g.slug); if (!x) return; x.updated = g.updated; x.title = g.title; x.cardText = g.cardText; LS.set('gdSaved', JSON.stringify(a)); synced = true; }
  let synced = false;
  function markSeen(g) { const a = savedList(); const x = a.find(y => y.slug === g.slug); if (!x) return; x.seenUpd = g.updated || ''; x.updated = g.updated || x.updated; LS.set('gdSaved', JSON.stringify(a)); }
  const pubTotal = n => { const el = document.querySelector('[data-pubtotal]'); if (el && n != null) el.textContent = toTh(Number(n).toLocaleString('en-US')); };
  const LVI = { red: '🔴', yellow: '🟡', green: '🟢' }, LVT = { red: 'ผลตรวจอัตโนมัติ: ต้องแก้ก่อนเผยแพร่', yellow: 'ผลตรวจอัตโนมัติ: ควรดู', green: 'ผลตรวจอัตโนมัติ: ไม่พบปัญหา' };
  const pubPill = g => `<button type="button" class="gd-pub${g.published ? ' on' : ''}" data-pub="${esc(g.slug)}" data-lv="${esc(g.lv || '')}" aria-pressed="${g.published}" title="${esc(LVT[g.lv] || '')}">${g.lv ? LVI[g.lv] + ' ' : ''}<span class="gd-pub-l">${g.published ? '👁 เผยแพร่แล้ว' : '🔒 ร่าง · กดเพื่อเผยแพร่'}</span><span class="gd-pub-s" aria-hidden="true">${g.published ? '👁 เผยแพร่' : '🔒 ร่าง'}</span></button>`;
  async function setPublish(body) {
    const res = await fetch('/api/guides/admin/publish', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    let d = null; try { d = await res.json(); } catch {}
    if (!res.ok) throw new Error(d?.error || 'บันทึกไม่สำเร็จ');
    return d;
  }
  const cardData = new Map();   // slug → ข้อมูลการ์ด (ใช้ตอนกดดาวบนการ์ด)
  const isSaved = slug => savedList().some(x => x.slug === slug);
  const lcard = g => (cardData.set(g.slug, g), `<a class="gd-lc${progOf(g.slug) >= 100 ? ' is-done' : ''}" href="/guide/${esc(g.slug)}">
          <button type="button" class="gd-lcstar${isSaved(g.slug) ? ' on' : ''}" data-star="${esc(g.slug)}" aria-pressed="${isSaved(g.slug)}" aria-label="${isSaved(g.slug) ? 'เอาออกจากที่บันทึกไว้' : 'เก็บไว้อ่านทีหลัง'}" title="เก็บไว้อ่านทีหลัง">${isSaved(g.slug) ? '★' : '☆'}</button>
          <div class="gd-lc-img" aria-hidden="true" data-sc="${esc(g.scene)}" data-mz="${esc(pickMood(g.mood, g.slug + '#c'))}" data-k="${++cardK}"></div>
          <div class="gd-lc-body">
            <span class="gd-lc-tag"><span class="gd-lc-cat">${g.categoryIcon ? esc(g.categoryIcon) + ' ' : ''}${esc(g.category)}</span>คู่มือ${g.minutes ? ` · ${toTh(g.minutes)} นาที` : ''}${g.reviewed || g.published !== false ? '' : '<span class="gd-lc-draft">ฉบับร่าง</span>'}</span>
            <h3>${esc(g.title)}</h3>
            <p>${hl(g.cardText || g.intro)}</p>
            <span class="gd-lc-foot"><span class="gd-lc-go">${progOf(g.slug) >= 100 ? 'อ่านอีกครั้ง →' : progOf(g.slug) >= 3 ? 'อ่านต่อ →' : 'อ่านคู่มือ →'}</span>${readBadge(progOf(g.slug))}${g.updated ? `<span class="gd-lc-upd">อัปเดต ${esc(thDate(g.updated))}</span>` : ''}</span>
          </div>${typeof g.published === 'boolean' ? pubPill(g) : ''}${cardExtra(g)}</a>`);
  const moreBtn = G => {
    const left = G.count - G.offset - G.items.length;
    return left > 0 ? `<button type="button" class="gd-more" data-more="${esc(G.name)}" data-next="${G.offset + G.items.length}"><span>ดูเพิ่มอีก ${toTh(Math.min(PAGE, left).toLocaleString('en-US'))} เรื่อง <span aria-hidden="true">↓</span></span>${left > PAGE ? `<small>เหลืออีก ${toTh(left.toLocaleString('en-US'))} เรื่อง</small>` : ''}</button>` : '';
  };
  let pubInfo = null;   // แอดมิน: จำนวนที่เผยแพร่แล้ว
  const secHtml = G => `<section class="gd-sec" data-sec="${esc(G.name)}">
            <h2>${G.icon ? `<span class="gd-ic" aria-hidden="true">${esc(G.icon)}</span>` : ''}${esc(G.name)}<span class="gd-sec-n">${toTh(G.count.toLocaleString('en-US'))} เรื่อง</span>${pubInfo ? `<span class="gd-pubcat">👁 ${toTh(pubInfo.byCat[G.name] || 0)}/${toTh(G.count)} <button type="button" data-pubcat="${esc(G.name)}" data-on="1" data-green="1">เผยแพร่เฉพาะ 🟢</button><button type="button" data-pubcat="${esc(G.name)}" data-on="1">เผยแพร่ทั้งหมวด</button><button type="button" data-pubcat="${esc(G.name)}" data-on="0">ซ่อนทั้งหมวด</button></span>` : ''}</h2>
            ${G.note ? `<p class="gd-sec-d">${esc(G.note)}</p>` : ''}
            <div class="gd-grid${LS.get('gdLayout') === 'ed' ? ' gd-ed' : ''}" data-ed style="--lead:'${G.name === 'ที่ตรงกับปัญหาของคุณ' ? 'ตรงกับปัญหาที่สุด' : 'เรื่องใหม่ล่าสุดในหมวด'}'">${G.items.map(lcard).join('')}</div>${moreBtn(G)}</section>`;

  if (!window.__vxSlash) { window.__vxSlash = 1; document.addEventListener('keydown', e => { if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName || '') || document.activeElement?.isContentEditable) return;
    const i = document.querySelector('.gd-side.vx .gd-search input'); if (!i || !i.offsetParent) return; e.preventDefault(); i.focus(); }); }
  // ผลค้นหา (คอม): แถบหมวดติดบน + ปุ่มกลับขึ้นบน
  if (!window.__srStick) { window.__srStick = 1; let tb = null, raf = 0;
    addEventListener('scroll', () => { if (raf) return; raf = requestAnimationFrame(() => { raf = 0; const bar = document.querySelector('.gd-res .sr-bar'), res = document.querySelector('.gd-res');
      if (bar) bar.classList.toggle('stuck', bar.getBoundingClientRect().top <= 65 && scrollY > 200);
      if (!tb) { tb = document.createElement('button'); tb.type = 'button'; tb.className = 'sr-top-btn'; tb.setAttribute('aria-label', 'กลับขึ้นด้านบนผลค้นหา'); tb.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
        tb.addEventListener('click', () => { const r = document.querySelector('.gd-res'); scrollTo({ top: r ? r.getBoundingClientRect().top + scrollY - 80 : 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }); document.body.appendChild(tb); }
      tb.classList.toggle('on', !!res && res.isConnected && res.getBoundingClientRect().top < -600); }); }, { passive: true }); }
  async function viewList() {
    document.querySelector('.gd-toc')?.remove(); document.querySelector('.gd-rail')?.remove(); document.body.classList.remove('gd-has-toc', 'gd-has-rail'); progOff?.(); spotOff?.(); dockOff?.();
    document.title = 'เรียนรู้กฎหมายแบบภาษาง่าย · Vellum';
    try {
      const d = await get(listUrl({}));
      pubInfo = d.isAdmin ? (d.pub || { total: 0, all: 0, byCat: {} }) : null;
      const all = d.all || [];
      const sum = all.reduce((n, c) => n + c.count, 0);
      $main.classList.add('is-list');
      const doneBy = {}; Object.values(progAll()).forEach(v => { if (v.p >= 100 && v.c?.category) doneBy[v.c.category] = (doneBy[v.c.category] || 0) + 1; });
      const nSaved = savedList().length, nQs = qsList().length;
      const catBtn = (name, icon, count, on) => { const dn = name ? doneBy[name] || 0 : Object.values(doneBy).reduce((x, y) => x + y, 0); const pc = count ? Math.min(100, dn / count * 100) : 0;
        return `<button type="button" class="gd-side-c${on ? ' on' : ''}" aria-pressed="${on}" data-cat="${esc(name)}"><span class="ic" aria-hidden="true">${icon ? esc(icon) : '📚'}</span><span class="nm">${name ? esc(name) : 'ทั้งหมด'}${dn ? `<small>อ่านจบ ${toTh(dn)}</small>` : ''}</span><b>${toTh(count.toLocaleString('en-US'))}</b>${dn ? `<i class="pg" style="width:${pc.toFixed(1)}%"></i>` : ''}</button>`; };
      const side = all.length ? `<aside class="gd-side vx" aria-label="ค้นหาและเลือกหมวด">
          <div class="gd-side-hero"><span class="vx-mark" aria-hidden="true">V</span><p><em>Vellum · คลังคู่มือ</em><b>อยากรู้เรื่องอะไร?</b><small>พิมพ์ด้วยคำของคุณเองได้เลย</small></p></div>
          <label class="gd-search"><span class="gd-sr">ค้นหาคู่มือ</span><input type="search" placeholder="เช่น ไล่ออก เงินประกัน" autocomplete="off" maxlength="80"><kbd class="vx-kbd" aria-hidden="true" title="กด / เพื่อค้นหา">/</kbd></label>
          <p class="vx-lb">ค้นบ่อย</p><div class="gd-side-hot">${HOT.slice(0, 6).map(t => `<button type="button" data-hot="${esc(t)}">${esc(t)}</button>`).join('')}</div>
          <p class="gd-side-h"><span>หมวดหมู่</span><i>${toTh(all.length + 1)}</i></p>
          ${catBtn('', '', sum, true)}
          ${all.map(c => catBtn(c.name, c.icon, c.count, false)).join('')}
          <p class="vx-lb vx-lb2">ส่วนตัว</p><a class="gd-side-mine" href="/guide?mine=saved"><span aria-hidden="true">🗂️</span><span>ของฉัน<small>${nSaved || nQs ? `⭐ ${toTh(nSaved)} เรื่อง · 📌 ${toTh(nQs)} ข้อ` : 'ยังไม่ได้บันทึกอะไร'}</small></span><em aria-hidden="true">›</em></a>
        </aside>` : '';
      $main.innerHTML = `<h1 class="gd-lh">รู้ก่อนเซ็น<em>เรื่องที่คุณเจอ</em></h1>
        <p class="gd-lsub">อ่านง่าย ภาษาง่าย พร้อมตัวบทจริงทุกข้อ</p>
        <section class="gd-rstat" data-rstat="${sum}" aria-label="ภาพรวมการเรียนรู้ของคุณ">${rstatHtml(sum)}</section>
        ${LS.get('gdIntroHide') ? '' : `<div class="gd-intro"><button type="button" class="gd-intro-go" aria-label="ดูคลิปวิธีใช้ Vellum เรียนรู้ 28 วินาที"><span class="gd-intro-th" aria-hidden="true"><img src="/guide-media/intro-howto2.jpg" alt="" width="54" height="96" loading="lazy"><i>▶</i></span><span class="gd-intro-t"><b>ใช้ Vellum เรียนรู้ยังไง?</b><small>ดูคลิป 28 วินาที · พิมพ์ปัญหา → เจอคู่มือ → เห็นมาตราที่อ้างอิง</small></span></button><button type="button" class="gd-intro-x" aria-label="ซ่อนคลิปแนะนำ">✕</button></div>`}
        ${d.isAdmin ? `<div class="gd-draft gd-adminbar">🛠️ แอดมิน · คนทั่วไปเห็น <b data-pubtotal>${toTh((d.pub?.total || 0).toLocaleString('en-US'))}</b> จาก ${toTh((d.pub?.all || 0).toLocaleString('en-US'))} เรื่อง · กด 🔒/👁 บนการ์ด หรือปุ่มข้างชื่อหมวด เพื่อเปิด/ปิดให้คนทั่วไปอ่าน${d.pub && !d.pub.ready ? ' · ⚠️ ฐานข้อมูลยังไม่พร้อม' : ''}${d.audit ? `<div class="gd-auditbar">ผลตรวจอัตโนมัติ (${esc(thDate(d.audit.at))}):${['red', 'yellow', 'green'].map(k => `<button type="button" data-lvf="${k}">${LVI[k]} ${toTh((d.audit.levels[k] || 0).toLocaleString('en-US'))} ${{ red: 'ต้องแก้', yellow: 'ควรดู', green: 'ผ่าน' }[k]}</button>`).join('')}</div>` : ''}<br><small>เปิดให้อ่านได้ ≠ ตรวจโดยนักกฎหมาย — เรื่องที่ยังไม่ตรวจจะขึ้นป้าย "รอนักกฎหมายตรวจ" ให้ผู้อ่านเห็นเสมอ</small></div>` : ''}
        <div class="gd-msearch"><label class="gd-search"><span class="gd-sr">ค้นหาคู่มือ</span><input type="search" placeholder="ค้นหา เช่น ไล่ออก เงินประกัน" autocomplete="off" maxlength="80"></label></div>
        <div class="gd-hot" aria-label="คำค้นยอดนิยม"><span class="gd-hot-l"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 17l6-6 4 4 8-8M15 7h6v6"/></svg>ค้นบ่อย</span>${HOT.map(t => `<button type="button" data-hot="${esc(t)}">${esc(t)}</button>`).join('')}</div>
        ${all.length > 1 ? `<nav class="gd-chips" aria-label="เลือกหมวด"><button type="button" class="on" aria-pressed="true" data-cat="">ทั้งหมด</button>${all.map(c => `<button type="button" aria-pressed="false" data-cat="${esc(c.name)}">${c.icon ? esc(c.icon) + ' ' : ''}${esc(c.name)}</button>`).join('')}</nav>` : ''}
        <div class="gd-lay">${side}<div class="gd-lmain"><div class="gd-res"></div></div></div>`;
      const $res = $main.querySelector('.gd-res'); rstatAnim($main.querySelector('[data-rstat]'));
      $main.querySelector('.gd-intro-x')?.addEventListener('click', e => { LS.set('gdIntroHide', '1'); e.currentTarget.closest('.gd-intro').remove(); });
      $main.querySelector('.gd-intro-go')?.addEventListener('click', e => introVideo(e.currentTarget));
      const chips = [...$main.querySelectorAll('.gd-chips button, .gd-side-c')];
      const $qs = [...$main.querySelectorAll('.gd-search input')], $q = $qs.find(x => x.offsetParent) || $qs[0];
      let cat = '', q = '', ticket = 0, lvF = '';
      const savedSec = show => shelves(show);
      const onSaved = () => { if (!$res.isConnected) return document.removeEventListener('gd-saved', onSaved); if (cat || q) return; const old = $res.querySelector('.gd-saved'); const html = savedSec(true); if (old) { if (html) old.outerHTML = html; else old.remove(); } else if (html) $res.insertAdjacentHTML('afterbegin', html); lazyCards(); };
      document.addEventListener('gd-saved', onSaved);
      const render = r => {
        const savedHtml = savedSec(!cat && !q && !lvF);
        $res.innerHTML = (r.loose ? '<p class="gd-loose">🔎 ไม่พบเรื่องที่ตรงทุกคำ · แสดงเรื่องที่ตรงบางคำแทน</p>' : '') + (!cat && !q && !lvF ? problemsHtml() : '') + savedHtml + (r.cats.length ? r.cats.map(secHtml).join('')
          : (sum ? '<p class="gd-empty gd-nofind">ไม่พบคู่มือที่ตรงกับคำค้น ลองคำอื่นดูนะครับ</p>' : '<p class="gd-empty">ยังไม่มีเรื่องที่เผยแพร่ เร็ว ๆ นี้จะมีเพิ่มครับ</p>'));
        lazyCards();
        if (synced) { synced = false; onSaved(); }
      };
      const reload = async () => {
        if (q && !lvF) return sReload();
        $main.classList.remove('gd-searching');
        const my = ++ticket;
        $res.setAttribute('aria-busy', 'true');
        try { const r = await get(listUrl({ cat, q, lv: lvF })); if (my === ticket) render(r); }
        catch (e) { if (my === ticket) $res.innerHTML = errBox(e); }
        finally { if (my === ticket) $res.removeAttribute('aria-busy'); }
      };
      // ---------- Smart Search: ผลเรียงตามความเกี่ยวข้อง + ตัวกรอง + แนะนำคำค้น ----------
      let sType = '', sOff = 0, sLast = null, sIO = null, sSort = '', sSince = '';
      const sUrl = o => '/api/guides/search?' + new URLSearchParams(Object.entries({ q, cat, type: sType, sort: sSort, since: sSince, limit: 20, ...o }).filter(([, v]) => v !== '' && v != null)).toString();
      const rx = t => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      const markQ = (txt, hls, max = 3) => { let h = esc(String(txt || '').replace(/\*\*/g, '')); const ts = [...new Set(hls || [])].filter(t => t && t.length >= 2).sort((a, b) => b.length - a.length).slice(0, 12); if (!ts.length) return h; let n = 0; return h.replace(new RegExp('(' + ts.map(t => rx(esc(t))).join('|') + ')', 'gi'), m => (n++ < max ? `<mark class="sr-hl">${m}</mark>` : m)); };
      const strongHl = (r, m) => { const g = new Set((r.groups || []).flatMap(x => x.alts)); const own = (m && m.hl || []).filter(t => g.has(t)); return own.length ? own : [...g]; };
      const WHERE = { title: 'ตรงชื่อเรื่อง', cover: 'ตรงหัวข้อ', card: 'ตรงสรุป', q: 'ตรงคำถามในคู่มือ', sec: 'ตรงหัวข้อย่อย', intro: 'ตรงบทนำ', cat: 'ตรงหมวด', ans: 'พบในเนื้อหา' };
      const TYPES = [['', 'ทั้งหมด'], ['problem', 'ปัญหากฎหมาย'], ['know', 'ความรู้ทางกฎหมาย'], ['doc', 'ตัวอย่างเอกสาร'], ['law', 'มาตรากฎหมาย'], ['qa', 'สถานการณ์ในชีวิตประจำวัน']];
      const scard = c => { cardData.set(c.slug, c); const m = c.match || {}; const hls = strongHl(sLast || {}, m);
        const pc = progOf(c.slug), sv = isSaved(c.slug), why = WHERE[m.where];
        const go = pc >= 100 ? 'อ่านอีกครั้ง' : pc > 0 ? `อ่านต่อ <em>${toTh(Math.round(pc))}%</em>` : 'เริ่มอ่าน';
        return `<article class="sr-card"><a class="sr-main${c.scene ? ' has-th' : ''}" href="/guide/${esc(c.slug)}">${c.scene ? `<span class="sr-thumb" aria-hidden="true"><span class="gd-lc-img sr-timg" data-sc="${esc(c.scene)}" data-mz="${esc(pickMood(c.mood, c.slug + '#c'))}" data-k="${++cardK}"></span>${pc > 0 ? `<i class="sr-tp${pc >= 100 ? ' done' : ''}" style="--p:${Math.min(100, Math.round(pc))}%"></i>` : ''}</span>` : ''}
          <span class="sr-cat">${c.categoryIcon ? `<span aria-hidden="true">${esc(c.categoryIcon)}</span>` : ''}${esc(c.category)}${m.doc ? '<span class="sr-doc">มีตัวอย่างเอกสาร</span>' : ''}${why ? `<span class="sr-why${m.strong ? ' top' : ''}" title="เหตุที่เรื่องนี้ขึ้นมา">${m.strong ? 'ตรงที่สุด · ' : ''}${why}</span>` : ''}${pc >= 100 ? '<span class="sr-st done">✓ อ่านจบแล้ว</span>' : ''}${sv ? '<span class="sr-st sv">★ เก็บไว้</span>' : ''}</span>
          <h3>${markQ(c.title, hls, 2)}</h3>
          ${m.snip?.text ? `<p class="sr-snip">${markQ(m.snip.text, hls, 2)}</p>` : ''}
          <span class="sr-foot"><span class="sr-meta">${c.minutes ? `<span class="sr-mc sr-mt"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>${toTh(c.minutes)} นาที</span>` : ''}${c.updated ? `<span class="sr-mc sr-md"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="5.5" width="16" height="14" rx="3"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/></svg>อัปเดต ${esc(thDate(c.updated))}</span>` : ''}</span><span class="sr-go${pc > 0 && pc < 100 ? ' cont' : ''}">${go} <span aria-hidden="true">→</span></span></span></a>
          ${typeof c.published === 'boolean' ? `<div class="sr-admin">${pubPill(c)}</div>` : ''}</article>`; };
      const qaHtml = (list, hls, all) => { if (!list.length) return ''; const one = list.every(x => x.slug === list[0].slug);
        return `<section class="sr-block sr-qab"><h3 class="sr-bh"><span aria-hidden="true">💬</span><span class="sr-bht">สถานการณ์ที่ตรงกับคำค้น<small>${toTh(list.length)} คำถามในคู่มือ · กดแล้วไปที่ข้อนั้นเลย</small></span></h3>${one ? `<a class="sr-qsrc" href="/guide/${esc(list[0].slug)}"><span>จากคู่มือ</span>${list[0].categoryIcon ? esc(list[0].categoryIcon) + ' ' : ''}${esc(list[0].title)}</a>` : ''}<div class="sr-qa${one ? ' one' : ''}">${list.map((x, i) => `<a href="/guide/${esc(x.slug)}#${esc(x.id)}"><i aria-hidden="true"><svg viewBox="0 1.25 24 24"><path d="M5 5.5h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-6l-4 3.5v-3.5H5a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2z"/><path d="M10.2 9.6a1.9 1.9 0 1 1 2.6 1.8c-.5.2-.8.6-.8 1.1v.4"/><circle cx="12" cy="14.9" r=".6" fill="currentColor" stroke="none"/></svg></i><b>${markQ(x.q, hls, 2)}</b>${one ? '' : `<small>${x.categoryIcon ? esc(x.categoryIcon) + ' ' : ''}${esc(x.title)}</small>`}</a>`).join('')}</div>${!all && list.length >= 6 ? '<button type="button" class="sr-link" data-stype="qa">ดูสถานการณ์ทั้งหมด ›</button>' : ''}</section>`; };
      const lawHtml = secs => secs.length ? `<section class="sr-block"><h3 class="sr-bh"><span aria-hidden="true">⚖️</span> มาตรากฎหมายที่เกี่ยวข้อง <small>มาตราที่คู่มือชุดนี้อ้างบ่อย · กดอ่านตัวบทจริง</small></h3><div class="sr-law">${secs.map(c => `<span class="sr-lawi">${citeBtn({ law: c.law, sec: c.sec })}<a href="/guide/${esc(c.slug)}#${esc(c.id)}">ดูในคู่มือ ›</a></span>`).join('')}</div></section>` : '';
      const skel = () => `<div class="sr-load" role="status" aria-live="polite">
          <div class="sr-lhead"><span class="sr-lens" aria-hidden="true"><svg viewBox="0 0 48 48"><rect x="9" y="7" width="22" height="28" rx="4" fill="#fff" stroke="#E7D6BC" stroke-width="2"/><path d="M14 15h12M14 20h12M14 25h8" stroke="#E7D6BC" stroke-width="2.2" stroke-linecap="round"/><g class="sr-mag"><circle cx="30" cy="28" r="8" fill="rgba(255,241,199,.55)" stroke="#16263D" stroke-width="3"/><path d="m36 34 6 6" stroke="#16263D" stroke-width="3.4" stroke-linecap="round"/></g></svg></span>
            <div><b>กำลังค้นหา “${esc(q)}”</b><small class="sr-lmsg">กำลังอ่านคู่มือทุกเรื่อง…</small></div></div>
          <div class="sr-skel" aria-hidden="true"><div class="sr-skchips"><i></i><i></i><i></i><i></i></div>${'<div class="sr-skc"><i class="c"></i><i class="t"></i><i class="t2"></i><i class="d"></i><span><i class="f"></i><i class="g"></i></span></div>'.repeat(3)}</div>
          <p class="sr-slow" hidden>ใช้เวลานานกว่าปกติ… ถ้ายังไม่ขึ้น ลองกดค้นหาอีกครั้ง</p></div>`;
      let loadT = [];
      const loadMsgs = () => { loadT.forEach(clearTimeout); const M = ['กำลังจับคู่คำที่มีความหมายเดียวกัน…', 'กำลังเรียงเรื่องที่ตรงปัญหาที่สุด…']; loadT = M.map((m, i) => setTimeout(() => { const el = $res.querySelector('.sr-lmsg'); if (el) el.textContent = m; }, 700 + i * 900)); loadT.push(setTimeout(() => { $res.querySelector('.sr-slow')?.removeAttribute('hidden'); }, 8000)); };
      const sEmpty = r => `<div class="sr-empty" role="status">${mascot('point', 64)}<h3>ไม่พบเนื้อหาที่ตรงกับ “${esc(q)}”</h3><p>ลองใช้คำอื่น พิมพ์สั้นลง หรือเล่าปัญหาด้วยคำง่าย ๆ เช่น “โดนไล่ออก” “ค่าเช่า”</p>
        ${(r.fixes || []).length ? `<p>คุณหมายถึง ${r.fixes.map(([, b]) => `<button type="button" class="sr-chip" data-sq="${esc(b)}">${esc(b)}</button>`).join(' ')} ?</p>` : ''}
        <div class="sr-sugg"><b>คำค้นที่มีคู่มือ</b>${HOT.map(t => `<button type="button" class="sr-chip" data-sq="${esc(t)}">${esc(t)}</button>`).join('')}</div>
        <div class="sr-sugg"><b>ดูตามหมวด</b>${all.map(c => `<button type="button" class="sr-chip c" data-scat="${esc(c.name)}">${c.icon ? esc(c.icon) + ' ' : ''}${esc(c.name)}</button>`).join('')}</div></div>`;
      const sRender = (r, more) => {
        sLast = r;
        const hls = strongHl(r);
        if (more) { $res.querySelector('.sr-list')?.insertAdjacentHTML('beforeend', r.items.map(scard).join('')); sMore(r); lazyCards(); return; }
        const f = r.facets || { types: {}, cats: [] }, T = f.types || {};
        const totalAll = sType || cat ? null : r.total;
        if (!r.total && !(r.qa || []).length && !(r.secs || []).length) { $res.innerHTML = sEmpty(r); return; }
        const cnt = k => k === '' ? (T.problem || 0) + (T.know || 0) : T[k] || 0;
        const nF = (sType ? 1 : 0) + (sSince ? 1 : 0) + (sSort ? 1 : 0);
        const catAll = f.cats.reduce((n, c) => n + c.count, 0);
        const terms = (r.groups || []).map(g => g.label).concat((r.groups || []).flatMap(g => g.alts.filter(a => a !== g.label).slice(0, 2))).filter((x, i, a) => a.indexOf(x) === i).slice(0, 6);
        $res.innerHTML = `<div class="sr-head" role="status" aria-live="polite">
            <span class="sr-mz" aria-hidden="true">${mascot('curious+mag', 92)}</span><div class="sr-top"><h2 class="sr-h">ผลการค้นหา</h2><span class="sr-n">${sType === 'qa' ? `<b>${toTh((r.qa || []).length)}</b> สถานการณ์` : sType === 'law' ? `<b>${toTh((r.secs || []).length)}</b> มาตรา` : `พบ <b>${toTh(r.total.toLocaleString('en-US'))}</b> เรื่อง`}</span></div>
            <p class="sr-for">สำหรับ <q>${esc(q)}</q>${(r.fixes || []).length ? ` · ค้นด้วย <b>${r.fixes.map(([, b]) => esc(b)).join(', ')}</b>` : ''}${r.loose ? ' <span class="sr-loose">ตรงในเนื้อหาเท่านั้น</span>' : ''}</p>
            ${terms.length > 1 ? `<div class="sr-rel" aria-label="คำที่เกี่ยวข้อง">${terms.map(t => `<button type="button" data-sq="${esc(t)}">${esc(t)}</button>`).join('')}</div>` : ''}</div>
          <div class="sr-bar">
            <nav class="sr-cats" aria-label="หมวด">${[{ name: '', icon: '', count: catAll }].concat(f.cats).map(c => `<button type="button" data-scat2="${esc(c.name)}" aria-pressed="${c.name === cat}">${c.icon ? `<span aria-hidden="true">${esc(c.icon)}</span>` : ''}${c.name ? esc(c.name) : 'ทุกหมวด'}<span class="n">${toTh(c.count)}</span></button>`).join('')}</nav>
            <div class="sr-tools"><span class="sr-sortlbl">${sSort === 'latest' ? 'เรียงตามล่าสุด' : 'เรียงตามความเกี่ยวข้อง'}${sType ? ` · ${esc(TYPES.find(x => x[0] === sType)?.[1] || '')}` : ''}</span><button type="button" class="sr-fbtn" data-sfilter aria-haspopup="dialog"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/></svg>ตัวกรอง${nF ? `<span class="sr-fn">${toTh(nF)}</span>` : ''}</button></div>
          </div>
          ${sType === 'qa' ? qaHtml(r.qa || [], hls, true) : sType === 'law' ? lawHtml(r.secs || []) : `<div class="sr-list">${r.items.slice(0, 3).map(scard).join('')}${!sType ? qaHtml((r.qa || []).slice(0, 4), hls) : ''}${r.items.slice(3).map(scard).join('')}</div>${!sType && !r.offset ? lawHtml((r.secs || []).slice(0, 6)) : ''}<div class="sr-morebox"></div>`}
          <p class="sr-note">ผลการค้นหามาจากคู่มือที่เผยแพร่แล้ว · เป็นข้อมูลทั่วไป ไม่ใช่คำปรึกษากฎหมาย</p>`;
        sMore(r); lazyCards();
      };
      const sMore = r => {
        const box = $res.querySelector('.sr-morebox'); if (!box) return;
        const shown = $res.querySelectorAll('.sr-list .sr-card').length, left = r.total - shown;
        box.innerHTML = left > 0 ? `<button type="button" class="gd-more sr-more" data-snext="${shown}"><span>ดูเพิ่มอีก ${toTh(Math.min(20, left))} เรื่อง ↓</span><small>เหลืออีก ${toTh(left)} เรื่อง</small></button>` : (shown > 6 ? `<div class="sr-end"><span class="sr-end-m" aria-hidden="true">${mascot('happy+star', 64)}</span><div class="sr-end-t"><b>อ่านครบทุกเรื่องที่เกี่ยวข้องแล้ว ${toTh(shown)} เรื่อง</b><small>ยังไม่เจอเรื่องของคุณ? ลองคำอื่น หรือให้ Vellum ช่วยตรวจสัญญาของคุณโดยตรง</small>
            <span class="sr-end-a">${HOT.filter(t => t !== q).slice(0, 4).map(t => `<button type="button" class="sr-chip" data-sq="${esc(t)}">${esc(t)}</button>`).join('')}<a class="sr-end-cta" href="/">ตรวจสัญญาของฉัน →</a></span></div></div>` : '');
        sIO?.disconnect(); const b = box.querySelector('.sr-more');
        if (b && 'IntersectionObserver' in window) { sIO = new IntersectionObserver(es => { if (es.some(x => x.isIntersecting)) { sIO.disconnect(); b.click(); } }, { rootMargin: '400px' }); sIO.observe(b); }
      };
      function filterSheet(btn) {
        const f = sLast?.facets || { types: {}, cats: [] }, T = f.types || {};
        const d = new Date(), iso = x => x.toISOString().slice(0, 10);
        const ago = n => { const x = new Date(d); x.setDate(x.getDate() - n); return iso(x); };
        const DATES = [['', 'ทุกช่วงเวลา'], [ago(30), '30 วันล่าสุด'], [ago(90), '3 เดือนล่าสุด'], [`${d.getFullYear()}-01-01`, `ปีนี้ (${toTh(d.getFullYear() + 543)})`]];
        const curDate = DATES.find(x => x[0] === sSince) ? sSince : '';
        const radio = (name, val, label, cur, n) => `<label class="sf-opt${n === 0 && val !== cur ? ' zero' : ''}"><input type="radio" name="${name}" value="${esc(val)}"${val === cur ? ' checked' : ''}><span>${label}</span>${n != null ? `<em>${toTh(n)}</em>` : ''}</label>`;
        lastFocus = btn; removeSheet(); lastFocus = btn;
        const bg = document.createElement('div'); bg.className = 'gd-sheet-bg sf-bg';
        bg.innerHTML = `<div class="gd-sheet sf" role="dialog" aria-modal="true" aria-labelledby="sf-t"><div class="gd-grab" aria-hidden="true"></div>
          <div class="gd-sheet-h"><span class="sf-hi" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 6h16M7 12h10M10 18h4"/></svg></span><h2 id="sf-t">ตัวกรองผลการค้นหา</h2><button class="gd-x" type="button" aria-label="ปิด">✕</button></div>
          <form class="sf-form"><div class="sf-sum" aria-live="polite"></div>
            <fieldset><legend>เรียงตาม</legend><div class="sf-row">${radio('sort', '', 'ความเกี่ยวข้อง', sSort)}${radio('sort', 'latest', 'อัปเดตล่าสุด', sSort)}</div></fieldset>
            <fieldset><legend>ประเภทเนื้อหา</legend><div class="sf-col">${TYPES.map(([k2, l]) => radio('type', k2, `<i class="sf-ti" aria-hidden="true">${{ '': '✦', problem: '⚖️', know: '💡', doc: '📄', law: '📜', qa: '💬' }[k2] || ''}</i>${l}`, sType, k2 === '' ? (T.problem || 0) + (T.know || 0) : T[k2] || 0)).join('')}</div></fieldset>
            <fieldset><legend>หมวดหมู่</legend><div class="sf-col">${radio('cat', '', 'ทุกหมวด', cat)}${f.cats.map(c => radio('cat', c.name, `${c.icon ? esc(c.icon) + ' ' : ''}${esc(c.name)}`, cat, c.count)).join('')}</div></fieldset>
            <fieldset><legend>วันที่อัปเดต</legend><div class="sf-row wrap">${DATES.map(([v, l]) => radio('since', v, l, curDate)).join('')}</div></fieldset>
            <div class="sf-act"><button type="button" class="sf-reset">ล้างตัวกรอง</button><button type="submit" class="sf-go">ดูผลลัพธ์</button></div>
          </form></div>`;
        const form = bg.querySelector('form');
        form.addEventListener('submit', e => { e.preventDefault(); const v = new FormData(form); sSort = v.get('sort') || ''; sType = v.get('type') || ''; sSince = v.get('since') || ''; cat = v.get('cat') || ''; chips.forEach(x => { const on = x.dataset.cat === cat; x.classList.toggle('on', on); x.setAttribute('aria-pressed', String(on)); }); closeSheet(); sReload(); });
        const sfSync = () => { let n = 0; form.querySelectorAll('fieldset').forEach(fs => { const on = !!fs.querySelector('input:checked:not([value=""])'); fs.classList.toggle('sf-on', on); if (on) n++; }); const g = form.querySelector('.sf-go'); g.dataset.n = n ? toTh(n) : ''; form.querySelector('.sf-reset').disabled = !n;
          const on = [...form.querySelectorAll('input:checked:not([value=""])')]; form.querySelector('.sf-sum').innerHTML = on.length ? `<b>กำลังกรอง</b>${on.map(x => `<button type="button" data-sfx="${esc(x.name)}">${esc([...x.closest('label').querySelector('span').childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim())}<i aria-hidden="true">✕</i></button>`).join('')}` : '<b>ยังไม่ได้ตั้งตัวกรอง</b><small>แสดงทุกเรื่องที่ตรงกับคำค้น</small>'; };
        form.addEventListener('click', e => { const x = e.target.closest('[data-sfx]'); if (!x) return; const d = form.querySelector(`input[name="${x.dataset.sfx}"][value=""]`); if (d) d.checked = true; sfSync(); });
        form.addEventListener('change', sfSync);
        bg.querySelector('.sf-reset').addEventListener('click', () => { form.querySelectorAll('input[value=""]').forEach(x => { x.checked = true; }); sfSync(); });
        bg.addEventListener('click', e => { if (e.target === bg || e.target.closest('.gd-x')) closeSheet(); });
        document.body.appendChild(bg); sfSync(); document.addEventListener('keydown', onKey); bg.querySelector('.gd-x').focus();
      }
      // ประวัติการค้นหา (เก็บเฉพาะในเครื่องนี้ ล้างได้)
      const HKEY = 'gdSearchHist';
      const histQ = () => { try { return JSON.parse(LS.get(HKEY) || '[]').filter(x => typeof x === 'string').slice(0, 8); } catch { return []; } };
      const pushHist = v => { v = String(v || '').trim(); if (v.length < 2) return; LS.set(HKEY, JSON.stringify([v, ...histQ().filter(x => x !== v)].slice(0, 8))); };
      const sReload = async (more) => {
        const my = ++ticket;
        $main.classList.add('gd-searching');
        if (!more) { sOff = 0; const keep = $res.querySelector('.sr-list, .sr-empty'); if (keep) keep.closest('.gd-res').classList.add('sr-dim'); setTimeout(() => { if (my === ticket && $res.getAttribute('aria-busy')) { $res.classList.remove('sr-dim'); $res.innerHTML = skel(); loadMsgs(); } }, keep ? 250 : 0); }
        $res.setAttribute('aria-busy', 'true');
        try {
          const r = await get(sUrl({ offset: more ? sOff : 0 }));
          if (my !== ticket) return;
          sRender(r, more);
          if (!more && (r.total || (r.qa || []).length)) pushHist(q);
          try { const u = new URL(location.href); u.searchParams.set('q', q); history.replaceState(history.state, '', u.pathname + u.search); } catch {}
        } catch (e) {
          if (my !== ticket) return;
          $res.innerHTML = `<div class="sr-empty sr-err" role="alert"><h3>ระบบค้นหาขัดข้องชั่วคราว</h3><p>${esc(e.message || 'เชื่อมต่อไม่สำเร็จ')}</p><button type="button" class="sr-chip" data-sretry>ลองอีกครั้ง</button></div>`;
        } finally { if (my === ticket) { $res.removeAttribute('aria-busy'); $res.classList.remove('sr-dim'); loadT.forEach(clearTimeout); } }
      };
      $res.addEventListener('click', e => {
        const t = e.target.closest('[data-stype],[data-sq],[data-scat],[data-scat2],[data-sretry],[data-snext],[data-sfilter]'); if (!t) return;
        if (t.dataset.sfilter != null) { filterSheet(t); return; }
        if (t.dataset.scat2 != null) { cat = t.dataset.scat2; chips.forEach(x => { const on = x.dataset.cat === cat; x.classList.toggle('on', on); x.setAttribute('aria-pressed', String(on)); }); sReload(); return; }
        if (t.dataset.snext != null) { e.preventDefault(); t.disabled = true; sOff = +t.dataset.snext; sReload(true); return; }
        if (t.dataset.sretry != null) return sReload();
        if (t.dataset.stype != null) { sType = t.dataset.stype; sReload(); $res.scrollIntoView({ block: 'start', behavior: 'smooth' }); return; }
        if (t.dataset.scat != null) { cat = t.dataset.scat; q = ''; $qs.forEach(o => { o.value = ''; }); syncClear(); chips.forEach(x => { const on = x.dataset.cat === cat; x.classList.toggle('on', on); x.setAttribute('aria-pressed', String(on)); }); try { history.replaceState(history.state, '', location.pathname); } catch {} reload(); return; }
        if (t.dataset.sq != null) { const v = t.dataset.sq; $qs.forEach(o => { o.value = v; }); q = v; syncClear(); sType = ''; sReload(); }
      });
      $res.addEventListener('change', e => { const s = e.target.closest('[data-scatsel]'); if (!s) return; cat = s.value; chips.forEach(x => { const on = x.dataset.cat === cat; x.classList.toggle('on', on); x.setAttribute('aria-pressed', String(on)); }); sReload(); });
      $res.addEventListener('click', e => { const b = e.target.closest('.sr-law button.gd-law'); if (b) { e.preventDefault(); e.stopPropagation(); openCite(b); } }, true);

      // ช่องค้นหา: ไอคอน + ปุ่มล้าง + รายการแนะนำขณะพิมพ์ (หน่วงเวลา ไม่เรียกทุกตัวอักษร)
      const syncClear = () => $qs.forEach(o => o.closest('.gd-search')?.classList.toggle('has-q', !!o.value));
      let sugT = 0, sugTicket = 0;
      $qs.forEach(inp => {
        const lab = inp.closest('.gd-search'); if (!lab || lab.querySelector('.sr-x')) return;
        lab.classList.add('sr-box');
        lab.insertAdjacentHTML('afterbegin', '<svg class="sr-ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 4.5 4.5"/></svg>');
        lab.insertAdjacentHTML('beforeend', '<button type="button" class="sr-x" aria-label="ล้างคำค้น">✕</button><button type="button" class="sr-gob" aria-label="ค้นหา"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/></svg></button><div class="sr-sug" role="listbox" hidden></div>'); inp.placeholder = 'พิมพ์ปัญหาของคุณ เช่น เพื่อนยืมเงินไม่คืน'; if (lab.parentElement?.classList.contains('gd-msearch')) lab.insertAdjacentHTML('afterend', '<p class="sr-hint">พิมพ์เป็นประโยคได้เลย ไม่ต้องรู้ชื่อกฎหมาย</p>');
        inp.setAttribute('role', 'combobox'); inp.setAttribute('aria-autocomplete', 'list'); inp.setAttribute('aria-expanded', 'false');
        const box = lab.querySelector('.sr-sug'); const sid = 'srs' + Math.random().toString(36).slice(2, 7); box.id = sid; inp.setAttribute('aria-controls', sid);
        let outT = 0;
        const close = () => { inp.setAttribute('aria-expanded', 'false'); inp.removeAttribute('aria-activedescendant'); if (box.hidden) return; clearTimeout(outT); if (matchMedia('(prefers-reduced-motion: reduce)').matches) { box.hidden = true; return; } box.classList.add('is-out'); outT = setTimeout(() => { box.hidden = true; box.classList.remove('is-out'); }, 150); };
        const fit = (lift) => { const vv = window.visualViewport; if (!vv || box.hidden) return; let top = box.getBoundingClientRect().top; if (lift && vv.height + vv.offsetTop - top < 240 && !lab.closest('.gd-side')) { const hb = document.querySelector('.hd-wrap')?.getBoundingClientRect().bottom || 0, dy = lab.getBoundingClientRect().top - hb - 12; if (dy > 8) { window.scrollBy(0, dy); top -= dy; } } box.style.maxHeight = Math.max(170, Math.min(440, vv.height + vv.offsetTop - top - 12)) + 'px'; };
        const open = html => { if (!html) return close(); clearTimeout(outT); box.classList.remove('is-out'); box.classList.toggle('sr-hpanel', /sr-hhead|sr-hrel/.test(html)); box.innerHTML = html; box.hidden = false; inp.setAttribute('aria-expanded', 'true'); fit(true); setTimeout(fit, 350); };
        const opt = (i, ic, label, sub, data) => `<button type="button" role="option" id="${sid}-${i}" class="sr-opt" ${data}><span class="sr-oi" aria-hidden="true">${ic}</span><span class="sr-ot"><span class="sr-tt">${label}</span>${sub ? `<small>${sub}</small>` : ''}</span></button>`;
        const showSug = async () => {
          const v = inp.value.trim(), my = ++sugTicket;
          try {
            const r = await get('/api/guides/suggest?q=' + encodeURIComponent(v));
            if (my !== sugTicket || document.activeElement !== inp) return;
            let i = 0, h = '';
            if (!v) {
              const hq = histQ(), pa = (r.popular || []).length ? r.popular : HOT, pf = pa.filter(t => !hq.includes(t)), pop = (pf.length ? pf : pa).slice(0, 6);
              const CLK = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>';
              const CHV = '<svg class="sr-hchev" viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6 6 6-6 6"/></svg>';
              if (hq.length) h += `<div class="sr-hhead"><span class="sr-hti"><span class="sr-hbadge" aria-hidden="true">${CLK}</span>ค้นหาล่าสุด</span><button type="button" class="sr-hclr" data-hclr aria-label="ล้างประวัติค้นหาทั้งหมด" title="ล้างทั้งหมด"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 7h15M9.5 7V5h5v2M6.5 7l1 12.5h9l1-12.5M10.5 11v5M13.5 11v5"/></svg><span class="sr-hclr-t">ล้างทั้งหมด</span></button></div><div class="sr-hlist">`
                + hq.map((t, n) => `<button type="button" role="option" id="${sid}-${i++}" class="sr-opt sr-hit${n === 0 ? ' is-latest' : ''}" data-sv="${esc(t)}"><span class="sr-hclk" aria-hidden="true">${CLK}</span><span class="sr-ot"><span class="sr-tt">${esc(t)}</span></span>${n === 0 ? '<span class="sr-hnew">ล่าสุด</span>' : ''}${CHV}</button>`).join('') + '</div>';
              if (pop.length) h += `<div class="sr-hrel"><p class="sr-hrl"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 3l1.8 4.9L16.7 9.7l-4.9 1.8L10 16.4l-1.8-4.9L3.3 9.7l4.9-1.8z"/><path d="M18 13.5l.9 2.3 2.3.9-2.3.9-.9 2.3-.9-2.3-2.3-.9 2.3-.9z"/></svg>ค้นหาง่ายขึ้น ด้วยคำค้นยอดนิยม</p><div class="sr-hchips">` + pop.map(t => `<button type="button" role="option" id="${sid}-${i++}" class="sr-opt sr-hchip" data-sv="${esc(t)}">${esc(t)}</button>`).join('') + '</div></div>';
            }
            else {
              if ((r.terms || []).length) h += `<p class="sr-sh">คำค้นใกล้เคียง</p>` + r.terms.slice(0, 3).map(t => opt(i++, '🔎', markQ(t, [v]), '', `data-sv="${esc(t)}"`)).join('');
              if ((r.titles || []).length) h += `<p class="sr-sh">คู่มือที่ตรง${r.via ? ` “${esc(r.via)}”` : ''}${r.total ? ` · ทั้งหมด ${toTh(r.total)} เรื่อง` : ''}</p>` + r.titles.slice(0, 4).map(c => opt(i++, esc(c.categoryIcon || '📘'), esc(c.title), esc(c.category), `data-sg="${esc(c.slug)}"`)).join('');
              if ((r.cats || []).length) h += `<p class="sr-sh">หมวดที่เกี่ยวข้อง</p>` + r.cats.map(c => opt(i++, esc(c.icon || '📚'), esc(c.name), `${toTh(c.count)} เรื่องที่ตรง`, `data-sc="${esc(c.name)}"`)).join('');
              if (!h) h = '<p class="sr-sh">ยังไม่พบคำแนะนำ · กด Enter เพื่อค้นหา</p>'; else h += `<button type="button" role="option" id="${sid}-${i++}" class="sr-opt sr-oall" data-sv="${esc(v)}"><span class="sr-ot">ดูผลค้นหาทั้งหมดของ “${esc(v)}”</span><span aria-hidden="true">›</span></button>`;
            }
            open(h);
          } catch { close(); }
        };
        inp.addEventListener('focus', () => { clearTimeout(sugT); if (inp.value.trim() && inp.value.trim() === q) return; sugT = setTimeout(showSug, 60); });
        inp.addEventListener('input', () => { syncClear(); clearTimeout(sugT); sugT = setTimeout(showSug, 180); });
        inp.addEventListener('blur', () => setTimeout(close, 180));
        inp.addEventListener('keydown', e => {
          const os = [...box.querySelectorAll('.sr-opt')]; let k = os.findIndex(o => o.classList.contains('on'));
          if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && !box.hidden && os.length) { e.preventDefault(); os[k]?.classList.remove('on'); k = e.key === 'ArrowDown' ? (k + 1) % os.length : (k <= 0 ? os.length - 1 : k - 1); os[k].classList.add('on'); os[k].scrollIntoView({ block: 'nearest' }); inp.setAttribute('aria-activedescendant', os[k].id); }
          else if (e.key === 'Enter') { e.preventDefault(); if (k >= 0 && !box.hidden) { os[k].click(); return; } close(); clearTimeout(tq); const v = inp.value.trim(); q = v; reload(); inp.blur(); }
          else if (e.key === 'Escape') { close(); }
        });
        box.addEventListener('mousedown', e => e.preventDefault());
        document.addEventListener('pointerdown', e => { if (!box.hidden && !lab.contains(e.target)) { close(); inp.blur(); } }, true);
        if (window.visualViewport) { let kb = false; visualViewport.addEventListener('resize', () => { const open = visualViewport.height < innerHeight * .78; if (kb && !open && !box.hidden) { close(); if (document.activeElement === inp) inp.blur(); } kb = open; }); }
        box.addEventListener('click', e => {
          if (e.target.closest('[data-hclr]')) { LS.set(HKEY, '[]'); close(); inp.focus(); return; }
          const o = e.target.closest('.sr-opt'); if (!o) return; close();
          if (o.dataset.sg) { location.href = '/guide/' + o.dataset.sg; return; }
          if (o.dataset.sc) { cat = o.dataset.sc; chips.forEach(x => { const on = x.dataset.cat === cat; x.classList.toggle('on', on); x.setAttribute('aria-pressed', String(on)); }); }
          const v = o.dataset.sv != null ? o.dataset.sv : inp.value.trim();
          $qs.forEach(x => { x.value = v; }); syncClear(); clearTimeout(tq); q = v; sType = ''; reload(); inp.blur();
        });
        lab.querySelector('.sr-gob').addEventListener('click', () => { if (!inp.value.trim()) { inp.focus(); return; } inp.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true, cancelable: true })); });
        lab.querySelector('.sr-x').addEventListener('click', () => { $qs.forEach(x => { x.value = ''; }); syncClear(); clearTimeout(tq); q = ''; sType = ''; try { history.replaceState(history.state, '', location.pathname); } catch {} reload(); inp.focus(); });
      });
      syncClear();
      render(d);
      chips.forEach(b => b.addEventListener('click', () => {
        cat = b.dataset.cat;
        chips.forEach(x => { const on = x.dataset.cat === cat; x.classList.toggle('on', on); x.setAttribute('aria-pressed', String(on)); });
        reload();
      }));
      let tq = 0;
      $qs.forEach(inp => inp.addEventListener('input', () => { $qs.forEach(o => { if (o !== inp) o.value = inp.value; }); clearTimeout(tq); tq = setTimeout(() => { const v = inp.value.trim(); if (v !== q && (v.length >= 2 || !v)) { q = v; sType = ''; reload(); } }, 750); }));
      { const q0 = new URLSearchParams(location.search).get('q'); if (q0) { const inp = $qs.find(x => x.offsetParent) || $qs[0]; if (inp) { inp.value = q0.slice(0, 80); inp.dispatchEvent(new Event('input')); } } }
      $main.querySelector('.gd-auditbar')?.addEventListener('click', e => { const b = e.target.closest('[data-lvf]'); if (!b) return; lvF = lvF === b.dataset.lvf ? '' : b.dataset.lvf; $main.querySelectorAll('[data-lvf]').forEach(x => x.setAttribute('aria-pressed', String(x.dataset.lvf === lvF))); reload(); });
      $main.querySelectorAll('.gd-hot, .gd-side-hot').forEach(el => el.addEventListener('click', e => { const b = e.target.closest('[data-hot]'); if (!b) return; const inp = $qs.find(x => x.offsetParent) || $qs[0]; inp.value = b.dataset.hot; inp.dispatchEvent(new Event('input')); }));

      // ปุ่ม "ดูเพิ่ม" ของแต่ละหมวด: ขอการ์ดชุดถัดไปแล้วต่อท้าย
      $res.addEventListener('click', async e => {
        const pb = e.target.closest('[data-pub]');
        if (pb) {
          e.preventDefault(); e.stopPropagation(); if (pb.disabled) return; pb.disabled = true;
          const on = !pb.classList.contains('on');
          if (on && pb.dataset.lv === 'red' && !pb.dataset.sure) {
            pb.disabled = false;
            const t = toast('<span>🔴 เรื่องนี้ผลตรวจอัตโนมัติบอกว่าต้องแก้ก่อน ยังจะเผยแพร่ไหม?</span><button type="button" data-go>เผยแพร่</button><button type="button" data-x aria-label="ยกเลิก">✕</button>', 10000);
            t.querySelector('[data-x]').onclick = hideToast; t.querySelector('[data-go]').onclick = () => { hideToast(); pb.dataset.sure = '1'; pb.click(); };
            return;
          }
          try {
            const r = await setPublish({ slugs: [pb.dataset.pub], on });
            document.querySelectorAll(`[data-pub="${CSS.escape(pb.dataset.pub)}"]`).forEach(x => { x.classList.toggle('on', on); x.textContent = (x.dataset.lv ? LVI[x.dataset.lv] + ' ' : '') + (on ? '👁 เผยแพร่แล้ว' : '🔒 ร่าง · กดเพื่อเผยแพร่'); x.closest('.gd-lc')?.querySelector('.gd-lc-draft')?.toggleAttribute('hidden', on); });
            const cat = cardData.get(pb.dataset.pub)?.category; if (cat && pubInfo) pubInfo.byCat[cat] = (pubInfo.byCat[cat] || 0) + (on ? 1 : -1);
            pubTotal(r.total); toast(on ? '👁 เปิดให้คนทั่วไปอ่านแล้ว' : '🔒 ซ่อนจากคนทั่วไปแล้ว');
          } catch (err) { toast('⚠️ ' + err.message); } finally { pb.disabled = false; }
          return;
        }
        const pc = e.target.closest('[data-pubcat]');
        if (pc) {
          const on = pc.dataset.on === '1', name = pc.dataset.pubcat, green = !!pc.dataset.green;
          const t = toast(`<span>${on ? 'เปิดให้คนทั่วไปอ่าน' : 'ซ่อนจากคนทั่วไป'} ${green ? 'เฉพาะเรื่อง 🟢' : 'ทุกเรื่อง'}ในหมวด “${esc(name)}”?</span><button type="button" data-go>ยืนยัน</button><button type="button" data-x aria-label="ยกเลิก">✕</button>`, 10000);
          t.querySelector('[data-x]').onclick = hideToast;
          t.querySelector('[data-go]').onclick = async () => {
            hideToast();
            try { const r = await setPublish({ category: name, on, onlyGreen: green }); pubTotal(r.total); toast(`${on ? '👁 เปิด' : '🔒 ซ่อน'}แล้ว ${toTh(r.count)} เรื่อง`); setTimeout(() => location.reload(), 900); }
            catch (err) { toast('⚠️ ' + err.message); }
          };
          return;
        }
        const pr = e.target.closest('[data-prob]'); if (pr) { showProblem(pr.closest('.gd-prob'), +pr.dataset.prob, pr); return; }
        const pm = e.target.closest('.gd-prob-more'); if (pm) { const $q = $qs.find(x => x.offsetParent) || $qs[0]; $q.value = pm.dataset.q; $q.dispatchEvent(new Event('input')); $q.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
        const law = e.target.closest('.gd-qs button.gd-law'); if (law) { e.stopPropagation(); openCite(law); return; }
        const all = e.target.closest('.gd-qs-all'); if (all) { const t = all.nextElementSibling; all.previousElementSibling.insertAdjacentHTML('beforeend', t.innerHTML); t.remove(); all.remove(); return; }
        const un = e.target.closest('[data-unq]'); if (un) {
          LS.set('gdQs', JSON.stringify(qsList().filter(x => qKey(x.slug, x.id) !== un.dataset.unq)));
          const sec = un.closest('.gd-qs'); un.closest('.gd-qs-i').remove();
          const n = qsList().length; if (!n) sec.remove(); else sec.querySelector('.gd-sec-n').textContent = toTh(n) + ' ข้อ';
          toast('เอาข้อนี้ออกแล้ว');
        }
      });
      $res.addEventListener('click', async e => {
        const btn = e.target.closest('.gd-more:not(.gd-qs-all)');
        if (!btn || btn.disabled) return;
        btn.disabled = true;
        const my = ticket;
        try {
          const r = await get(listUrl({ cat: btn.dataset.more, q, lv: lvF, offset: btn.dataset.next }));
          if (my !== ticket) return;
          const G = r.cats[0];
          const sec = btn.closest('.gd-sec');
          if (!G || !sec) { btn.remove(); return; }
          sec.querySelector('.gd-grid').insertAdjacentHTML('beforeend', G.items.map(lcard).join(''));
          btn.insertAdjacentHTML('afterend', moreBtn(G));
          btn.remove();
          lazyCards();
        } catch { btn.disabled = false; }
      });
    } catch (e) { $main.innerHTML = errBox(e); }
  }

  // ---------- กล่อง "ตรวจสอบกับกฎหมายต้นฉบับ": รวมทุกมาตราที่อ้าง + วันที่ + สถานะการตรวจ + คำเตือนเรื่องที่ขึ้นกับข้อเท็จจริง/ประกาศ ----------
  function verifyBox(g) {
    const by = new Map();
    g.sections.forEach(s => s.items.forEach(it => (it.cite || []).forEach(c => { if (!c.law) return; if (!by.has(c.law)) by.set(c.law, new Map()); const m = by.get(c.law); if (!m.has(String(c.sec))) m.set(String(c.sec), c); })));
    if (!by.size) return '';
    const num = k => { const m = String(k).replace(/[๐-๙]/g, d => '๐๑๒๓๔๕๖๗๘๙'.indexOf(d)).match(/\d+/); return m ? +m[0] : 9e9; };
    const nSec = [...by.values()].reduce((n, m) => n + m.size, 0);
    const all = [g.summary.join(' '), ...g.sections.flatMap(s => s.items.map(it => it.a))].join(' ');
    const dep = /กฎกระทรวง|ประกาศ(?:ของ)?(?:ท้องถิ่น|กระทรวง|คณะกรรมการ|อธิบดี|กรม|นายทะเบียน)|ข้อบัญญัติ|ระเบียบ(?:กระทรวง|กรม)|ตามที่.{0,20}กำหนด|ประกาศเขต|เจ้าพนักงานท้องถิ่น|รัฐมนตรี(?:ประกาศ|กำหนด)|ดุลพินิจ|แล้วแต่กรณี|ข้อเท็จจริง/.test(all);
    const lawName = l => l.replace(/\s*(พ\.ศ\.|พุทธศักราช).*$/, '');
    return `<section class="gd-verify" id="gd-verify" aria-labelledby="gd-verify-h">
      <h2 id="gd-verify-h"><span aria-hidden="true">🔎</span>ตรวจสอบกับกฎหมายต้นฉบับ</h2>
      <p class="gd-verify-s">คู่มือนี้อ้าง <b>${toTh(nSec)} มาตรา</b> จาก <b>${toTh(by.size)} ฉบับ</b> · กดเลขมาตราเพื่ออ่านถ้อยคำจริงจากคลังกฎหมาย แล้วเทียบกับคำอธิบายด้านบนได้เลย</p>
      <ul class="gd-verify-l">${[...by].map(([law, m]) => `<li><div class="gd-verify-law"><b>${esc(law)}</b><a href="/library?q=${encodeURIComponent(lawName(law))}">เปิดทั้งฉบับ ›</a></div>
        <div class="gd-verify-secs">${[...m.values()].sort((a, b) => num(a.sec) - num(b.sec)).map(c => `<button type="button" class="gd-law" data-law="${esc(c.law)}" data-sec="${esc(c.sec)}" data-easy="${esc(c.easy || '')}">มาตรา ${esc(toTh(c.sec))}</button>`).join('')}</div></li>`).join('')}</ul>
      <dl class="gd-verify-m">
        <div><dt>ที่มาของตัวบท</dt><dd>ฉบับรวมของสำนักงานคณะกรรมการกฤษฎีกา ในคลังกฎหมาย Vellum</dd></div>
        ${g.updated ? `<div><dt>คู่มืออัปเดตล่าสุด</dt><dd>${esc(thDate(g.updated))}</dd></div>` : ''}
        <div><dt>กฎหมายที่อ้าง</dt><dd>${g.lawChanged ? `⚠️ ถูกแก้หลังเขียนคู่มือ: ${esc(g.lawChanged.join(', '))} · เรากำลังตรวจคำตอบให้ตรงฉบับใหม่` : '✓ ระบบเทียบกับตัวบทฉบับล่าสุดในคลังทุกครั้งที่อัปเดต ยังไม่พบการแก้ไข'}</dd></div>
        <div><dt>สถานะการตรวจ</dt><dd>${g.reviewed ? `✓ ตรวจโดยนักกฎหมาย${g.reviewer ? ' · ' + esc(g.reviewer) : ''}` : (g.checkedAt ? `⏳ ยังไม่ได้ตรวจโดยนักกฎหมาย · เทียบตัวบททีละข้อแล้ว (${esc(thDate(g.checkedAt))})` : '⏳ ยังไม่ได้ตรวจโดยนักกฎหมาย · ตรวจเทียบตัวบทอัตโนมัติแล้ว')}</dd></div>
      </dl>
      ${dep ? `<p class="gd-verify-w"><span aria-hidden="true">⚠️</span><span>บางเงื่อนไขในเรื่องนี้<b>ขึ้นกับข้อเท็จจริงของแต่ละกรณี หรือกฎกระทรวง/ประกาศ/ระเบียบ</b>ที่อาจไม่อยู่ในคู่มือนี้ ก่อนตัดสินใจควรตรวจกับหน่วยงานที่รับผิดชอบ หรือปรึกษาทนายความ</span></p>` : ''}
    </section>`;
  }

  // ---------- ศัพท์กฎหมายแบบกดได้ (public/legal-terms.js) ----------
  // เหลือง = คำศัพท์ · ฟ้า = สิทธิ/หน้าที่ · แดง = ข้อห้าม/ข้อยกเว้น/ผลเสีย — กดเฉพาะคำที่มีคำอธิบายจริงเท่านั้น
  const TERM_PRE = { 'ประมาท': '(?<!หมิ่น)', 'สุจริต': '(?<!ทุ)', 'ทุจริต': '(?<!สุ)', 'ฎีกา': '(?<!กฤษ)', 'ยอมความ': '(?<!ประนอม)', 'ต้อง': '(?<!ถูก)', 'ห้าม': '(?<!ข้อ)' };
  const TERM_NOT = { 'ตัวการ': '(?!์)', 'ทุจริต': '(?!ต)', 'ชำระหนี้': '(?!ตาม)', 'พินัย': '(?!กรรม)', 'ผู้ทรง': '(?!สิทธิ)', 'ตัวแทน': '(?!จำหน่าย|ขาย)', 'วรรค': '(?!ตอน)', 'ต้อง': '(?!การ|ระวางโทษ)', 'ห้าม': '(?!ปราม)' };
  const TK = { term: ['📘', 'คำศัพท์กฎหมาย'], right: ['⚖️', 'สิทธิและหน้าที่'], ban: ['⛔', 'ข้อห้าม / ข้อยกเว้น / ผลทางกฎหมาย'] };
  const termIdx = {};
  function termIndex(sheet) {
    const key = sheet ? 's' : 'g';
    if (termIdx[key] || !window.VELLUM_TERMS) return termIdx[key];
    const map = new Map(); VELLUM_TERMS.forEach(x => { if (x.sheet && !sheet) return; [x.t, ...(x.a || [])].forEach(w => map.set(w, x)); });
    const words = [...map.keys()].sort((a, b) => b.length - a.length);
    return (termIdx[key] = { map, re: new RegExp(words.map(w => (TERM_PRE[w] || '') + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + (TERM_NOT[w] || '')).join('|'), 'g') });
  }
  // ใส่ปุ่มคำศัพท์ลงในกลุ่มกล่องข้อความ: คำเดิมขีดแค่ครั้งแรกของกลุ่ม (คำเชื่อมในตัวบทอย่าง "ต้อง/ห้าม" ได้สูงสุด max ครั้ง)
  function wrapTerms(boxes, { sheet = false, max = 1, found } = {}) {
    const ix = termIndex(sheet); if (!ix) return;
    const seen = new Map();
    boxes.forEach(box => {
      const tw = document.createTreeWalker(box, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentElement.closest('.gd-own, .gd-paper, .gd-lt-meta, button, a, .gd-vd, .gd-term, .sx-pl, .sx-itn, .sx-tag, .sx-no') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT });
      const nodes = []; while (tw.nextNode()) nodes.push(tw.currentNode);
      nodes.forEach(nd => {
        const t = nd.nodeValue; ix.re.lastIndex = 0; let m, pos = 0, hit = false; const frag = document.createDocumentFragment();
        while ((m = ix.re.exec(t))) {
          const x = ix.map.get(m[0]); if (!x) continue;
          const n = seen.get(x.t) || 0; if (n >= (x.sheet ? max : 1)) continue;
          seen.set(x.t, n + 1); found?.set(x.t, x); hit = true;
          frag.append(t.slice(pos, m.index));
          const b = document.createElement('button'); b.type = 'button'; b.className = 'gd-term t-' + x.k; b.dataset.t = x.t; b.textContent = m[0];
          b.setAttribute('aria-haspopup', 'dialog'); b.setAttribute('aria-label', `${m[0]} — ${TK[x.k][1]} · แตะเพื่อดูความหมาย`);
          frag.append(b); pos = m.index + m[0].length;
        }
        if (hit) { frag.append(t.slice(pos)); nd.replaceWith(frag); }
      });
    });
  }
  // คำแนะนำครั้งแรก (ปิดได้ · แสดงไม่เกิน 3 ครั้งถ้าไม่ปิด)
  const TIP_KEY = 'vc_tip_terms';
  function firstTip() {
    let st; try { st = JSON.parse(localStorage.getItem(TIP_KEY) || '{}'); } catch { st = {}; }
    if (st.off || (st.n || 0) >= 3) return '';
    try { localStorage.setItem(TIP_KEY, JSON.stringify({ n: (st.n || 0) + 1 })); } catch {}
    return `<div class="gd-ftip" role="note"><span class="gd-ftip-i" aria-hidden="true">💡</span><p><b>เคล็ดลับ</b> คำที่มีไฮไลต์และเส้นประ แตะเพื่อดูความหมายได้ <span class="gd-term t-term demo" aria-hidden="true">ตัวอย่าง</span> <span class="gd-term t-right demo" aria-hidden="true">สิทธิ/หน้าที่</span> <span class="gd-term t-ban demo" aria-hidden="true">ข้อห้าม</span></p><button type="button" class="gd-ftip-x" aria-label="ปิดคำแนะนำ ไม่ต้องแสดงอีก">✕</button></div>`;
  }
  document.addEventListener('click', e => { const x = e.target.closest('.gd-ftip-x'); if (!x) return; x.closest('.gd-ftip')?.remove(); try { localStorage.setItem(TIP_KEY, '{"off":1}'); } catch {} });
  function markTerms(g) {
    const found = new Map();
    wrapTerms([...$main.querySelectorAll('.gd-sum li')], { found });
    $main.querySelectorAll('.gd-h2').forEach(h => { const grp = []; let el = h.nextElementSibling; while (el && !el.classList.contains('gd-h2')) { grp.push(...el.querySelectorAll('.gd-a, .gd-flag')); if (el.matches('.gd-a, .gd-flag')) grp.push(el); el = el.nextElementSibling; } wrapTerms(grp, { found }); });
    if (!found.size) return;
    const leg = null;
    const box = document.createElement('details'); box.className = 'gd-terms';
    const order = { ban: 0, right: 1, term: 2 };
    box.innerHTML = `<summary>📖 ศัพท์กฎหมายในเรื่องนี้ <b>${toTh(found.size)} คำ</b> <small>แตะคำที่มีไฮไลต์และเส้นประได้ทุกที่</small></summary><div class="gd-terms-l">${[...found.values()].sort((a, b) => order[a.k] - order[b.k]).map(x => `<button type="button" class="gd-term chip t-${x.k}" data-t="${esc(x.t)}" aria-haspopup="dialog"><span aria-hidden="true">${TK[x.k][0]}</span> ${esc(x.t)}</button>`).join('')}</div>`;
    (leg || $main.querySelector('.gd-meta'))?.after(box);
    const tip = firstTip(); if (tip) box.insertAdjacentHTML('beforebegin', tip);
  }
  let tipFrom = null;
  function closeTip(back = true) {
    const t = document.querySelector('.gd-tip'); if (!t) return;
    document.removeEventListener('keydown', tipKey);
    document.querySelectorAll('.gd-term[aria-expanded="true"]').forEach(b => b.setAttribute('aria-expanded', 'false'));
    t.classList.add('out'); setTimeout(() => t.remove(), matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 140);
    document.querySelector('.gd-tip-bg')?.remove();
    if (back && tipFrom?.isConnected) tipFrom.focus({ preventScroll: true });
  }
  function tipKey(e) { if (e.key === 'Escape') { e.stopPropagation(); closeTip(); } }
  function openTerm(btn, name) {
    const x = (termIndex(true)?.map || new Map()).get(name || btn.dataset.t) || termIndex(false)?.map.get(name || btn.dataset.t); if (!x) return;
    if (!name) tipFrom = btn;
    document.querySelector('.gd-tip')?.remove(); document.querySelector('.gd-tip-bg')?.remove();
    const [ic, kl] = TK[x.k];
    const tip = document.createElement('div'); tip.className = 'gd-tip k-' + x.k; tip.setAttribute('role', 'dialog'); tip.setAttribute('aria-modal', 'false'); tip.setAttribute('aria-labelledby', 'gd-tip-h');
    const rel = (x.r || []).slice(0, 4);
    tip.innerHTML = `<div class="gd-tip-h"><span class="gd-tip-ic" aria-hidden="true">${ic}</span><div><small class="gd-tip-k">${kl}</small><b id="gd-tip-h">${esc(x.t)}</b></div><button type="button" class="gd-tip-x" aria-label="ปิด">✕</button></div>
      <p class="gd-tip-d">${esc(x.d)}</p>${x.e ? `<p class="gd-tip-e"><span>ตัวอย่าง</span>${esc(x.e)}</p>` : ''}
      ${rel.length ? `<div class="gd-tip-r"><small>คำที่เกี่ยวข้อง</small>${rel.map(r => `<button type="button" data-tr="${esc(r)}">${esc(r)}</button>`).join('')}</div>` : ''}
      <div class="gd-tip-f">${x.s ? `<button type="button" class="gd-tip-law">📜 อ่านตัวบท ${esc(lawShort(x.s[0]))} ม.${esc(toTh(x.s[1]))} ›</button>` : ''}<small>💬 คำอธิบายภาษาง่ายโดย Vellum${x.s ? ' · อ้างอิงตัวบทตามปุ่ม' : x.sheet ? ' · ตามหลักการร่างกฎหมาย' : ''}</small></div>`;
    const mob = innerWidth < 700;
    if (mob) { const bg = document.createElement('div'); bg.className = 'gd-tip-bg'; bg.addEventListener('click', () => closeTip()); document.body.appendChild(bg); }
    document.body.appendChild(tip);
    if (!mob) {
      const r = btn.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
      tip.style.left = Math.max(12, Math.min(innerWidth - w - 12, r.left + r.width / 2 - w / 2)) + 'px';
      const below = r.bottom + 10 + h < innerHeight;
      tip.style.top = Math.max(8, below ? r.bottom + 10 : r.top - h - 10) + 'px';
      tip.classList.add('pop', below ? 'dn' : 'up');
    } else tip.classList.add('sheet');
    if (!name) document.querySelectorAll('.gd-term[aria-expanded="true"]').forEach(b => b.setAttribute('aria-expanded', 'false'));
    btn.setAttribute?.('aria-expanded', 'true');
    tip.querySelector('.gd-tip-x').addEventListener('click', () => closeTip());
    tip.querySelectorAll('[data-tr]').forEach(b => b.addEventListener('click', () => openTerm(btn, b.dataset.tr)));
    tip.querySelector('.gd-tip-law')?.addEventListener('click', () => { closeTip(false); openCite(fakeCite(x.s[0], x.s[1])); });
    document.addEventListener('keydown', tipKey);
    tip.querySelector('.gd-tip-x').focus({ preventScroll: true });
  }
  document.addEventListener('click', e => {
    const t = e.target.closest('button.gd-term'); if (t) { e.stopPropagation(); e.preventDefault(); return openTerm(t); }
    if (!e.target.closest('.gd-tip')) closeTip(false);
  }, true);
  addEventListener('scroll', e => { if (document.querySelector('.gd-tip.pop') && !e.target.closest?.('.gd-tip')) closeTip(false); }, { passive: true, capture: true });


  // ---------- อ่านคู่มือ ----------
  const citeBtn = c => c.law
    ? `<button type="button" class="gd-law" data-law="${esc(c.law)}" data-sec="${esc(c.sec)}" data-easy="${esc(c.easy || '')}">${esc(lawShort(c.law))} มาตรา ${esc(toTh(c.sec))} ›</button>`
    : `<span class="gd-law ext" title="${esc(c.note || '')}">${esc(c.label)}</span>`;

  const skel = () => `<div class="gd-skel" aria-hidden="true"><i class="w30"></i><div class="cv"><i class="art"></i><div><i class="w40"></i><i class="w80 big"></i><i class="w60 big"></i></div></div>
    <i class="w50"></i><div class="box"><i class="w90"></i><i class="w80"></i><i class="w70"></i></div><i class="w40 big"></i><div class="box tall"></div><div class="box"><i class="w60"></i><i class="w90"></i></div></div>`;
  async function viewGuide(slug) {
    $main.classList.remove('is-list');
    $main.innerHTML = skel();
    let g;
    try { g = await get('/api/guides/' + encodeURIComponent(slug)); }
    catch (e) { $main.innerHTML = e.status === 404 ? `<div class="lb-band"><div><b>ไม่พบคู่มือนี้</b><br><a href="/guide">ดูเรื่องทั้งหมด</a></div></div>` : errBox(e); return; }
    await comicReady(g.sections.map(s => s.panel && s.panel.scene));
    document.title = g.title + ' · เรียนรู้ · Vellum';
    let n = 0, qn = 0;
    const coverMood = pickMood(g.mood, g.slug + '#c');
    let prevMood = coverMood;
    $main.innerHTML = `
      ${g.isAdmin ? `<div class="gd-draft gd-adminbar" role="note">🛠️ ${g.published ? '👁 เปิดให้คนทั่วไปอ่านแล้ว' : '🔒 ฉบับร่าง · ตอนนี้เห็นเฉพาะแอดมิน'}${g.reviewed ? ' · ✓ ตรวจโดยนักกฎหมายแล้ว' : ' · ยังไม่ผ่านการตรวจโดยนักกฎหมาย'}
        ${g.reviewed ? '' : `<button type="button" class="gd-pub${g.published ? ' on' : ''}" data-pubone="${esc(g.slug)}">${g.published ? 'ซ่อนจากคนทั่วไป' : 'เปิดให้คนทั่วไปอ่านเรื่องนี้'}</button>`}
        ${g.audit ? `<details class="gd-audit"${g.audit.lv === 'red' ? ' open' : ''}><summary>${LVI[g.audit.lv]} ผลตรวจอัตโนมัติ (${esc(thDate(g.auditAt))}): ${g.audit.n ? toTh(g.audit.n) + ' จุดควรดู' : 'ไม่พบปัญหา'}</summary>
          ${g.audit.issues.length ? `<ul>${g.audit.issues.map(i => `<li class="lv-${esc(i.lv)}">${LVI[i.lv] || ''} ${i.q ? `<a href="#${esc(i.q)}" data-goq="${esc(i.q)}">ข้อ ${toTh(i.q.slice(1))}</a> · ` : ''}${esc(i.m)}${i.other ? ` · <a href="/guide/${esc(i.other)}">เปิดอีกเรื่อง ›</a>` : ''}</li>`).join('')}</ul>` : ''}
          <small>ตรวจอัตโนมัติ ช่วยหาจุดน่าสงสัยเท่านั้น ไม่ใช่การตรวจโดยนักกฎหมาย</small></details>` : ''}</div>` : ''}
      <div class="gd-crumb"><a href="/guide">เรียนรู้</a> › ${esc(g.category)}</div>
      ${g.coverLines.length ? `<div class="gd-cover"${window.VCComic ? ` data-bg="${esc(g.scene)}"` : ''}${g.coverLayout ? ` data-layout="${esc(g.coverLayout)}"` : ''}>${window.VCComic ? VCComic.coverBg(g.scene) : ''}
        ${g.coverLayout === 'banner' && window.VCComic && VCComic.coverWide && VCComic.coverWide(g.scene) ? `<div class="gd-cover-art" aria-hidden="true">${VCComic.coverWide(g.scene, 'cw')}<span class="gd-cover-m">${mascot(coverMood, 78)}</span></div>`
          : scene(g.scene, 'cv') ? `<div class="gd-cover-art" aria-hidden="true">${scene(g.scene, 'cv')}<span class="gd-cover-m">${mascot(coverMood, 66)}</span></div>`
          : `<div class="gd-cover-m" aria-hidden="true">${mascot(coverMood, 112)}</div>`}
        <div class="gd-cover-t"><small>${g.categoryIcon ? esc(g.categoryIcon) + ' ' : ''}คู่มือ · ${esc(g.category)}</small>
          <h1 data-say>${g.coverLines.map((l, i) => `<span>${i ? `<em>${esc(l)}</em>` : esc(l)}</span>`).join(' ')}</h1></div>
      </div>` : `<h1 class="gd-h1" data-say>${esc(g.title)}</h1>`}
      <div class="gd-meta">
        <span class="gd-mt">${g.minutes ? `<span class="gd-min">⏱ อ่าน ${toTh(g.minutes)} นาที</span>` : ''}${g.minutes && g.updated ? '<i aria-hidden="true">·</i>' : ''}${g.updated ? `<span>อัปเดต ${esc(thDate(g.updated))}</span>` : ''}</span>
        ${g.reviewed ? `<span class="gd-chip ok">✓ ตรวจโดยนักกฎหมาย${g.reviewer ? ' · ' + esc(g.reviewer) : ''}</span>` : '<span class="gd-chip wait" title="เนื้อหาตรวจเทียบตัวบทอัตโนมัติแล้ว แต่ยังไม่มีนักกฎหมายตรวจ">⏳ รอนักกฎหมายตรวจ</span>'}
        ${g.lawChanged ? '<a class="gd-chip law" href="#gd-verify">⚠️ กฎหมายที่อ้างเพิ่งถูกแก้ · กำลังตรวจ</a>' : ''}
        <span class="gd-acts"><details class="gd-howto"><summary aria-label="วิธีอ่านหน้านี้" title="วิธีอ่านหน้านี้">?</summary><div class="gd-legend" role="note"><b>วิธีอ่านหน้านี้</b><span><mark class="gd-hl">ไฮไลต์</mark> สรุปจากตัวบท · กดดูประโยคจริง</span><span><span class="gd-ownx"><span class="gd-own">💬 คำแนะนำ</span>ตัวสีน้ำเงิน</span> คำแนะนำ/ตีความของ Vellum ไม่ใช่ตัวบท</span><span><span class="gd-law-mini">มาตรา ›</span> กดอ่านตัวบทจริง</span></div></details></span>
      </div>
      ${g.summary.length ? `<div class="gd-sum" data-say><h2><span aria-hidden="true">⚡</span> สรุปใน 30 วินาที</h2><ul>${g.summary.map((s, i) => `<li${sumKind(s)}><span class="gd-si" aria-hidden="true">${sumIcon(s, i)}</span><span class="gd-st">${hlA(s)}</span></li>`).join('')}</ul><button type="button" class="gd-snap" data-snap>📸 บันทึกสรุปเป็นรูป · แชร์ต่อได้</button></div>` : ''}
      <div id="gd-body">
      ${g.sections.map(s => `<h2 class="gd-h2" id="gd-s${n + 1}" data-say><span class="gd-n" aria-hidden="true">${++n}</span>${esc(s.title)}</h2>
        ${s.panel && window.VCComic ? VCComic.panel(s.panel.scene, (prevMood = pickMood(s.panel.mood, g.slug + '#' + n, prevMood)), hlB(s.panel.say), 'ตอนที่ ' + n, 'p' + n, s.panel.layout, s.panel.bubble) : ''}
        ${s.items.map(it => `<div class="gd-item" id="q${++qn}" data-say><p class="gd-q">${esc(it.q)}</p><div class="gd-ans"><p class="gd-a">${ansHtml(it.q, it.a)}</p>
          ${it.cite.length ? `<div class="gd-cites">${it.cite.map(citeBtn).join('')}</div>` : ''}</div></div>`).join('')}`).join('')}
      ${g.redFlags.length ? `<h2 class="gd-h2" id="gd-flags" data-say>🚩 เจอแบบนี้ในสัญญา ระวัง</h2><div class="gd-flags">${g.redFlags.map((f, i) => `<div class="gd-flag" data-say><span class="gd-flag-i" aria-hidden="true">${i + 1}</span><div><b>${esc(f.text)}</b>${f.note ? `<small>${esc(f.note)}</small>` : ''}</div></div>`).join('')}</div>` : ''}
      </div>
      <section class="gd-fin" hidden aria-live="polite"><span class="gd-fin-m" aria-hidden="true"></span><div>
        <small class="gd-fin-k">อ่านจบแล้ว</small><h2>เก่งมาก! 🎉</h2>
        <div class="gd-fin-s"><span>✓ เข้าใจ <b>${toTh(qn)}</b> คำถามสำคัญ</span><span data-fin-n></span></div>
        <div class="gd-fin-b"><button type="button" data-fin-save>⭐ เก็บไว้</button>${g.summary.length ? '<button type="button" data-fin-snap>📸 แชร์สรุป</button>' : ''}<button type="button" data-fin-next class="p">อ่านเรื่องถัดไป →</button></div></div></section>
      ${g.cta ? ctaHtml(g) : ''}
      ${verifyBox(g)}
      <p class="gd-disc">ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย · ตัวบทที่อ้างอิงดึงจากคลังกฎหมายของ Vellum (ฉบับรวมกฤษฎีกา) · หากมีข้อพิพาทควรปรึกษาทนายความ</p>`;

    richAnswers(g);
    $main.addEventListener('click', e => { const b = e.target.closest('button.gd-law'); if (b) return openCite(b); const mk = e.target.closest('.gd-a mark.gd-hl'); if (mk && !mk.closest('.gd-ck, .gd-letter')) openHl(mk); });
    deskToc();
    deskRail(g);
    readProgress(g);
    readNext(g);
    ctaMid(g);
    stickyHead();
    deadlines(g);
    planCard(g);
    dock(g);
    voteBox(g);
    reveal();
    qLinks(g);
    markTerms(g);
    try { histAdd(g); } catch {}
    deepCite();
    if (g.isAdmin && g.audit) {
      g.audit.issues.forEach(i => { if (i.q) document.getElementById(i.q)?.classList.add('gd-flagged', 'lv-' + i.lv); });
      $main.querySelector('.gd-audit')?.addEventListener('click', e => { const a = e.target.closest('[data-goq]'); if (!a) return; e.preventDefault(); const el = document.getElementById(a.dataset.goq); el?.scrollIntoView({ behavior: 'smooth', block: 'center' }); el?.classList.add('gd-flash'); setTimeout(() => el?.classList.remove('gd-flash'), 2400); });
    }
    $main.querySelector('[data-pubone]')?.addEventListener('click', async e => {
      const b = e.currentTarget; b.disabled = true;
      try { await setPublish({ slugs: [g.slug], on: !g.published }); toast(!g.published ? '👁 เปิดให้คนทั่วไปอ่านแล้ว' : '🔒 ซ่อนแล้ว'); setTimeout(() => location.reload(), 800); }
      catch (err) { toast('⚠️ ' + err.message); b.disabled = false; }
    });
    saveBtn(g);
    qStars(g);
    markSeen(g);
    rushMode();
    $main.querySelector('[data-snap]')?.addEventListener('click', () => snapSummary(g));
    resumeSpot(g);
  }

  // ---------- คำตอบหลายหน้าตา: ตัวเลขสำคัญ / เช็กลิสต์กดติ๊กได้ / ตัวอย่างข้อความแบบกระดาษ (แปลงจากข้อความเดิม ไม่แก้เนื้อหา) ----------
  const CHK_KEY = 'gdChk';
  const FACT_RE = /(ภายใน|ไม่เกิน|อย่างน้อย|ล่วงหน้า(?:อย่างน้อย)?|ไม่น้อยกว่า|นับแต่)\s*([0-9๐-๙][0-9๐-๙,]*)\s*(วัน|เดือน|ปี|ชั่วโมง|บาท)|([0-9๐-๙][0-9๐-๙,]*)\s*(เท่า)ของ/g;
  const LETTER_Q = /(ตัวอย่าง|เขียนอย่างไร|เขียนยังไง|เขียนว่า|เขียนอะไร|ร่าง|ข้อความ|พูดว่า|พูดยังไง|พูดอย่างไร|แจ้งยังไง|แจ้งอย่างไร|ประโยค|ทักไป|ส่งข้อความ|บอกว่าอะไร|พูดอะไร)/, LETTER_NOT = /(ไหม|หรือไม่|หรือเปล่า|ได้ไหม)\s*[?？]?\s*$/;
  const balanced = h => ['span', 'mark', 'b', 'a', 'button'].every(t => (h.match(new RegExp('<' + t + '[\\s>]', 'g')) || []).length === (h.match(new RegExp('</' + t + '>', 'g')) || []).length);
  const chkAll = () => { try { return JSON.parse(LS.get(CHK_KEY) || '{}') || {}; } catch { return {}; } };
  function richAnswers(g) {
    const done = chkAll();
    $main.querySelectorAll('.gd-sum li').forEach(li => li.querySelectorAll('mark.gd-hl').forEach((m, i) => { if (i) m.classList.add('soft'); }));
    const flatIt = g.sections.flatMap(x => x.items);
    $main.querySelectorAll('.gd-item').forEach(item => {
      const data = /^q\d+$/.test(item.id) ? flatIt[+item.id.slice(1) - 1] : null;
      const a = item.querySelector('.gd-a'); if (!a) return;
      const q = item.querySelector('.gd-q')?.textContent || '';
      // ถ้าทั้งคำตอบเป็นคำแนะนำของ Vellum (กรอบ gd-ownx) → แปลงข้างในกรอบ แล้วคงป้าย 💬 ไว้หน้าสุด
      const own = a.children.length === 1 && a.firstElementChild.matches('.gd-ownx') && !a.textContent.replace(a.firstElementChild.textContent, '').trim() ? a.firstElementChild : null;
      const pill = own?.querySelector(':scope > .gd-own')?.outerHTML || '';
      let h = own ? own.innerHTML.replace(pill, '') : a.innerHTML, changed = false;
      // เช็กลิสต์ (1) (2) (3) … ต้องเรียงเลขต่อกันและแต่ละข้อปิดแท็กครบ
      const ms = [...h.matchAll(/\s*\(([1-9]|[๑-๙])\)\s*/g)];
      const num = x => '๐๑๒๓๔๕๖๗๘๙'.includes(x) ? '๐๑๒๓๔๕๖๗๘๙'.indexOf(x) : +x;
      let seq = []; for (const m of ms) { if (num(m[1]) === seq.length + 1) seq.push(m); }
      if (seq.length >= 2) {
        const parts = seq.map((m, i) => h.slice(m.index + m[0].length, i + 1 < seq.length ? seq[i + 1].index : h.length));
        const intro = h.slice(0, seq[0].index);
        if (balanced(intro) && parts.every(balanced) && parts.every(x => x.replace(/<[^>]+>/g, '').trim().length > 1)) {
          const id = g.slug + '#' + item.id, on = new Set(done[id] || []);
          h = `${intro ? `<span class="gd-ck-in">${intro}</span>` : ''}<ul class="gd-check" data-ck="${esc(id)}">${parts.map((x, i) => `<li><button type="button" class="gd-ck" role="checkbox" aria-checked="${on.has(i)}" data-i="${i}"><span class="gd-ck-b" aria-hidden="true"></span><span class="gd-ck-t">${x.replace(/[\s;,·]+$/, '')}</span></button></li>`).join('')}</ul><span class="gd-ck-n" aria-live="polite"></span>`;
          changed = true;
        }
      }
      // ตัวอย่างข้อความ/หนังสือ: เฉพาะคำถามที่ถามหาถ้อยคำ
      if (!changed && data && data.letter) {
        // มีแบบหนังสือที่เรียบเรียงแล้ว → แทนตัวอย่างในเครื่องหมายคำพูดด้วยหนังสือฉบับเต็ม (ถ้าไม่เจอคำพูด ต่อท้ายคำตอบ)
        const mask = h.replace(/<[^>]*>/g, t => '\u0001'.repeat(t.length));
        const m = /(?:&quot;|“|")((?:(?!&quot;|”|").){20,}?)(?:&quot;|”|")/.exec(mask);
        const lh = letterHtml(data.letter, data.cite, g, item.id);
        h = m ? h.slice(0, m.index) + lh + h.slice(m.index + m[0].length) : h + lh;
        changed = true;
      }
      if (!changed && LETTER_Q.test(q) && !LETTER_NOT.test(q)) {
        // หาเครื่องหมายคำพูดเฉพาะในข้อความ ไม่ใช่ในแท็ก HTML (class="…")
        const mask = h.replace(/<[^>]*>/g, t => '\u0001'.repeat(t.length));
        const m = /(?:&quot;|“|")((?:(?!&quot;|”|").){40,}?)(?:&quot;|”|")/.exec(mask);
        if (m) {
          const inner = h.slice(m.index + m[0].indexOf(m[1]), m.index + m[0].indexOf(m[1]) + m[1].length);
          if (balanced(inner) && !/<a[\s>]/.test(inner) && !/[?？]\s*(<\/[a-z]+>\s*)*$/.test(inner)) {
            h = h.slice(0, m.index) + docHtml(q, inner) + h.slice(m.index + m[0].length);
            changed = true;
          }
        }
      }
      if (changed) { const d = document.createElement('div'); d.className = a.className; d.innerHTML = own ? `<span class="gd-ownx gd-ownb">${pill}${h}</span>` : h; d.querySelectorAll('.gd-letter').forEach(l => { const m = l.closest('mark'); if (m) m.replaceWith(...m.childNodes); l.querySelectorAll('mark').forEach(x => x.replaceWith(...x.childNodes)); }); a.replaceWith(d); updCk(d); }
      // ตัวเลขสำคัญ ไม่เกิน 2 ค่า แสดงเป็นป้ายใหญ่เหนือคำตอบ
      const txt = (item.querySelector('.gd-a')?.textContent || ''), seen = new Set(), facts = [];
      for (const m of txt.matchAll(FACT_RE)) {
        const label = m[1] ? `${m[1]} ${toTh(m[2])} ${m[3]}` : `${toTh(m[4])} เท่า`;
        if (seen.has(label) || facts.length >= 2) continue; seen.add(label);
        const unit = m[3] || m[5]; facts.push(`<span class="gd-fact ${unit === 'บาท' || unit === 'เท่า' ? 'm' : 't'}"><span aria-hidden="true">${unit === 'บาท' || unit === 'เท่า' ? '฿' : '⏱'}</span>${esc(label)}</span>`);
      }
      if (facts.length) (item.querySelector('.gd-a') || item.querySelector('.gd-ans'))?.insertAdjacentHTML('afterbegin', `<div class="gd-facts" aria-label="ตัวเลขสำคัญ">${facts.join('')}</div>`);
    });
  }
  // ตัวอย่างถ้อยคำ 3 แบบ: หนังสือ (แบบหนังสือไทย) / ข้อความแชต / ถ้อยคำในคำร้อง-เอกสาร — ใช้ข้อความเดิมของคู่มือ เติมแค่โครงหนังสือ
  const DOC_LETTER = /(หนังสือ(?!รับรอง)|จดหมาย|บอกกล่าว|โนติส)/, DOC_MSG = /(ข้อความ(?!เขียนก่อน)|ทักไป|ทวง|ไลน์|แชต|อีเมล|พูด|บอกว่า|ตอบลูกค้า)/;
  const fillHtml = h => h.replace(/\(\s*(ชื่อ[^)]{0,20}|วันที่|เลข[^)]{0,12})\s*\)|\[\s*\]|\.{3,}|…+/g, m => `<span class="gd-fill">${/ชื่อ|วันที่|เลข/.test(m) ? esc(m.replace(/[()]/g, '')) : '&nbsp;'}</span>`);
  function docHtml(q, inner) {
    const qq = String(q).replace(/[?？]\s*$/, '').trim();
    const head = (ic, t) => `<span class="gd-letter-h"><span>${ic} ${t}</span><span class="gd-letter-a"><button type="button" class="gd-copy">คัดลอก</button>${ic === '✉️' ? '<button type="button" class="gd-doc">⬇ Word</button>' : ''}</span></span>`;
    if (DOC_LETTER.test(qq)) {
      let body = inner.trim(), to = '', subj = qq.replace(/^ตัวอย่าง/, '').replace(/^(หนังสือ|จดหมาย)/, '').replace(/(ควร)?(เขียน|ร่าง)(อย่างไร|ยังไง|ว่าอะไร)$/, '').replace(/^(ฉบับ|แบบ)/, '').trim();
      const tm = /^ถึง\s*(.+)$/.exec(subj); if (tm) { to = tm[1]; subj = ''; }
      const bm = /^เรียน\s*((?:คุณ|ท่าน)?\s*(?:\([^)]{1,20}\)|\S{1,30}))\s+/.exec(body); if (bm) { to = bm[1]; body = body.slice(bm[0].length); }
      if (subj.replace(/<[^>]+>/g, '').length < 5) subj = '';
      const att = /แนบ\s*([^()<]{2,60}?)(?:\)|\s*(?:$|ขอ|และ|เพื่อ|ซึ่ง|มา))/.exec(body.replace(/<[^>]+>/g, ''));
      const f = t => `<span class="gd-fill">${t}</span>`;
      return `<span class="gd-letter doc">${head('✉️', 'แบบหนังสือ')}<span class="gd-paper">
        <span class="gd-lt-from">${f('ที่อยู่ผู้ส่ง')}</span>
        <span class="gd-lt-date">วันที่ ${f('&nbsp;')} เดือน ${f('&nbsp;')} พ.ศ. ${f('&nbsp;')}</span>
        <span class="gd-lt-row"><b>เรื่อง</b> ${subj ? esc(subj) : f('เรื่องที่ต้องการแจ้ง')}</span>
        <span class="gd-lt-row"><b>เรียน</b> ${to ? (tm ? esc(to) : fillHtml(to)) : f('ชื่อผู้รับ / ตำแหน่ง')}</span>
        ${att ? `<span class="gd-lt-row"><b>สิ่งที่ส่งมาด้วย</b> ${esc(att[1].trim())}</span>` : ''}
        <span class="gd-lt-body">${fillHtml(body)}</span>
        <span class="gd-lt-body">จึงเรียนมาเพื่อโปรดดำเนินการ</span>
        <span class="gd-lt-sign">ขอแสดงความนับถือ<br><br>ลงชื่อ ${f('&nbsp;')}<br>( ${f('ชื่อ-นามสกุล')} )<br>โทร ${f('&nbsp;')}</span>
      </span><span class="gd-lt-note">แบบหนังสือโดย Vellum · เนื้อความจากคู่มือ · แก้ช่องสีเทาให้ตรงกับเรื่องของคุณ และเก็บสำเนา/หลักฐานการส่งไว้</span></span>`;
    }
    if (DOC_MSG.test(qq)) return `<span class="gd-letter msg">${head('💬', 'ตัวอย่างข้อความ')}<span class="gd-bubble">${fillHtml(inner)}</span></span>`;
    return `<span class="gd-letter">${head('📝', 'ตัวอย่างถ้อยคำ')}<span class="gd-letter-b">${fillHtml(inner)}</span></span>`;
  }
  // ---------- แบบหนังสือฉบับเต็ม (ข้อมูลจาก letters.py) ----------
  const LETTERS = new Map();
  const fillT = t => esc(t).replace(/\[([^\]]{0,60})\]/g, (_, x) => `<span class="gd-fill">${x.trim() || '&nbsp;'}</span>`);
  function letterHtml(L, cites, g, qid) {
    LETTERS.set(qid, { L, cites, g });
    const f = t => `<span class="gd-fill">${t}</span>`;
    const att = L.att || [];
    return `<span class="gd-letter doc full" data-lq="${esc(qid)}"><span class="gd-letter-h"><span>✉️ แบบหนังสือ</span><span class="gd-letter-a"><button type="button" class="gd-copy">คัดลอก</button><button type="button" class="gd-print" aria-label="พิมพ์หนังสือ">🖨</button><button type="button" class="gd-doc">⬇ Word</button></span></span>
      <span class="gd-paper">
        <span class="gd-lt-top"><span class="gd-lt-no">ที่ ${f('&nbsp;')}</span><span class="gd-lt-from">${f('ที่อยู่ผู้ส่ง')}<br>โทร ${f('&nbsp;')}</span></span>
        <span class="gd-lt-date">${f('วันที่')} ${f('เดือน')} พ.ศ. ${f('&nbsp;')}</span>
        <span class="gd-lt-row"><b>เรื่อง</b><span>${fillT(L.subj)}</span></span>
        <span class="gd-lt-row"><b>เรียน</b><span>${fillT(L.to)}</span></span>
        ${L.ref ? `<span class="gd-lt-row"><b>อ้างถึง</b><span>${fillT(L.ref)}</span></span>` : ''}
        ${att.length ? `<span class="gd-lt-row"><b>สิ่งที่ส่งมาด้วย</b><span>${att.length > 1 ? att.map((a, i) => `${toTh(i + 1)}. ${fillT(a)}`).join('<br>') : fillT(att[0])}</span></span>` : ''}
        ${(L.body || []).map(p => `<span class="gd-lt-body">${fillT(p)}</span>`).join('')}
        ${L.close ? `<span class="gd-lt-body">${fillT(L.close)}</span>` : ''}
        <span class="gd-lt-sign">ขอแสดงความนับถือ<span class="gd-lt-sig" aria-hidden="true"></span>( ${f('ชื่อ-นามสกุล')} )<br>${fillT(L.from)}</span>
      </span>
      <span class="gd-lt-meta">
        <span><i aria-hidden="true">📄</i><b>สถานะ</b><span>ตัวอย่างที่ Vellum เรียบเรียงจากคู่มือ · ไม่ใช่แบบฟอร์มทางราชการ</span></span>
        ${(cites || []).length ? `<span><i aria-hidden="true">⚖️</i><b>กฎหมายที่เกี่ยวข้อง</b><span class="gd-lt-law">${cites.map(citeBtn).join('')}</span></span>` : ''}
        <span><i aria-hidden="true">🗓</i><b>ตรวจเทียบตัวบท</b><span>${g.updated ? esc(thDate(g.updated)) : '—'} · ตัวบทจากคลังกฎหมาย (ฉบับรวมกฤษฎีกา)</span></span>
        <span class="gd-lt-tip">แก้ช่องสีเทาให้ตรงกับเรื่องของคุณ · ส่งแบบมีหลักฐาน เช่น ไปรษณีย์ลงทะเบียนตอบรับ แล้วเก็บสำเนาไว้</span>
      </span></span>`;
  }
  function letterWord(qid) {
    const D = LETTERS.get(qid); if (!D) return;
    const { L } = D, B = t => esc(t).replace(/\[([^\]]{0,60})\]/g, (_, x) => x.trim() ? `[${x.trim()}]` : '……………');
    const att = L.att || [];
    const row = (k, v) => `<tr><td style="width:3.2cm;vertical-align:top;font-weight:bold">${k}</td><td>${v}</td></tr>`;
    const html = `<html xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8"><title>${esc(L.subj)}</title>
<!--[if gte mso 9]><xml><w:WordDocument><w:View>Print</w:View></w:WordDocument></xml><![endif]-->
<style>@page Section1{size:21cm 29.7cm;margin:2.5cm 2cm 2cm 3cm}div.Section1{page:Section1}body{font-family:"TH Sarabun New","TH SarabunPSK","Sarabun",sans-serif;font-size:16pt;line-height:1.15}p{margin:0 0 6pt}td{font-family:inherit;font-size:16pt;padding:0 0 4pt}</style></head><body><div class="Section1">
<table style="width:100%;border-collapse:collapse"><tr><td style="vertical-align:top">ที่ ……………</td><td style="text-align:right;vertical-align:top">[ที่อยู่ผู้ส่ง]<br>โทร ……………</td></tr></table>
<p style="margin-left:7.5cm;margin-top:12pt">วันที่ …… เดือน …………… พ.ศ. ……</p>
<table style="border-collapse:collapse;margin-top:6pt">${row('เรื่อง', B(L.subj))}${row('เรียน', B(L.to))}${L.ref ? row('อ้างถึง', B(L.ref)) : ''}${att.length ? row('สิ่งที่ส่งมาด้วย', att.length > 1 ? att.map((a, i) => `${i + 1}. ${B(a)}`).join('<br>') : B(att[0])) : ''}</table>
${(L.body || []).concat(L.close ? [L.close] : []).map(p => `<p style="text-indent:2.5cm;margin-top:8pt">${B(p)}</p>`).join('')}
<p style="margin-left:7.5cm;margin-top:20pt;text-align:center">ขอแสดงความนับถือ<br><br><br>……………………………………<br>( [ชื่อ-นามสกุล] )<br>${B(L.from)}</p>
<p style="margin-top:28pt;font-size:11pt;color:#777">ตัวอย่างที่ Vellum เรียบเรียงจากคู่มือ · ไม่ใช่แบบฟอร์มทางราชการ · แก้ไขให้ตรงกับข้อเท็จจริงก่อนใช้</p>
</div></body></html>`;
    const url = URL.createObjectURL(new Blob(['﻿' + html], { type: 'application/msword' }));
    const a = document.createElement('a'); a.href = url; a.download = `vellum-${L.subj.replace(/[\\/:*?"<>|\[\]]/g, '').slice(0, 40)}.doc`; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 30000);
  }
  const fillOut = el => { const c = el.cloneNode(true); c.querySelectorAll('.gd-fill').forEach(f => { const t = f.textContent.replace(/\u00a0/g, '').trim(); f.replaceWith(t ? `[${t}]` : '……….'); }); return c; };
  const docText = l => {
    l = fillOut(l); document.body.appendChild(l); l.style.cssText = 'position:absolute;left:-9999px'; try {
    const p = l.querySelector('.gd-paper');
    if (!p) return (l.querySelector('.gd-letter-b, .gd-bubble')?.innerText || '').trim();
    return [...p.children].map(x => x.innerText.replace(/\u00a0/g, '…….').trim()).join('\n\n');
    } finally { l.remove(); }
  };
  function docWord(l) {
    l = fillOut(l); document.body.appendChild(l); l.style.cssText = 'position:absolute;left:-9999px';
    const p = l.querySelector('.gd-paper'); if (!p) { l.remove(); return; }
    const rows = [...p.children].map(x => { const c = x.className; const t = esc(x.innerText.replace(/ /g, '………….')).replace(/\n/g, '<br>'); return c.includes('from') || c.includes('date') ? `<p style="text-align:right">${t}</p>` : c.includes('sign') ? `<p style="margin-left:50%;text-align:center">${t}</p>` : c.includes('body') ? `<p style="text-indent:2.5cm">${t}</p>` : `<p>${t}</p>`; }).join('');
    const html = `<html xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8"><title>หนังสือ</title><style>body{font-family:"TH Sarabun New","Sarabun",sans-serif;font-size:16pt;line-height:1.4}p{margin:0 0 8pt}</style></head><body>${rows}<p style="font-size:11pt;color:#777">แบบหนังสือจาก Vellum เรียนรู้ · แก้ไขให้ตรงกับเรื่องของคุณก่อนใช้</p></body></html>`;
    l.remove();
    const url = URL.createObjectURL(new Blob(['﻿' + html], { type: 'application/msword' }));
    const a = document.createElement('a'); a.href = url; a.download = 'vellum-หนังสือ.doc'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 30000);
  }
  function updCk(box) {
    const ul = box.querySelector('.gd-check'); if (!ul) return;
    const all = ul.querySelectorAll('.gd-ck'), n = [...all].filter(b => b.getAttribute('aria-checked') === 'true').length;
    const out = box.querySelector('.gd-ck-n'); if (out) out.textContent = n ? `ทำแล้ว ${toTh(n)}/${toTh(all.length)}${n === all.length ? ' · ครบแล้ว 🎉' : ''}` : 'แตะเพื่อติ๊กข้อที่ทำแล้ว';
    box.classList.toggle('ck-done', n === all.length);
  }
  document.addEventListener('click', async e => {
    const b = e.target.closest('.gd-ck');
    if (b) {
      const on = b.getAttribute('aria-checked') !== 'true'; b.setAttribute('aria-checked', on);
      const ul = b.closest('.gd-check'), all = chkAll();
      all[ul.dataset.ck] = [...ul.querySelectorAll('.gd-ck')].map((x, i) => x.getAttribute('aria-checked') === 'true' ? i : -1).filter(i => i >= 0);
      if (!all[ul.dataset.ck].length) delete all[ul.dataset.ck];
      LS.set(CHK_KEY, JSON.stringify(all)); updCk(ul.closest('.gd-a')); syncPlan(); return;
    }
    const pr = e.target.closest('.gd-print'); if (pr) { const l = pr.closest('.gd-letter'); document.body.classList.add('gd-printing'); l.classList.add('gd-pr-on'); const off = () => { document.body.classList.remove('gd-printing'); l.classList.remove('gd-pr-on'); removeEventListener('afterprint', off); }; addEventListener('afterprint', off); window.print(); setTimeout(off, 1500); return; }
    const wd = e.target.closest('.gd-doc'); if (wd) { const l = wd.closest('.gd-letter'); if (l.dataset.lq) letterWord(l.dataset.lq); else docWord(l); toast('⬇ ดาวน์โหลดไฟล์ Word แล้ว เปิดแก้ช่องว่างได้เลย'); return; }
    const c = e.target.closest('.gd-copy');
    if (c) { const t = docText(c.closest('.gd-letter')); const ok = await copyText(t); c.textContent = ok ? 'คัดลอกแล้ว ✓' : 'คัดลอกไม่ได้'; setTimeout(() => { c.textContent = 'คัดลอก'; }, 1600); }
  });

  // ---------- บันทึกสรุปเป็นรูป (วาดบน canvas ในเครื่อง ไม่ส่งข้อมูลออก) → มือถือแชร์ได้ทันที คอมดาวน์โหลด ----------
  const svgImg = svgText => new Promise(ok => {
    if (!svgText) return ok(null);
    const t = /xmlns=/.test(svgText) ? svgText : svgText.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"');
    const im = new Image(); im.onload = () => ok(im); im.onerror = () => ok(null);
    im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(t);
  });
  const seg = (window.Intl && Intl.Segmenter) ? new Intl.Segmenter('th', { granularity: 'word' }) : null;
  // ตัดคำไทย (มี **ตัวหนา**) ให้พอดีความกว้าง → คืนบรรทัด แต่ละบรรทัดเป็นชิ้น [ข้อความ, หนาไหม]
  function wrapRuns(ctx, text, width, font, bold) {
    const runs = []; String(text).split(/(\*\*.+?\*\*)/).forEach(p => { if (!p) return; const b = /^\*\*.+\*\*$/.test(p); const t = b ? p.slice(2, -2) : p; (seg ? [...seg.segment(t)].map(x => x.segment) : t.split(/(?<=\s)/)).forEach(w => runs.push([w, b])); });
    const lines = []; let line = [], w = 0;
    for (const [t, b] of runs) {
      ctx.font = b ? bold : font; const tw = ctx.measureText(t).width;
      if (w + tw > width && line.length && t.trim()) { lines.push(line); line = []; w = 0; if (!t.trim()) continue; }
      if (!line.length && !t.trim()) continue;
      line.push([t, b]); w += tw;
    }
    if (line.length) lines.push(line);
    return lines;
  }
  async function snapSummary(g) {
    const W = 1080, H = 1350, P = 84;
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const ctx = cv.getContext('2d');
    const F = "'IBM Plex Sans Thai', 'Sukhumvit Set', 'Thonburi', sans-serif";
    try { await Promise.all(['500 40px', '700 40px'].map(w => document.fonts.load(`${w} 'IBM Plex Sans Thai'`, 'กขค'))); } catch {}
    // พื้นพาสเทลมีมิติ + เส้นกระดาษ
    const bg = ctx.createLinearGradient(0, 0, W, H); bg.addColorStop(0, '#FFF6E8'); bg.addColorStop(1, '#FFE2C2'); ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
    const glow = ctx.createRadialGradient(W * .82, 230, 10, W * .82, 230, 420); glow.addColorStop(0, 'rgba(255,255,255,.85)'); glow.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = glow; ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = 'rgba(160,120,60,.07)'; ctx.lineWidth = 1.5; for (let y = 40; y < H; y += 44) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    // หัว: โลโก้
    ctx.fillStyle = '#F08A24'; ctx.beginPath(); ctx.roundRect ? ctx.roundRect(P, 70, 64, 64, 16) : ctx.rect(P, 70, 64, 64); ctx.fill();
    ctx.fillStyle = '#1b1006'; ctx.font = '800 40px Georgia, serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('V', P + 32, 104);
    ctx.textAlign = 'left'; ctx.fillStyle = '#14202E'; ctx.font = `700 34px ${F}`; ctx.fillText('Vellum', P + 84, 104);
    ctx.fillStyle = '#6A768A'; ctx.font = `500 34px ${F}`; ctx.fillText('เรียนรู้', P + 84 + ctx.measureText('Vellum ').width + 12, 104);
    // น้องม้วน
    const m = await svgImg(mascot(pickMood(g.mood, g.slug + '#snap'), 260));
    if (m) { ctx.save(); ctx.shadowColor = 'rgba(60,30,0,.18)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12; ctx.drawImage(m, W - P - 250, 92, 250, 250 * (m.height / m.width || 1)); ctx.restore(); }
    // หมวด + ชื่อเรื่อง (ใช้ข้อความปกถ้ามี)
    let y = 200;
    ctx.font = `500 28px ${F}`; const tag = `${g.categoryIcon ? g.categoryIcon + ' ' : ''}คู่มือ · ${g.category}`; const tw = ctx.measureText(tag).width + 40;
    ctx.fillStyle = '#FFF6EA'; ctx.strokeStyle = '#F3C79A'; ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect ? ctx.roundRect(P, y, tw, 48, 24) : ctx.rect(P, y, tw, 48); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#B95E0E'; ctx.textBaseline = 'middle'; ctx.fillText(tag, P + 20, y + 25);
    y += 92; ctx.textBaseline = 'alphabetic';
    const head = g.coverLines.length ? g.coverLines : [g.title];
    head.forEach((t, i) => {
      const font = `700 ${g.coverLines.length ? 76 : 54}px ${F}`;
      wrapRuns(ctx, t, W - P * 2 - 270, font, font).forEach(line => { ctx.font = font; ctx.fillStyle = i ? '#D9731A' : '#14202E'; ctx.fillText(line.map(x => x[0]).join(''), P, y + 60); y += g.coverLines.length ? 96 : 70; });
    });
    y = Math.max(y + 24, 520);
    // กล่องสรุป
    const boxTop = y; const BX = P - 20, BW = W - (P - 20) * 2;
    const items = g.summary.slice(0, 4); const fN = `500 34px ${F}`, fB = `700 34px ${F}`, LH = 54;
    const wrapped = items.map(t => wrapRuns(ctx, t, BW - 120, fN, fB));
    let total = 96; const fit = []; for (const L of wrapped) { const room = Math.floor((H - 200 - boxTop - total - 30) / LH); if (room < 1) break; const take = L.slice(0, Math.min(4, room)); fit.push(take); total += take.length * LH + 22; if (take.length < Math.min(4, L.length)) break; }
    ctx.save(); ctx.shadowColor = 'rgba(80,50,10,.12)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10; ctx.fillStyle = '#FFFFFF';
    ctx.beginPath(); ctx.roundRect ? ctx.roundRect(BX, boxTop, BW, total + 10, 28) : ctx.rect(BX, boxTop, BW, total + 10); ctx.fill(); ctx.restore();
    ctx.fillStyle = '#F08A24'; ctx.fillRect(BX, boxTop + 28, 8, total - 46);
    ctx.fillStyle = '#B95E0E'; ctx.font = `700 32px ${F}`; ctx.fillText('สรุปใน 30 วินาที', BX + 48, boxTop + 66);
    y = boxTop + 120;
    fit.forEach((lines, k) => {
      ctx.fillStyle = '#F08A24'; ctx.beginPath(); ctx.arc(BX + 60, y - 12, 8, 0, Math.PI * 2); ctx.fill();
      lines.forEach((line, li) => {
        let x = BX + 88;
        line.forEach(([t, b]) => {
          ctx.font = b ? fB : fN; const w = ctx.measureText(t).width;
          if (b) { ctx.fillStyle = 'rgba(255,215,122,.75)'; ctx.fillRect(x - 1, y - 12, w + 2, 18); }
          ctx.fillStyle = b ? '#14202E' : '#44526A'; ctx.fillText(t, x, y); x += w;
        });
        if (li === lines.length - 1 && wrapped[k].length > lines.length) { ctx.fillStyle = '#44526A'; ctx.fillText('…', x, y); }
        y += LH;
      });
      y += 22;
    });
    // ท้าย: ชวนอ่านต่อ
    ctx.fillStyle = '#14202E'; ctx.beginPath(); ctx.roundRect ? ctx.roundRect(0, H - 120, W, 120, 0) : ctx.rect(0, H - 120, W, 120); ctx.fill();
    ctx.fillStyle = '#FFFFFF'; ctx.font = `700 32px ${F}`; ctx.fillText('อ่านฉบับเต็ม พร้อมตัวบทจริงทุกข้อ', P, H - 66);
    ctx.fillStyle = '#F2A65A'; ctx.font = `500 26px ${F}`; ctx.fillText(`${location.host}/guide/${g.slug}`.slice(0, 64), P, H - 28);
    ctx.fillStyle = '#8A6A45'; ctx.font = `500 22px ${F}`; ctx.textAlign = 'center'; ctx.fillText('ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย', W / 2, H - 150); ctx.textAlign = 'left';
    const blob = await new Promise(ok => cv.toBlob(ok, 'image/png'));
    if (!blob) return toast('สร้างรูปไม่สำเร็จ ลองอีกครั้ง');
    const name = `vellum-${g.slug}.png`, url = URL.createObjectURL(blob);
    const file = new File([blob], name, { type: 'image/png' });
    // แสดงตัวอย่าง + ปุ่มแชร์/บันทึก (iPhone กดค้างที่รูปเพื่อบันทึกได้ด้วย)
    document.querySelector('.gd-sheet-bg')?.remove();
    const bgEl = document.createElement('div'); bgEl.className = 'gd-sheet-bg gd-snapbg';
    const canShare = navigator.canShare && navigator.canShare({ files: [file] });
    bgEl.innerHTML = `<div class="gd-sheet gd-snapsheet" role="dialog" aria-modal="true" aria-label="รูปสรุป"><div class="gd-sheet-h"><h2>รูปสรุปพร้อมแชร์ 🎉</h2><button type="button" class="gd-x" data-close aria-label="ปิด">✕</button></div>
      <img src="${url}" alt="รูปสรุปคู่มือ ${esc(g.title)}"><div class="gd-snapbtns">${canShare ? '<button type="button" data-share class="p">แชร์รูปนี้</button>' : ''}<a href="${url}" download="${esc(name)}" class="${canShare ? '' : 'p'}">บันทึกรูป</a></div>
      <p class="gd-snaphint">บน iPhone กดค้างที่รูปแล้วเลือก "บันทึกไปยังรูปภาพ" ได้เลย</p></div>`;
    const close = () => { bgEl.remove(); URL.revokeObjectURL(url); };
    bgEl.addEventListener('click', e => { if (e.target === bgEl || e.target.closest('[data-close]')) close(); });
    bgEl.querySelector('[data-share]')?.addEventListener('click', async () => { try { await navigator.share({ files: [file], title: g.title, text: `${g.title}\n${location.origin}/guide/${g.slug}` }); } catch {} });
    document.body.appendChild(bgEl);
  }

  async function copyText(t) {
    try { await navigator.clipboard.writeText(t); return true; } catch {
      const ta = document.createElement('textarea'); ta.value = t; ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select();
      let ok = false; try { ok = document.execCommand('copy'); } catch {} ta.remove(); return ok;
    }
  }

  // ---------- ⭐ เก็บเรื่องไว้อ่านทีหลัง (localStorage gdSaved · แสดงบนหน้ารวม) ----------
  const savedList = () => { try { const a = JSON.parse(LS.get('gdSaved') || '[]'); return Array.isArray(a) ? a : []; } catch { return []; } };
  function saveBtn(g) {
    const meta = $main.querySelector('.gd-meta'); if (!meta) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'gd-star';
    const paint = () => { const on = savedList().some(x => x.slug === g.slug); b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); b.textContent = on ? '★ เก็บแล้ว' : '☆ เก็บไว้'; b.title = on ? 'เอาออกจากที่เก็บไว้' : 'เก็บไว้อ่านทีหลัง'; };
    b.addEventListener('click', () => { toggleSaved(g); paint(); });
    (meta.querySelector('.gd-acts') || meta).prepend(b); paint();
  }

  // ---------- เริ่มจากปัญหาของคุณ: ปุ่มสถานการณ์ → ค้นหลายคำพร้อมกัน แล้วรวมเรื่องที่ตรงหลายคำขึ้นก่อน ----------
  const HOT = ['เลิกจ้าง', 'เงินประกัน', 'โอนเงินผิด', 'ทวงหนี้', 'ลาคลอด', 'มรดก', 'ค้ำประกัน'];
  const PROBLEMS = [
    ['💼', 'โดนเลิกจ้าง / ให้ออก', ['เลิกจ้าง', 'ค่าชดเชย', 'ไล่ออก']],
    ['💸', 'นายจ้างไม่จ่าย / หักเงิน', ['ค้างจ่าย', 'หักค่าจ้าง', 'ค่าจ้าง']],
    ['🏠', 'เช่าห้อง / คืนเงินประกัน', ['เงินประกัน', 'มัดจำ', 'ผู้เช่า']],
    ['🚨', 'โดนหลอก / โอนเงินผิด', ['มิจฉาชีพ', 'หลอก', 'โอนเงิน']],
    ['📞', 'โดนทวงหนี้', ['ทวงหนี้', 'ดอกเบี้ย', 'บัตรเครดิต']],
    ['🤝', 'ค้ำประกัน / ให้ยืมเงิน', ['ค้ำประกัน', 'ยืมเงิน', 'กู้']],
    ['👪', 'มรดก / พินัยกรรม', ['มรดก', 'พินัยกรรม', 'ทายาท']],
    ['🛒', 'ซื้อของแล้วมีปัญหา', ['ชำรุด', 'ผู้บริโภค', 'คืนเงิน']],
  ];
  // ภาพประจำหมวด 8 แบบ ชุดเดียวกัน (ส้ม-ครีม-กรม มีแสงเงาแบบนูน) แทนอีโมจิหลายสไตล์
  const PROB_DEFS = '<svg class="gd-pi-defs" width="0" height="0" aria-hidden="true" focusable="false"><defs><linearGradient id="piO" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC27A"/><stop offset=".55" stop-color="#F79324"/><stop offset="1" stop-color="#E0771A"/></linearGradient><linearGradient id="piC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F6E7D2"/></linearGradient><linearGradient id="piN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F4A6E"/><stop offset="1" stop-color="#172A43"/></linearGradient></defs></svg>';
  const PROB_IC = [
    '<path d="M15 12.5v-2.2a2.3 2.3 0 0 1 2.3-2.3h5.4a2.3 2.3 0 0 1 2.3 2.3v2.2" fill="none" stroke="url(#piN)" stroke-width="2.4"/><rect x="7" y="12" width="26" height="19" rx="4.5" fill="url(#piO)"/><path d="M7 19.5h26" stroke="#C9650F" stroke-width="1.2" opacity=".55"/><rect x="17" y="17.5" width="6" height="5" rx="1.6" fill="url(#piC)"/><path d="M10 14.5h20" stroke="#fff" stroke-width="1.4" stroke-linecap="round" opacity=".45"/>',
    '<rect x="6" y="11" width="24" height="15" rx="3.5" fill="url(#piC)" stroke="#E7CFAE"/><circle cx="18" cy="18.5" r="3.6" fill="none" stroke="#E7A25A" stroke-width="1.6"/><circle cx="27" cy="27" r="7" fill="url(#piO)"/><path d="M23.6 27h6.8" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/><path d="M23 23.2a5 5 0 0 1 3-1.6" stroke="#fff" stroke-width="1.2" stroke-linecap="round" opacity=".5"/>',
    '<path d="M6.5 19.5 20 8l13.5 11.5" fill="none" stroke="url(#piN)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M10 18.5 20 10l10 8.5V31a1.5 1.5 0 0 1-1.5 1.5h-17A1.5 1.5 0 0 1 10 31z" fill="url(#piO)"/><rect x="16.5" y="22" width="7" height="10.5" rx="1.8" fill="url(#piC)"/><circle cx="21.6" cy="27.4" r=".9" fill="#E0771A"/><path d="M13 20.5 20 14.5" stroke="#fff" stroke-width="1.4" stroke-linecap="round" opacity=".45"/>',
    '<path d="M20 6.5 31 10.5v8.2c0 7-4.7 11.6-11 14.3C13.7 30.3 9 25.7 9 18.7v-8.2z" fill="url(#piC)" stroke="#E7CFAE"/><path d="M20 9.8 28 12.7v6c0 5-3.3 8.4-8 10.5-4.7-2.1-8-5.5-8-10.5v-6z" fill="url(#piO)"/><path d="M20 14.5v6.5" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/><circle cx="20" cy="24.6" r="1.6" fill="#fff"/>',
    '<path d="M11.5 8.5h4l2.2 6-3 2.2a14 14 0 0 0 7.6 7.6l2.2-3 6 2.2v4c0 1.6-1.4 3-3 2.9C17.8 29.8 9.7 21.7 9 12c-.1-1.7 1.3-3.5 2.5-3.5z" fill="url(#piO)"/><path d="M12.6 11.2c.6 4.2 2.4 7.8 5 10.5" stroke="#fff" stroke-width="1.3" stroke-linecap="round" opacity=".45" fill="none"/><path d="M23 6.5h9a2 2 0 0 1 2 2v5.5a2 2 0 0 1-2 2h-5l-3.4 2.6v-2.6H23a2 2 0 0 1-2-2V8.5a2 2 0 0 1 2-2z" fill="url(#piN)"/><circle cx="25" cy="11.3" r="1" fill="#FFC27A"/><circle cx="27.6" cy="11.3" r="1" fill="#FFC27A"/><circle cx="30.2" cy="11.3" r="1" fill="#FFC27A"/>',
    '<rect x="8" y="6.5" width="19" height="25" rx="3.5" fill="url(#piC)" stroke="#E7CFAE"/><path d="M12 12h11M12 16h11M12 20h7" stroke="#C9B394" stroke-width="1.6" stroke-linecap="round"/><path d="M12 26.5c1.5-2 2.6-2 3.4 0s1.8 1.4 3-.4" fill="none" stroke="url(#piN)" stroke-width="1.6" stroke-linecap="round"/><circle cx="28" cy="27" r="6.5" fill="url(#piO)"/><path d="M28 23.8v6.4M25.6 25.4c.6-1 4.2-1.3 4.6.3.4 1.8-4.6 1.4-4.4 3.2.2 1.6 4 1.3 4.7.2" stroke="#fff" stroke-width="1.4" stroke-linecap="round" fill="none"/>',
    '<path d="M10.5 9h16a4 4 0 0 1 4 4v14.5a3.5 3.5 0 0 1-3.5 3.5h-16" fill="url(#piC)" stroke="#E7CFAE"/><rect x="7" y="7" width="7" height="25" rx="3.5" fill="url(#piO)"/><path d="M18 14h9M18 18h9M18 22h5" stroke="#C9B394" stroke-width="1.6" stroke-linecap="round"/><circle cx="25.5" cy="27" r="3.6" fill="url(#piN)"/><path d="m23.6 29.8-1 3.6 2.9-1.4 2.9 1.4-1-3.6" fill="url(#piN)"/><circle cx="25.5" cy="27" r="1.3" fill="#FFC27A"/>',
    '<path d="M9.5 13.5h21l-1.6 16.4a2.4 2.4 0 0 1-2.4 2.1H13.5a2.4 2.4 0 0 1-2.4-2.1z" fill="url(#piO)"/><path d="M15 16v-3.5a5 5 0 0 1 10 0V16" fill="none" stroke="url(#piN)" stroke-width="2.4" stroke-linecap="round"/><path d="M24 25.2a4.4 4.4 0 1 1-1.3-3.1" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="m23.2 19.8-.4 2.6 2.6.3" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M12.4 16h15" stroke="#fff" stroke-width="1.3" stroke-linecap="round" opacity=".45"/>',
  ];
  function problemsHtml() {
    return `<section class="gd-prob" aria-label="เริ่มจากปัญหาของคุณ">${PROB_DEFS}<h2><span class="gd-prob-mz" aria-hidden="true"><svg class="gd-prob-ic" viewBox="0 0 40 40"><circle cx="20" cy="20" r="15" fill="url(#piO)"/><circle cx="20" cy="20" r="11.2" fill="url(#piC)"/><path d="M20 10.5v2.2M20 27.3v2.2M10.5 20h2.2M27.3 20h2.2" stroke="#E0B98C" stroke-width="1.6" stroke-linecap="round"/><path d="m24.6 15.4-3 6.2-6.2 3 3-6.2z" fill="url(#piN)"/><path d="m24.6 15.4-6.2 3 3.2 3.2z" fill="url(#piO)"/><circle cx="20" cy="20" r="1.4" fill="#fff"/><path d="M12.5 12.6a11 11 0 0 1 6-3" stroke="#fff" stroke-width="1.4" stroke-linecap="round" fill="none" opacity=".55"/></svg></span><span class="gd-prob-ht">เริ่มจากปัญหาของคุณ<small>เลือกเรื่องที่ตรงที่สุด เดี๋ยวน้องม้วนหาคู่มือที่ควรอ่านก่อนให้</small></span></h2>
      <div class="gd-prob-g">${PROBLEMS.map((p, i) => `<button type="button" data-prob="${i}" aria-expanded="false"><span class="gd-pi" aria-hidden="true"><svg viewBox="0 0 40 40">${PROB_IC[i] || ''}</svg></span><span class="gd-pt">${esc(p[1])}</span><span class="gd-pchk" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="m4 8.4 2.6 2.5L12 5.4"/></svg></span></button>`).join('')}</div>
      <div class="gd-prob-out" hidden></div></section>`;
  }
  // รายการคู่มือที่เกี่ยวข้อง (ใต้ปุ่มปัญหา): เรื่องแรกเด่น "อ่านก่อน" ที่เหลือเป็นแถวย่อ · ปกขนาดเท่ากัน · สถานะอ่านแล้ว/ยังไม่อ่าน/ฉบับร่าง
  let relK = 0;
  function relRow(g, n) {
    cardData.set(g.slug, g);
    const pc = progOf(g.slug), draft = !(g.reviewed || g.published !== false);
    const st = pc >= 100 ? '<span class="gd-rel-s is-done"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 8.4 2.6 2.5L12 5.4"/></svg>อ่านแล้ว</span>'
      : pc >= 3 ? `<span class="gd-rel-s is-part"><i style="--p:${Math.min(100, pc)}%" aria-hidden="true"></i>อ่านแล้ว ${toTh(pc)}%</span>` : '<span class="gd-rel-s is-un">ยังไม่อ่าน</span>';
    return `<a class="gd-rel-r${n === 0 ? ' is-top' : ''}${pc >= 100 ? ' is-done' : ''}" href="/guide/${esc(g.slug)}" style="--i:${n}"><span class="gd-rel-img" aria-hidden="true"><span class="gd-lc-frame">${scene(g.scene, 'q' + (++relK))}</span><span class="gd-lc-mz">${mascot(pickMood(g.mood, g.slug + '#c'), n === 0 ? 64 : 50)}</span></span>
      <span class="gd-rel-b">${n === 0 ? '<span class="gd-rel-top">⭐ แนะนำให้อ่านก่อน</span>' : ''}<small class="gd-rel-c">${g.categoryIcon ? esc(g.categoryIcon) + ' ' : ''}${esc(g.category)}${g.minutes ? ` · ${toTh(g.minutes)} นาที` : ''}</small><b>${esc(g.title)}</b>
      <span class="gd-rel-f">${st}${draft ? '<span class="gd-rel-s is-draft">ฉบับร่าง</span>' : ''}<span class="gd-rel-go">${pc >= 100 ? 'อ่านอีกครั้ง' : pc >= 3 ? 'อ่านต่อ' : 'อ่านคู่มือ'}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/></svg></span></span></span></a>`;
  }
  async function showProblem(sec, i, btn) {
    const out = sec.querySelector('.gd-prob-out'), was = btn.getAttribute('aria-expanded') === 'true';
    sec.querySelectorAll('[data-prob]').forEach(b => b.setAttribute('aria-expanded', 'false'));
    if (was) { out.hidden = true; return; }
    btn.setAttribute('aria-expanded', 'true'); out.hidden = false;
    const [ic, name, terms] = PROBLEMS[i];
    out.innerHTML = `<p class="gd-prob-load">${mascot('inspect', 46)} กำลังหาคู่มือเรื่อง “${esc(name)}”…</p>`;
    const hits = new Map();
    const res = await Promise.all(terms.map((t, k) => get(listUrl({ q: t, limit: 20 })).then(d => [d, terms.length - k]).catch(() => null)));
    if (btn.getAttribute('aria-expanded') !== 'true') return;
    res.forEach(r => r && (r[0].cats || []).forEach(G => G.items.forEach((x, pos) => { const h = hits.get(x.slug) || { x, n: 0 }; h.n += r[1] * 10 + Math.max(0, 10 - pos) / 10; hits.set(x.slug, h); })));
    const top = [...hits.values()].sort((a, b) => b.n - a.n).slice(0, 6).map(h => h.x);
    out.innerHTML = top.length ? `<div class="gd-prob-h gd-rel-h"><span class="gd-pi sm" aria-hidden="true"><svg viewBox="0 0 40 40">${PROB_IC[i] || ''}</svg></span><span class="gd-rel-ht"><b>${esc(name)}</b><small>คู่มือที่ควรอ่านก่อน · ${toTh(top.length)} เรื่อง</small></span><button type="button" class="gd-prob-more" data-q="${esc(terms[0])}">ดูทั้งหมด ›</button></div><div class="gd-rel-l">${top.map(relRow).join('')}</div>`
      : `<p class="gd-prob-load">${mascot('sad', 46)} ยังไม่มีคู่มือเรื่องนี้ที่เปิดให้อ่าน ลองค้นหาด้วยคำของคุณเองด้านบนได้เลย</p>`;
    lazyCards();
  }

  // ---------- ชั้น "ของฉัน" บนหน้ารวม: แถวเดียว ปัดซ้ายขวา การ์ดย่อ · ทั้งหมดอยู่ที่ /guide?mine=1 ----------
  let mk = 0;
  const mcard = (g, extra = '') => `<a class="gd-mc" href="/guide/${esc(g.slug)}"><span class="gd-mc-img" aria-hidden="true">${scene(g.scene, 'm' + (++mk)) || mascot(g.mood, 56)}</span>
      <span class="gd-mc-b"><small>${g.categoryIcon ? esc(g.categoryIcon) + ' ' : ''}${esc(g.category)}</small><b>${esc(g.title)}</b>${extra}</span></a>`;
  const mprog = slug => { const pc = progOf(slug); return pc >= 3 ? `<span class="gd-mc-p${pc >= 100 ? ' done' : ''}"><i style="width:${Math.min(100, pc)}%"></i></span>` : ''; };
  const qcard = x => `<a class="gd-mc gd-mq" href="/guide/${esc(x.slug)}#${esc(x.id)}"><span class="gd-mq-q">Q</span><span class="gd-mc-b"><small>${x.categoryIcon ? esc(x.categoryIcon) + ' ' : ''}${esc(x.title.length > 40 ? x.title.slice(0, 40) + '…' : x.title)}</small><b>${esc(x.q)}</b></span></a>`;
  // ชั้น "ของฉัน" บนหน้ารวม: ต้อนรับ · ทางลัด · อ่านต่อ (ไม่ซ้ำกับแถว) · ค้นหา/เรียง · ตัวกรอง · การ์ดสีตามหมวด · ดาว/ลบประวัติ
  const CATC = { 'งานและนายจ้าง': '#2F6FB0', 'เงินและหนี้': '#C98410', 'ที่อยู่อาศัย': '#23946B', 'ภัยออนไลน์': '#C0453A', 'ค้าขายและแบรนด์': '#E07F1F', 'สัญญาทั่วไป': '#6B5BB5' };
  const catC = c => CATC[c] || '#8A93A2';
  const MS = { tab: '', q: '', sort: 'new' };
  const I24 = (d, w = 14) => `<svg viewBox="0 0 24 24" width="${w}" height="${w}" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const rcard = (g, o = {}) => { cardData.set(g.slug, g); const pc = o.pc != null ? o.pc : progOf(g.slug); const done = pc >= 100, sv = isSaved(g.slug);
    return `<div class="gd-rc" style="--cc:${catC(g.category)}" data-find="${esc(((g.title || '') + ' ' + (g.category || '')).toLowerCase())}" data-name="${esc(g.title || '')}" data-t="${o.t || g.t || 0}"><a class="gd-rc-a" href="/guide/${esc(g.slug)}" aria-label="${esc(g.title)}"></a><span class="gd-rc-img" aria-hidden="true">${scene(g.scene, 'r' + (++mk)) || mascot(g.mood, 56)}</span>
      <span class="gd-rc-b"><small><i></i>${esc(g.category || '')}</small><b>${esc(g.title)}</b>
      <span class="gd-rc-m">${pc >= 3 ? `<span class="gd-rc-bar${done ? ' done' : ''}"><i style="--w:${Math.min(100, pc)}%"></i></span><em>${done ? 'อ่านจบแล้ว' : `${toTh(pc)}%`}</em>` : `<em class="z">${o.t ? ago(o.t) : 'ยังไม่ได้เริ่มอ่าน'}</em>`}</span>
      <span class="gd-rc-go">${done ? 'อ่านอีกครั้ง' : pc >= 3 ? 'อ่านต่อ' : 'เปิดอ่าน'}${I24('<path d="m9.5 6 6 6-6 6"/>')}</span></span>
      <span class="gd-rc-acts"><button type="button" class="gd-rcstar${sv ? ' on' : ''}" data-rstar="${esc(g.slug)}" aria-pressed="${sv}" aria-label="${sv ? 'เอาออกจากที่บันทึกไว้' : 'บันทึกไว้อ่านทีหลัง'}">${I24('<path d="m12 4 2.4 5 5.4.7-4 3.7 1 5.4-4.8-2.6-4.8 2.6 1-5.4-4-3.7 5.4-.7z"/>', 16)}</button>${o.del ? `<button type="button" class="gd-rcdel" data-rdel="${esc(g.slug)}" aria-label="ลบออกจากประวัติ">${I24('<path d="M6 6l12 12M18 6 6 18"/>', 14)}</button>` : ''}</span></div>`; };
  function shelves(show) {
    if (!show) return '';
    const pa = progAll(), sv = savedList(), qs = qsList();
    const reading = Object.entries(pa).filter(([, v]) => v.p >= 3 && v.p < 100 && v.c).sort((a, b) => b[1].t - a[1].t).map(([, v]) => ({ ...v.c, _t: v.t }));
    const done = Object.entries(pa).filter(([, v]) => v.p >= 100 && v.c).sort((a, b) => b[1].t - a[1].t).map(([, v]) => ({ ...v.c, _t: v.t }));
    const histRaw = histAll().filter(x => x.c);
    if (!sv.length && !qs.length && !reading.length && !histRaw.length && !done.length) return '';
    const cont = reading[0] || (histRaw[0] && progOf(histRaw[0].slug) < 100 ? { ...histRaw[0].c, _t: histRaw[0].t } : null);
    const hist = histRaw.filter(x => !cont || x.slug !== cont.slug);   // ไม่ซ้ำกับการ์ดอ่านต่อ
    const cpc = cont ? progOf(cont.slug) : 0;
    const hero = cont ? `<a class="gd-cont" href="/guide/${esc(cont.slug)}" style="--cc:${catC(cont.category)}"><span class="gd-cont-img" aria-hidden="true">${scene(cont.scene, 'h' + (++mk)) || mascot(cont.mood, 72)}</span>
      <span class="gd-cont-b"><small class="gd-cont-k">อ่านต่อจากครั้งก่อน${cont._t ? ` · ${ago(cont._t)}` : ''}</small><b>${esc(cont.title)}</b><small class="gd-cont-c"><i></i>${esc(cont.category || '')}</small>
      ${cpc >= 3 ? `<span class="gd-cont-p"><span class="gd-rc-bar"><i style="--w:${Math.min(100, cpc)}%"></i></span><em>อ่านแล้ว ${toTh(cpc)}%</em></span>` : ''}
      <span class="gd-cont-go">อ่านต่อ${I24('<path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/>', 16)}</span></span></a>` : '';
    const more = (n, tab) => `<a class="gd-rc gd-rc-more" href="/guide?mine=${tab}"><b>ดูทั้งหมด</b><small>${toTh(n)} รายการ</small></a>`;
    const EMPTY = { all: 'ยังไม่มีเรื่องอื่นในประวัติ', reading: 'ยังไม่มีเรื่องที่อ่านค้าง · เปิดอ่านคู่มือแล้วจะกลับมาต่อได้ที่นี่', saved: 'ยังไม่ได้บันทึกเรื่องไหน · กด ☆ บนการ์ดเพื่อเก็บไว้อ่านทีหลัง', done: 'ยังไม่มีเรื่องที่อ่านจบ · อ่านให้จบสักเรื่อง แล้วจะเห็นที่นี่', qs: '' };
    const panel = (k, items, tab, mk2) => `<div class="gd-mrow" data-mp="${k}" hidden>${items.length ? `<div class="gd-shelf-row gd-rrow" tabindex="0" aria-label="รายการ">${items.slice(0, 12).map(mk2).join('')}${items.length > 12 ? more(items.length, tab) : ''}</div><p class="gd-mrow-e gd-mrow-nf" hidden>${mascot('curious', 36)}<span>ไม่พบเรื่องที่ตรงกับคำค้น</span></p>` : `<p class="gd-mrow-e">${mascot('curious', 36)}<span>${EMPTY[k]}</span></p>`}</div>`;
    const tabs = [['all', 'ทั้งหมด', hist.length], ['reading', 'กำลังอ่าน', reading.length], ['saved', 'บันทึกไว้', sv.length], ['done', 'อ่านจบแล้ว', done.length]].concat(qs.length ? [['qs', 'ข้อที่บันทึก', qs.length]] : []);
    if (!tabs.some(t => t[0] === MS.tab)) MS.tab = hist.length ? 'all' : reading.length ? 'reading' : sv.length ? 'saved' : done.length ? 'done' : 'qs';
    const QA = [['cont', 'อ่านล่าสุด', '<path d="M4 6.5c3-1.5 5.5-1.2 8 .5 2.5-1.7 5-2 8-.5V18c-3-1.4-5.5-1.1-8 .6-2.5-1.7-5-2-8-.6z"/><path d="M12 7v11.5"/>'], ['saved', 'ที่บันทึก', '<path d="M7 4h10a1 1 0 0 1 1 1v15l-6-3.5L6 20V5a1 1 0 0 1 1-1z"/>'], ['find', 'ค้นหา', '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 4.5 4.5"/>'], ['hist', 'ประวัติ', '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>']];
    return `<section class="gd-sec gd-saved gd-mine gd-mine2">
      <div class="gd-m2-h"><div><small class="gd-m2-hi">ยินดีต้อนรับกลับมา</small><h2>ของฉัน</h2></div><a class="gd-mine-all" href="/guide?mine=saved">จัดการ${I24('<path d="m9.5 6 6 6-6 6"/>')}</a></div>
      <nav class="gd-mqa" aria-label="ทางลัด">${QA.map(([k, l, d]) => k === 'saved' ? `<a href="/guide?mine=saved" class="gd-mqa-i"><span>${I24(d, 18)}</span>${l}<b>${toTh(sv.length)}</b></a>` : k === 'hist' ? `<a href="/guide?mine=history" class="gd-mqa-i"><span>${I24(d, 18)}</span>${l}<b>${toTh(histRaw.length)}</b></a>` : `<button type="button" class="gd-mqa-i" data-mqa="${k}"${k === 'cont' && !cont ? ' disabled' : ''}><span>${I24(d, 18)}</span>${l}</button>`).join('')}</nav>
      ${hero}
      <div class="gd-mtool"><label class="gd-mfind"><span class="gd-sr">ค้นหาในของฉัน</span>${I24('<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 4.5 4.5"/>', 16)}<input type="search" placeholder="ค้นหาชื่อเรื่องหรือหมวด" value="${esc(MS.q)}" maxlength="60" autocomplete="off"></label><select class="gd-msort" aria-label="เรียงลำดับ"><option value="new"${MS.sort === 'new' ? ' selected' : ''}>ล่าสุดก่อน</option><option value="old"${MS.sort === 'old' ? ' selected' : ''}>เก่าสุดก่อน</option><option value="az"${MS.sort === 'az' ? ' selected' : ''}>ชื่อ ก–ฮ</option></select></div>
      <div class="gd-mchips" role="tablist" aria-label="กรองรายการของฉัน">${tabs.map(([k, l, n]) => `<button type="button" role="tab" data-mt="${k}" aria-selected="${k === MS.tab}">${l}<b data-mn="${k}" data-all="${toTh(n)}">${toTh(n)}</b></button>`).join('')}</div>
      ${panel('all', hist, 'history', x => rcard(x.c, { t: x.t, del: 1 }))}
      ${panel('reading', reading, 'reading', g => rcard(g, { t: g._t }))}
      ${panel('saved', sv, 'saved', g => rcard(g))}
      ${panel('done', done, 'done', g => rcard(g, { t: g._t }))}
      ${qs.length ? panel('qs', qs, 'qs', qcard) : ''}</section>`;
  }
  // ใช้ตัวกรอง/ค้นหา/เรียง กับชั้นของฉันที่อยู่บนหน้า (เรียกหลังวาดใหม่ทุกครั้ง)
  function mineApply(sec) {
    if (!sec) return;
    sec.querySelectorAll('[data-mt]').forEach(x => x.setAttribute('aria-selected', String(x.dataset.mt === MS.tab)));
    const q = MS.q.trim().toLowerCase();
    sec.querySelectorAll('[data-mp]').forEach(p => {
      p.hidden = p.dataset.mp !== MS.tab;
      const row = p.querySelector('.gd-rrow'); if (!row) return;
      const cards = [...row.querySelectorAll('.gd-rc[data-find], .gd-mq')];
      cards.sort((a, b) => MS.sort === 'az' ? (a.dataset.name || a.textContent).localeCompare(b.dataset.name || b.textContent, 'th') : MS.sort === 'old' ? (+a.dataset.t || 0) - (+b.dataset.t || 0) : (+b.dataset.t || 0) - (+a.dataset.t || 0));
      if (MS.sort !== 'new' || cards.some(c => c.dataset.t)) cards.forEach(c => row.insertBefore(c, row.querySelector('.gd-rc-more')));
      let n = 0; cards.forEach(c => { const ok = !q || (c.dataset.find || c.textContent.toLowerCase()).includes(q); c.hidden = !ok; if (ok) n++; });
      const nb = sec.querySelector(`[data-mn="${p.dataset.mp}"]`); if (nb) nb.textContent = q ? toTh(n) : nb.dataset.all || nb.textContent;
      p.querySelector('.gd-mrow-nf')?.toggleAttribute('hidden', n > 0);
      row.hidden = n === 0;
    });
  }
  document.addEventListener('click', e => {
    const sec = e.target.closest('.gd-mine2'); if (!sec) return;
    const t = e.target.closest('[data-mt]'); if (t) { MS.tab = t.dataset.mt; mineApply(sec); sec.querySelector(`[data-mp="${MS.tab}"] .gd-rrow`)?.scrollTo({ left: 0 }); return; }
    const st = e.target.closest('[data-rstar]'); if (st) { e.preventDefault(); const g = cardData.get(st.dataset.rstar); if (g) { st.classList.add('pop'); toggleSaved(g); } return; }
    const dl = e.target.closest('[data-rdel]'); if (dl) { e.preventDefault(); LS.set('gdHist', JSON.stringify(histAll().filter(x => x.slug !== dl.dataset.rdel))); toast('ลบออกจากประวัติแล้ว'); document.dispatchEvent(new CustomEvent('gd-saved')); return; }
    const qa = e.target.closest('[data-mqa]'); if (qa) {
      if (qa.dataset.mqa === 'cont') sec.querySelector('.gd-cont')?.click();
      else { const i = sec.querySelector('.gd-mfind input'); i.scrollIntoView({ behavior: 'smooth', block: 'center' }); setTimeout(() => i.focus(), 250); }
    }
  });
  document.addEventListener('input', e => { const i = e.target.closest('.gd-mine2 .gd-mfind input'); if (i) { MS.q = i.value; mineApply(i.closest('.gd-mine2')); } });
  document.addEventListener('change', e => { const s2 = e.target.closest('.gd-mine2 .gd-msort'); if (s2) { MS.sort = s2.value; mineApply(s2.closest('.gd-mine2')); } });
  // ---------- หน้าต่างเลือกการเรียงแบบลอย (แทนหน้าต่างระบบของ select · select เดิมยังเก็บค่าและยิง change ตามเดิม) ----------
  const FS_IC = { new: '<path d="M12 5v14M6.5 13.5 12 19l5.5-5.5"/>', old: '<path d="M12 19V5M6.5 10.5 12 5l5.5 5.5"/>', az: '<path d="M4 7h9M4 12h7M4 17h5"/><path d="M17 5v14M14 16l3 3 3-3"/>', upd: '<path d="M20 12a8 8 0 1 1-2.3-5.6M20 4.5v4h-4"/>' };
  let fsOpen = null;
  const fsClose = (focus) => { if (!fsOpen) return; const { pop, btn } = fsOpen; fsOpen = null; btn.setAttribute('aria-expanded', 'false'); pop.classList.add('is-out'); setTimeout(() => pop.remove(), 160); document.removeEventListener('pointerdown', fsOut, true); document.removeEventListener('keydown', fsKey, true); removeEventListener('scroll', fsScroll, true); removeEventListener('resize', fsScroll); if (focus) btn.focus(); };
  const fsOut = e => { if (fsOpen && !fsOpen.pop.contains(e.target) && e.target !== fsOpen.btn) fsClose(); };
  const fsScroll = e => { if (fsOpen && !(e && e.target && fsOpen.pop.contains(e.target))) fsClose(); };
  const fsKey = e => {
    if (!fsOpen) return; const items = [...fsOpen.pop.querySelectorAll('[role="option"]')]; let k = items.indexOf(document.activeElement);
    if (e.key === 'Escape') { e.preventDefault(); fsClose(true); }
    else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); k = e.key === 'ArrowDown' ? (k + 1) % items.length : (k <= 0 ? items.length - 1 : k - 1); items[k].focus(); }
    else if (e.key === 'Home' || e.key === 'End') { e.preventDefault(); items[e.key === 'Home' ? 0 : items.length - 1].focus(); }
    else if (e.key === 'Tab') fsClose();
  };
  function fsOpenFor(sel, btn) {
    if (fsOpen) { const same = fsOpen.btn === btn; fsClose(); if (same) return; }
    const pop = document.createElement('div'); pop.className = 'gd-fs-pop'; pop.setAttribute('role', 'listbox'); pop.setAttribute('aria-label', sel.getAttribute('aria-label') || 'เรียงลำดับ');
    pop.innerHTML = [...sel.options].map(o => `<button type="button" role="option" class="gd-fs-o" data-v="${esc(o.value)}" aria-selected="${o.selected}"><span class="gd-fs-i" aria-hidden="true"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${FS_IC[o.value] || FS_IC.new}</svg></span><span class="gd-fs-l">${esc(o.textContent)}</span><svg class="gd-fs-ck" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 12.5 4 4 8-9"/></svg></button>`).join('');
    document.body.appendChild(pop);
    const r = btn.getBoundingClientRect(), vw = document.documentElement.clientWidth, vh = innerHeight, pw = Math.min(Math.max(r.width, 220), vw - 24);
    pop.style.width = pw + 'px';
    const left = Math.max(12, Math.min(r.right - pw, vw - pw - 12)), ph = pop.offsetHeight, below = vh - r.bottom >= ph + 12 || r.top < ph + 12;
    pop.style.left = left + 'px'; pop.style.top = (below ? r.bottom + 8 : r.top - ph - 8) + 'px';
    pop.style.transformOrigin = `${Math.round(r.right - left - 24)}px ${below ? 'top' : 'bottom'}`;
    pop.addEventListener('click', e => { const o = e.target.closest('[data-v]'); if (!o) return; pop.querySelectorAll('[role="option"]').forEach(x => x.setAttribute('aria-selected', String(x === o))); if (sel.value !== o.dataset.v) { sel.value = o.dataset.v; sel.dispatchEvent(new Event('change', { bubbles: true })); } setTimeout(() => fsClose(true), 90); });
    fsOpen = { pop, btn }; btn.setAttribute('aria-expanded', 'true');
    (pop.querySelector('[aria-selected="true"]') || pop.querySelector('[role="option"]')).focus({ preventScroll: true });
    document.addEventListener('pointerdown', fsOut, true); document.addEventListener('keydown', fsKey, true); addEventListener('scroll', fsScroll, true); addEventListener('resize', fsScroll);
  }
  function fancySelect(sel) {
    if (sel.dataset.fs) return; sel.dataset.fs = '1';
    const wrap = document.createElement('span'); wrap.className = 'gd-fs'; sel.parentNode.insertBefore(wrap, sel); wrap.appendChild(sel);
    sel.tabIndex = -1; sel.setAttribute('aria-hidden', 'true');
    const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'gd-fs-btn'; btn.setAttribute('aria-haspopup', 'listbox'); btn.setAttribute('aria-expanded', 'false');
    const lab = () => btn.setAttribute('aria-label', `${sel.getAttribute('aria-label') || 'เรียงลำดับ'}: ${sel.selectedOptions[0]?.textContent || ''}`); lab(); sel.addEventListener('change', lab);
    btn.addEventListener('click', () => fsOpenFor(sel, btn));
    btn.addEventListener('keydown', e => { if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); fsOpenFor(sel, btn); } });
    wrap.appendChild(btn);
  }
  new MutationObserver(() => { document.querySelectorAll('select.gd-msort:not([data-fs]), .is-mine .gd-mtools select:not([data-fs])').forEach(fancySelect); }).observe(document.body, { childList: true, subtree: true });
  new MutationObserver(() => { const sec = document.querySelector('.gd-mine2:not([data-ap])'); if (sec) { sec.dataset.ap = '1'; mineApply(sec); } }).observe(document.body, { childList: true, subtree: true });

  // ---------- หน้า "ของฉัน" (/guide?mine=saved|qs|reading|done) ----------
  // ประวัติแบ่งตามวัน: วันนี้ / เมื่อวาน / ก่อนหน้านี้
  function histGroups(list) {
    const d0 = new Date(); d0.setHours(0, 0, 0, 0); const t0 = d0.getTime(), t1 = t0 - 864e5;
    const G = [['วันนี้', x => x._t >= t0], ['เมื่อวาน', x => x._t >= t1 && x._t < t0], ['ก่อนหน้านี้', x => x._t < t1]];
    return G.map(([h, f]) => { const xs = list.filter(f); return xs.length ? `<h3 class="gd-hday">${h}<span>${toTh(xs.length)} เรื่อง</span></h3><div class="gd-grid">${xs.map(x => lcard({ ...x, _snap: 1 }).replace(/<span class="gd-lc-upd">[^<]*<\/span>/, '').replace('<span class="gd-lc-go">อ่านคู่มือ →</span>', `<span class="gd-lc-go">อ่านต่อ →</span><span class="gd-lc-ago">🕘 ${ago(x._t)}</span>`)).join('')}</div>` : ''; }).join('');
  }
  async function viewMine(tab) {
    document.title = 'ของฉัน · เรียนรู้ · Vellum';
    $main.classList.add('is-list', 'is-mine');
    document.querySelectorAll('.gd-subnav a').forEach(a => { if (/mine=/.test(a.getAttribute('href') || '')) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    const MI = { history: '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>', saved: '<path d="m12 4 2.4 5 5.4.7-4 3.7 1 5.4-4.8-2.6-4.8 2.6 1-5.4-4-3.7 5.4-.7z"/>', qs: '<path d="M9 4h6l-1 5 3 3H7l3-3zM12 12v8"/>', reading: '<path d="M4 6.5c3-1.5 5.5-1.2 8 .5 2.5-1.7 5-2 8-.5V18c-3-1.4-5.5-1.1-8 .6-2.5-1.7-5-2-8-.6z"/><path d="M12 7v11.5"/>', done: '<circle cx="12" cy="12" r="8.5"/><path d="m8.2 12.3 2.6 2.5 5-5.2"/>' };
    const mic = k => `<svg class="gd-mti" viewBox="0 0 24 24" aria-hidden="true">${MI[k]}</svg>`;
    const T = [['history', 'ประวัติการอ่าน'], ['saved', 'เรื่องที่บันทึก'], ['qs', 'ข้อที่บันทึก'], ['reading', 'อ่านค้างไว้'], ['done', 'อ่านจบแล้ว']];
    if (!T.some(t => t[0] === tab)) tab = 'saved';
    let q = '', sort = 'new';
    const data = () => {
      const pa = progAll();
      return {
        history: histAll().filter(x => x.c).map(x => ({ ...x.c, _t: x.t })),
        saved: savedList(), qs: qsList(),
        reading: Object.entries(pa).filter(([, v]) => v.p >= 3 && v.p < 100 && v.c).sort((a, b) => b[1].t - a[1].t).map(([, v]) => v.c),
        done: Object.entries(pa).filter(([, v]) => v.p >= 100 && v.c).sort((a, b) => b[1].t - a[1].t).map(([, v]) => v.c),
      };
    };
    $main.innerHTML = `<div class="gd-crumb"><a href="/guide">เรียนรู้</a> › ของฉัน</div>
      <h1 class="gd-mine-h">${mascot('happy', 64)}<span>ของฉัน<small data-acct>${acct ? '☁️ ซิงก์เรื่องที่อ่านจบกับบัญชีแล้ว · ตรงกันทุกเครื่อง' : 'เก็บไว้ในเครื่องนี้ · ล็อกอินเพื่อซิงก์เรื่องที่อ่านจบทุกเครื่อง'}</small></span></h1>
      <div class="gd-mstats"></div>
      <nav class="gd-mtabs" role="tablist"></nav>
      <div class="gd-mtools"><label class="gd-search"><span class="gd-sr">ค้นหาในของฉัน</span><svg class="gd-mts-ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 4.5 4.5"/></svg><input type="search" placeholder="ค้นหาในของที่บันทึกไว้" maxlength="80"></label>
        <select aria-label="เรียงลำดับ"><option value="new">บันทึกล่าสุดก่อน</option><option value="old">บันทึกเก่าสุดก่อน</option><option value="upd">มีอัปเดตก่อน</option></select></div>
      <div class="gd-mres"></div><button type="button" class="gd-hclr" hidden>ล้างประวัติการอ่าน</button>
      <p class="gd-mine-lib">ตัวบทมาตราที่บันทึกในคลังกฎหมาย → <a href="/library?saved=1">เปิดคลังกฎหมาย ของฉัน</a></p>`;
    const $clr = $main.querySelector('.gd-hclr'); $clr.addEventListener('click', () => { LS.set('gdHist', '[]'); toast('ล้างประวัติการอ่านแล้ว'); paint(); });
    const $tabs = $main.querySelector('.gd-mtabs'), $res = $main.querySelector('.gd-mres'), $q = $main.querySelector('.gd-mtools input'), $sort = $main.querySelector('.gd-mtools select');
    const match = (x) => !q || (x.title + ' ' + (x.q || '') + ' ' + (x.a || '') + ' ' + (x.cardText || '') + ' ' + x.category).toLowerCase().replace(/\*\*/g, '').includes(q);
    // ---------- แรงก์ + ความสำเร็จ (คำนวณจากข้อมูลการอ่านจริงในเครื่องทุกครั้ง · ไม่เก็บซ้ำ) ----------
    const RANKS = [[0, 'เริ่มอ่านเรื่องแรกกัน', 'sprout', 'จุดเริ่มต้นของการเรียนรู้'], [1, 'มือใหม่ไฟแรง', 'bronze', 'อ่านคู่มือจบเรื่องแรกแล้ว'], [5, 'เริ่มคล่องแล้ว', 'silver', 'เริ่มเข้าใจสิทธิของตัวเองมากขึ้น'], [20, 'นักอ่านตัวยง', 'gold', 'อ่านอย่างต่อเนื่องหลายเรื่อง'], [50, 'ผู้รู้กฎหมายประจำบ้าน', 'trophy', 'คนที่ครอบครัวมาถามเรื่องกฎหมาย']];
    const rankOf = n => { const li = RANKS.reduce((a2, x, k) => n >= x[0] ? k : a2, 0), nx = RANKS[li + 1]; return { li, r: RANKS[li], nx, pc: nx ? Math.round((n - RANKS[li][0]) / (nx[0] - RANKS[li][0]) * 100) : 100 }; };
    let mdK = 0;
    const medalSvg = (tier, locked) => {
      const u = 'md' + (++mdK), MC = { sprout: ['#B9E6C9', '#4FB37A', '#2E8A57'], bronze: ['#F6C79A', '#D9894A', '#A65A24'], silver: ['#FFFFFF', '#C3CCD6', '#8B97A5'], gold: ['#FFE7A3', '#F5BE3C', '#C98A0F'], trophy: ['#FFE7A3', '#F5BE3C', '#C98A0F'] }[tier];
      const g = `<defs><linearGradient id="${u}a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${MC[0]}"/><stop offset=".5" stop-color="${MC[1]}"/><stop offset="1" stop-color="${MC[2]}"/></linearGradient><linearGradient id="${u}r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F4A6E"/><stop offset="1" stop-color="#172A43"/></linearGradient></defs>`;
      const body = tier === 'sprout' ? `<ellipse cx="32" cy="57" rx="14" ry="3" fill="rgba(120,70,20,.15)"/><path d="M32 54V30" stroke="#2E8A57" stroke-width="3.5" stroke-linecap="round"/><path d="M32 34c-10 0-15-6-15-14 9 0 15 5 15 14zM32 30c0-10 6-16 16-16 0 10-6 16-16 16z" fill="url(#${u}a)"/>`
        : tier === 'trophy' ? `<ellipse cx="32" cy="58" rx="15" ry="2.8" fill="rgba(120,70,20,.16)"/><path d="M18 12h28v10c0 10-6 17-14 17s-14-7-14-17z" fill="url(#${u}a)"/><path d="M18 15h-6c0 8 4 12 9 12M46 15h6c0 8-4 12-9 12" fill="none" stroke="${MC[2]}" stroke-width="3" stroke-linecap="round"/><path d="M28 38h8l2 9H26z" fill="url(#${u}a)"/><rect x="21" y="47" width="22" height="7" rx="2.5" fill="url(#${u}r)"/><path d="M32 17l2 4.2 4.6.6-3.3 3.2.8 4.6-4.1-2.2-4.1 2.2.8-4.6-3.3-3.2 4.6-.6z" fill="#fff" fill-opacity=".9"/><path d="M22 16v6c0 4 1.5 7 4 9" stroke="#fff" stroke-opacity=".55" stroke-width="2" stroke-linecap="round" fill="none"/>`
        : `<path d="M20 4h9l5 16h-9zM44 4h-9l-5 16h9z" fill="url(#${u}r)"/><path d="M27 4h3l4 14h-3z" fill="#F79324"/><ellipse cx="32" cy="59" rx="13" ry="2.6" fill="rgba(120,70,20,.16)"/><circle cx="32" cy="38" r="17" fill="url(#${u}a)"/><circle cx="32" cy="38" r="12.5" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.6"/><path d="M32 30.5l2.3 4.7 5.1.7-3.7 3.6.9 5.1-4.6-2.4-4.6 2.4.9-5.1-3.7-3.6 5.1-.7z" fill="#fff" fill-opacity=".9"/><path d="M20 31a14 14 0 0 1 9-8" stroke="#fff" stroke-opacity=".6" stroke-width="2" stroke-linecap="round" fill="none"/>`;
      return `<svg viewBox="0 0 64 64"${locked ? ' class="is-locked"' : ''}>${g}${body}</svg>`;
    };
    const dayKey = t => { const x = new Date(t); return x.getFullYear() * 10000 + (x.getMonth() + 1) * 100 + x.getDate(); };
    const bestStreak = ts => { const days = [...new Set(ts.filter(Boolean).map(t => { const x = new Date(t); x.setHours(0, 0, 0, 0); return x.getTime(); }))].sort((a2, b2) => a2 - b2); let best = 0, run = 0, prev = 0; days.forEach(dd => { run = prev && Math.round((dd - prev) / 864e5) === 1 ? run + 1 : 1; best = Math.max(best, run); prev = dd; }); return best; };
    const achievements = d => {
      const cats = new Set(d.done.map(x => x.category)).size, streak = bestStreak(histAll().map(x => x.t)), days = new Set(histAll().map(x => x.t && dayKey(x.t)).filter(Boolean)).size;
      return [
        ['first', 'เรื่องแรกสำเร็จ', 'อ่านคู่มือจนจบ 1 เรื่อง', d.done.length, 1, '<path d="M6 12.5 10 16.5 18 8"/>'],
        ['explore', 'นักสำรวจหลายหมวด', 'อ่านจบใน 3 หมวดที่ต่างกัน', cats, 3, '<circle cx="12" cy="12" r="8.5"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>'],
        ['ten', 'อ่านจบ 10 เรื่อง', 'อ่านคู่มือจนจบรวม 10 เรื่อง', d.done.length, 10, '<path d="M5 5.5c2.6-1.2 4.8-1 7 .4 2.2-1.4 4.4-1.6 7-.4V18c-2.6-1.1-4.8-.9-7 .5-2.2-1.4-4.4-1.6-7-.5z"/><path d="M12 6v12.5"/>'],
        ['habit', 'อ่านต่อเนื่อง 3 วัน', 'เปิดอ่านคู่มือ 3 วันติดกัน', streak, 3, '<path d="M12 3.5c1 3.2 4.5 4.8 4.5 9a4.5 4.5 0 0 1-9 0c0-2 .9-3.2 2-4.2.3 1.6 1 2.4 2 2.7-.6-2.6-.2-5 .5-7.5z"/>'],
        ['week', 'กลับมาอ่าน 7 วัน', 'เปิดอ่านคู่มือรวม 7 วันที่ต่างกัน', days, 7, '<rect x="4" y="5.5" width="16" height="14" rx="3"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4M9 14.5l2 2 4-4"/>'],
        ['shelf', 'นักสะสมคู่มือ', 'บันทึกคู่มือไว้ 5 เรื่อง', d.saved.length, 5, '<path d="m12 4 2.4 5 5.4.7-4 3.7 1 5.4-4.8-2.6-4.8 2.6 1-5.4-4-3.7 5.4-.7z"/>'],
        ['notes', 'จดข้อสำคัญ', 'บันทึกคำถามที่ตรงกับเรื่องของคุณ 3 ข้อ', d.qs.length, 3, '<path d="M7 4h10a1 1 0 0 1 1 1v15l-6-3.5L6 20V5a1 1 0 0 1 1-1z"/>'],
      ].map(([id, t, req, v, goal, ic]) => ({ id, t, req, v: Math.min(v, goal), goal, ok: v >= goal, ic }));
    };
    const stats = d => {
      const cats = {}; d.done.forEach(x => { cats[x.category] = (cats[x.category] || 0) + 1; });
      const top = Object.entries(cats).sort((a2, b2) => b2[1] - a2[1]);
      const n = d.done.length, { li, r, nx, pc } = rankOf(n), [, bt, tier] = r;
      const SI = { done: '<circle cx="12" cy="12" r="8.5"/><path d="m8.2 12.3 2.6 2.5 5-5.2"/>', cat: '<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/>', qs: '<path d="M7 4h10a1 1 0 0 1 1 1v15l-6-3.5L6 20V5a1 1 0 0 1 1-1z"/>' };
      const kc = (k, v, l) => `<div class="gd-ms-k is-${k}"><span class="gd-ms-i" aria-hidden="true"><svg viewBox="0 0 24 24">${SI[k]}</svg></span><b>${toTh(v)}</b><small>${l}</small></div>`;
      const ach = achievements(d), got = ach.filter(x => x.ok).length;
      return `<div class="gd-ms-row">${kc('done', n, 'เรื่องที่อ่านจบ')}${kc('cat', top.length, 'หมวดที่อ่าน')}${kc('qs', d.qs.length, 'ข้อที่บันทึก')}</div>
        <button type="button" class="gd-ms-b is-${tier}" data-rank aria-haspopup="dialog" aria-label="ระดับ ${bt} · ดูรายละเอียดระดับและความสำเร็จ"><span class="gd-ms-medal" aria-hidden="true">${medalSvg(tier)}</span><span class="gd-ms-bt"><small class="gd-ms-lv">ระดับ ${toTh(li + 1)} จาก ${toTh(RANKS.length)}</small><b>${bt}</b><span class="gd-ms-bar" aria-hidden="true"><i style="--w:${pc}%"></i></span><small>${nx ? `อ่านจบอีก <b>${toTh(nx[0] - n)}</b> เรื่อง เพื่อเป็น “${nx[1]}”` : 'สุดยอด! ครบทุกระดับแล้ว'}</small><small class="gd-ms-ach"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="14" r="6"/><path d="M9 3.5h6l-1.5 5h-3z"/></svg>ความสำเร็จ ${toTh(got)}/${toTh(ach.length)}</small></span><span class="gd-ms-go" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m9.5 6 6 6-6 6"/></svg></span></button>
        ${top.length ? `<div class="gd-ms-c">${top.slice(0, 6).map(([c, k]) => `<span>${esc(c)} <b>${toTh(k)}</b></span>`).join('')}</div>` : ''}`;
    };
    const rankSheet = (btn, celebrate) => {
      const d = data(), n = d.done.length, { li, r, nx, pc } = rankOf(n), ach = achievements(d);
      lastFocus = btn; removeSheet(); lastFocus = btn;
      const bg = document.createElement('div'); bg.className = 'gd-sheet-bg rk-bg';
      bg.innerHTML = `<div class="gd-sheet rk" role="dialog" aria-modal="true" aria-labelledby="rk-t"><div class="gd-grab" aria-hidden="true"></div>
        <button class="gd-x rk-x" type="button" aria-label="ปิด">✕</button>
        <div class="rk-hero is-${r[2]}">${celebrate ? '<p class="rk-cong">ยินดีด้วย! เลื่อนระดับแล้ว</p>' : ''}<span class="rk-mwrap" aria-hidden="true"><i class="rk-glow"></i><span class="rk-medal${celebrate ? ' is-new' : ''}">${medalSvg(r[2])}</span>${celebrate ? '<i class="rk-spark s1"></i><i class="rk-spark s2"></i><i class="rk-spark s3"></i>' : ''}</span><small>ระดับ ${toTh(li + 1)} จาก ${toTh(RANKS.length)}</small><h2 id="rk-t">${r[1]}</h2><p>${r[3]}</p>
          <div class="rk-prog"><div class="rk-pl"><span>ความคืบหน้า</span><b>${toTh(pc)}%</b></div><div class="rk-bar"><i style="--w:${pc}%"></i></div><p class="rk-req">${nx ? `อ่านคู่มือให้จบอีก <b>${toTh(nx[0] - n)} เรื่อง</b> เพื่อปลดล็อก “${nx[1]}”` : 'คุณปลดล็อกครบทุกระดับแล้ว'}</p></div>
          <div class="rk-nums"><div><b>${toTh(n)}</b><small>เรื่องที่อ่านจบ</small></div><div><b>${nx ? toTh(nx[0] - n) : '—'}</b><small>${nx ? 'เรื่องถึงระดับถัดไป' : 'ครบทุกระดับแล้ว'}</small></div></div>
          ${nx ? `<div class="rk-next"><span class="rk-nm" aria-hidden="true">${medalSvg(nx[2], true)}</span><p><small>ระดับถัดไป</small><b>${nx[1]}</b><span>อ่านจบครบ ${toTh(nx[0])} เรื่อง</span></p></div>` : ''}</div>
        <h3 class="rk-h">ระดับทั้งหมด</h3>
        <ol class="rk-list">${RANKS.map((x, k) => { const ok = n >= x[0]; return `<li class="${ok ? 'is-ok' : 'is-lock'}${k === li ? ' is-cur' : ''}"><span class="rk-lm" aria-hidden="true">${medalSvg(x[2], !ok)}${ok ? '' : '<i class="rk-lock"><svg viewBox="0 0 24 24"><rect x="5.5" y="10.5" width="13" height="9.5" rx="2.5"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/></svg></i>'}</span><p><b>${x[1]}</b><small>${x[0] ? `อ่านจบ ${toTh(x[0])} เรื่อง` : 'เริ่มต้น'}${!ok ? ` · เหลืออีก ${toTh(x[0] - n)} เรื่อง` : ''}</small></p><span class="rk-st">${k === li ? 'ระดับปัจจุบัน' : ok ? '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6.5 12.5 3.5 3.5 7.5-8"/></svg>สำเร็จ' : 'ล็อกอยู่'}</span></li>`; }).join('')}</ol>
        <h3 class="rk-h">ความสำเร็จ <span>${toTh(ach.filter(x => x.ok).length)}/${toTh(ach.length)}</span></h3>
        <ul class="rk-ach">${ach.map(x => `<li class="${x.ok ? 'is-ok' : x.v > 0 ? 'is-prog' : 'is-lock'}"><span class="rk-ai" aria-hidden="true"><svg viewBox="0 0 24 24">${x.ic}</svg></span><p><b>${toTh(x.t)}</b><small>${toTh(x.req)}</small>${x.ok ? '<span class="rk-done">สำเร็จแล้ว</span>' : `<span class="rk-ab"><i style="--w:${Math.round(x.v / x.goal * 100)}%"></i></span><span class="rk-left">${x.v > 0 ? `เหลืออีก ${toTh(x.goal - x.v)}` : 'ยังไม่เริ่ม'}</span>`}</p><em>${x.ok ? '<svg viewBox="0 0 24 24" aria-label="สำเร็จแล้ว"><path d="m6.5 12.5 3.5 3.5 7.5-8"/></svg>' : `${toTh(x.v)}/${toTh(x.goal)}`}</em></li>`).join('')}</ul>
        <p class="rk-note">นับจากการอ่านในเครื่องนี้เท่านั้น · ไม่มีการจัดอันดับเทียบกับคนอื่น</p></div>`;
      bg.addEventListener('click', e => { if (e.target === bg || e.target.closest('.gd-x')) closeSheet(); });
      document.body.appendChild(bg); document.addEventListener('keydown', onKey); bg.querySelector('.gd-x').focus();
    };
    const $stats = $main.querySelector('.gd-mstats');
    $stats.addEventListener('click', e => { const b = e.target.closest('[data-rank]'); if (b) rankSheet(b); });
    const paint = () => {
      const d = data();
      $stats.innerHTML = stats(d);
      { const li = rankOf(d.done.length).li, seen = LS.get('gdRankSeen'); if (seen == null) LS.set('gdRankSeen', String(li)); else if (li > +seen) { LS.set('gdRankSeen', String(li)); setTimeout(() => rankSheet($stats.querySelector('[data-rank]'), true), 400); } else if (li < +seen) LS.set('gdRankSeen', String(li)); }
      $tabs.innerHTML = T.map(([k, l]) => `<button type="button" role="tab" aria-selected="${k === tab}" data-t="${k}">${mic(k)}${l}<b>${toTh(d[k].length)}</b></button>`).join('');
      $sort.hidden = tab !== 'saved';
      $clr.hidden = tab !== 'history' || !d.history.length;
      let list = d[tab].filter(match);
      if (tab === 'saved') {
        if (sort === 'old') list = [...list].reverse();
        if (sort === 'upd') list = [...list].sort((a, b) => ((b.updated > (b.seenUpd || '')) - (a.updated > (a.seenUpd || ''))));
      }
      const EM = { history: ['ยังไม่มีประวัติการอ่าน', 'เปิดอ่านคู่มือสักเรื่อง แล้วจะกลับมาเจอได้ที่นี่'], saved: ['ชั้นหนังสือของคุณยังว่างอยู่', 'เริ่มบันทึกคู่มือที่สนใจ เพื่อกลับมาอ่านได้ทุกเมื่อ', 'กด ☆ บนการ์ดหรือในหน้าคู่มือเพื่อบันทึก'], qs: ['ยังไม่มีข้อที่บันทึก', 'เก็บคำถามที่ตรงกับเรื่องของคุณไว้ทีละข้อ', 'กด ☆ ข้างคำถามในหน้าคู่มือ'], reading: ['ยังไม่มีเรื่องที่อ่านค้าง', 'เรื่องที่เปิดอ่านแล้วยังไม่จบ จะมารออยู่ตรงนี้'], done: ['ยังไม่มีเรื่องที่อ่านจบ', 'อ่านคู่มือจนจบสักเรื่อง เพื่อเริ่มสะสมระดับ'] }[tab];
      const [et, ed, eh] = q ? ['ไม่พบในของที่บันทึกไว้', `ลองคำอื่นแทน “${esc($q.value.trim())}” หรือดูคู่มือทั้งหมด`] : EM;
      $res.innerHTML = !list.length ? `<div class="gd-mempty"><span class="gd-me-art" aria-hidden="true"><i></i>${mascot(q ? 'curious' : 'sleep', 96)}</span><h2>${et}</h2><p>${ed}</p>${eh ? `<small>${eh}</small>` : ''}<a class="gd-me-cta" href="/guide">ไปค้นหาคู่มือ<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/></svg></a></div>`
        : tab === 'qs' ? `<div class="gd-qs-list">${list.map(qItem).join('')}</div>`
        : tab === 'history' ? histGroups(list)
        : `<div class="gd-grid">${list.map(x => lcard({ ...x, _snap: 1 })).join('')}</div>`;
      lazyCards();
    };
    $tabs.addEventListener('click', e => { const b = e.target.closest('[data-t]'); if (!b) return; tab = b.dataset.t; history.replaceState(null, '', '/guide?mine=' + tab); paint(); });
    let tq = 0; $q.addEventListener('input', () => { clearTimeout(tq); tq = setTimeout(() => { q = $q.value.trim().toLowerCase(); paint(); }, 200); });
    $sort.addEventListener('change', () => { sort = $sort.value; paint(); });
    $res.addEventListener('click', e => {
      const law = e.target.closest('button.gd-law'); if (law) { openCite(law); return; }
      const un = e.target.closest('[data-unq]'); if (un) { LS.set('gdQs', JSON.stringify(qsList().filter(x => qKey(x.slug, x.id) !== un.dataset.unq))); toast('เอาข้อนี้ออกแล้ว'); paint(); }
    });
    document.addEventListener('gd-saved', () => { if ($res.isConnected) paint(); });
    paint();
  }

  // ---------- 📌 บันทึกทีละข้อ (localStorage gdQs) · รวมไว้ที่หน้ารวม "ข้อที่บันทึกไว้" ----------
  const qsList = () => { try { const a = JSON.parse(LS.get('gdQs') || '[]'); return Array.isArray(a) ? a : []; } catch { return []; } };
  const qKey = (slug, id) => slug + '#' + id;
  function qStars(g) {
    const flat = g.sections.flatMap(s => s.items.map(it => ({ it, sec: s.title })));
    $main.querySelectorAll('.gd-item[id^="q"]').forEach((el, k) => {
      const d = flat[k]; if (!d) return;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'gd-qstar';
      const paint = () => { const on = qsList().some(x => qKey(x.slug, x.id) === qKey(g.slug, el.id)); b.classList.toggle('on', on); b.textContent = on ? '★' : '☆'; b.setAttribute('aria-pressed', String(on)); b.setAttribute('aria-label', on ? 'เอาข้อนี้ออกจากที่บันทึกไว้' : 'บันทึกข้อนี้'); b.title = on ? 'บันทึกข้อนี้ไว้แล้ว' : 'บันทึกข้อนี้'; };
      b.addEventListener('click', () => {
        let a = qsList(); const k2 = qKey(g.slug, el.id), on = a.some(x => qKey(x.slug, x.id) === k2);
        if (on) a = a.filter(x => qKey(x.slug, x.id) !== k2);
        else a.unshift({ slug: g.slug, id: el.id, title: g.title, category: g.category, categoryIcon: g.categoryIcon, sec: d.sec, q: d.it.q, a: d.it.a, cite: d.it.cite, t: Date.now() });
        LS.set('gdQs', JSON.stringify(a.slice(0, 120))); paint();
        toast(on ? 'เอาข้อนี้ออกแล้ว' : '📌 บันทึกข้อนี้แล้ว · ดูรวมได้ที่หน้ารวม "ข้อที่บันทึกไว้"');
      });
      el.appendChild(b); paint();
    });
  }
  const qItem = x => `<article class="gd-qs-i" data-k="${esc(qKey(x.slug, x.id))}">
        <div class="gd-qs-from"><a href="/guide/${esc(x.slug)}#${esc(x.id)}">${x.categoryIcon ? esc(x.categoryIcon) + ' ' : ''}${esc(x.title.length > 60 ? x.title.slice(0, 60) + '…' : x.title)}</a></div>
        <p class="gd-q">${esc(x.q)}</p><p class="gd-a">${ansHtml(x.q, x.a)}</p>
        <div class="gd-qs-row">${(x.cite || []).map(citeBtn).join('')}<a class="gd-qs-go" href="/guide/${esc(x.slug)}#${esc(x.id)}">อ่านในเรื่อง ›</a></div>
        <button type="button" class="gd-qstar on" data-unq="${esc(qKey(x.slug, x.id))}" aria-label="เอาข้อนี้ออก" title="เอาข้อนี้ออก">★</button></article>`;
  function qsSection(show) {
    const a = show ? qsList() : [];
    if (!a.length) return '';
    const one = qItem;
    return `<section class="gd-sec gd-qs"><h2><span class="gd-ic" aria-hidden="true">📌</span>ข้อที่บันทึกไว้<span class="gd-sec-n">${toTh(a.length)} ข้อ</span></h2>
      <p class="gd-sec-d">คำตอบจากหลายเรื่องรวมไว้ที่เดียว · กด ☆ ข้างคำถามในหน้าคู่มือเพื่อเพิ่ม</p>
      <div class="gd-qs-list">${a.slice(0, 4).map(one).join('')}</div>
      ${a.length > 4 ? `<button type="button" class="gd-more gd-qs-all"><span>ดูทั้งหมด ${toTh(a.length)} ข้อ</span></button><template>${a.slice(4).map(one).join('')}</template>` : ''}</section>`;
  }

  // ---------- ⚡ โหมดรีบ: ซ่อนการ์ตูนและคำอธิบาย เหลือสรุป คำถาม ใจความตัวหนา และจุดระวัง (จำไว้ในเครื่อง) ----------
  function rushMode() {
    const meta = $main.querySelector('.gd-meta'); if (!meta) return;
    $main.querySelectorAll('.gd-a').forEach(a => {
      const marks = [...a.querySelectorAll('.gd-hl')].map(m => m.textContent.trim()).filter(Boolean);
      if (!marks.length) return;
      const r = document.createElement('p'); r.className = 'gd-a gd-a-rush';
      const vd = a.querySelector('.gd-vd');
      r.innerHTML = (vd ? vd.outerHTML : '') + marks.map(t => `<b>${esc(t)}</b>`).join('<span aria-hidden="true"> · </span>');
      a.classList.add('gd-a-full'); a.after(r);
    });
    const b = document.createElement('button'); b.type = 'button'; b.className = 'gd-rush';
    const apply = on => { $main.classList.toggle('gd-rushing', on); b.setAttribute('aria-pressed', String(on)); b.textContent = on ? '⚡ ดูแบบเต็ม' : '⚡ อ่าน 1 นาที'; b.title = on ? 'ปิดโหมดรีบ แสดงเนื้อหาเต็ม' : 'โหมดรีบ: เหลือสรุป คำถาม และใจความสำคัญ'; };
    b.addEventListener('click', () => { const on = !$main.classList.contains('gd-rushing'); LS.set('gdRush', on ? '1' : ''); apply(on); window.scrollTo({ top: 0, behavior: 'smooth' }); });
    const acts = meta.querySelector('.gd-acts'); acts ? acts.insertBefore(b, acts.querySelector('.gd-howto')) : meta.appendChild(b); apply(LS.get('gdRush') === '1');
  }

  // ---------- ติดตั้งเป็นแอป + อ่านเรื่องที่เคยเปิดได้ตอนไม่มีเน็ต ----------
  if ('serviceWorker' in navigator && location.protocol === 'https:') {
    addEventListener('load', () => { navigator.serviceWorker.register('/guide-sw.js', { scope: '/guide' }).catch(() => {}); });
  }

  function toggleSaved(g) {
    let a = savedList(); const on = a.some(x => x.slug === g.slug);
    if (on) a = a.filter(x => x.slug !== g.slug);
    else a.unshift({ slug: g.slug, title: g.title, category: g.category, categoryIcon: g.categoryIcon, scene: g.scene, mood: g.mood, cardText: g.cardText, intro: g.intro, minutes: g.minutes, updated: g.updated, seenUpd: g.updated || '', reviewed: g.reviewed, t: Date.now() });
    LS.set('gdSaved', JSON.stringify(a.slice(0, 60)));
    toast(on ? 'เอาออกจากที่บันทึกไว้แล้ว' : '⭐ เก็บไว้แล้ว · ดูได้ที่หน้ารวม หมวด "ที่บันทึกไว้"');
    document.dispatchEvent(new CustomEvent('gd-saved'));
    return !on;
  }
  // ดาวบนการ์ด (หน้ารวม/อ่านต่อ): กดแล้วไม่เปิดเรื่อง
  document.addEventListener('click', e => {
    const b = e.target.closest('.gd-lcstar'); if (!b) return;
    e.preventDefault(); e.stopPropagation();
    const g = cardData.get(b.dataset.star); if (g) toggleSaved(g);
  }, true);
  document.addEventListener('gd-saved', () => {
    document.querySelectorAll('.gd-lcstar').forEach(b => { const on = isSaved(b.dataset.star); b.classList.toggle('on', on); b.textContent = on ? '★' : '☆'; b.setAttribute('aria-pressed', String(on)); b.setAttribute('aria-label', on ? 'เอาออกจากที่บันทึกไว้' : 'เก็บไว้อ่านทีหลัง'); });
  });

  // ---------- ชวนตรวจเอกสารให้ตรงเรื่องที่อ่าน (ท้ายเรื่อง + โผล่ครั้งเดียวตอนอ่านได้ครึ่งเรื่อง) ----------
  const CTA = {
    'งานและนายจ้าง': ['📄', 'มีสัญญาจ้าง หนังสือเลิกจ้าง หรือสลิปเงินเดือนอยู่ในมือไหม?', 'ตรวจเอกสารงานของฉัน'],
    'ที่อยู่อาศัย': ['🏠', 'กำลังจะเซ็นสัญญาเช่า หรือมีสัญญาซื้อขายบ้าน/คอนโด?', 'ตรวจสัญญาบ้านของฉัน'],
    'เงินและหนี้': ['💳', 'มีสัญญากู้ หนังสือค้ำประกัน หรือจดหมายทวงหนี้?', 'ตรวจเอกสารหนี้ของฉัน'],
    'ภัยออนไลน์': ['🚨', 'มีแชต ลิงก์ หรือเอกสารที่ส่งมาแล้วไม่แน่ใจว่าหลอกไหม?', 'ตรวจเอกสารที่น่าสงสัย'],
    'ค้าขายและแบรนด์': ['🏪', 'มีสัญญากับคู่ค้า สัญญาแฟรนไชส์ หรือเงื่อนไขแพลตฟอร์ม?', 'ตรวจสัญญาร้านของฉัน'],
    'สัญญาทั่วไป': ['📝', 'มีสัญญาที่ต้องเซ็นเร็วๆ นี้ไหม?', 'ตรวจสัญญาของฉัน'],
  };
  const ctaHref = g => `${g.cta?.href || '/'}${(g.cta?.href || '/').includes('?') ? '&' : '?'}from=guide&g=${encodeURIComponent(g.slug)}`;
  function ctaHtml(g) {
    const c = CTA[g.category] || CTA['สัญญาทั่วไป'];
    return `<div class="gd-cta gd-cta2"><span class="gd-cta-m" aria-hidden="true">${mascot('point+smile+clip+bob', 84) || mascot('happy', 84)}</span><div>
      <p class="gd-cta-k">${c[0]} ${esc(c[1])}</p><p>${esc(g.cta.text)}</p>
      <a href="${esc(ctaHref(g))}">${esc(c[2])} →</a><small>อัปโหลดแล้ว Vellum ไฮไลต์ข้อที่ควรระวังให้ · สมัครฟรี</small></div></div>`;
  }
  let ctaOff = null;
  function ctaMid(g) {
    ctaOff?.();
    if (!g.cta) return;
    let shown = false; try { shown = sessionStorage.getItem('gdCtaMid') === '1'; } catch {}
    if (shown) return;
    const body = document.getElementById('gd-body'); if (!body) return;
    const c = CTA[g.category] || CTA['สัญญาทั่วไป'];
    const el = document.createElement('div'); el.className = 'gd-ctamid'; el.setAttribute('role', 'complementary');
    el.innerHTML = `<span aria-hidden="true">${mascot('wave', 44)}</span><p><b>${c[0]} ${esc(c[1])}</b><small>ให้ Vellum ช่วยดูเอกสารจริงของคุณ</small></p><a href="${esc(ctaHref(g))}">${esc(c[2])}</a><button type="button" aria-label="ปิด">✕</button>`;
    const kill = () => { removeEventListener('scroll', on); el.classList.remove('on'); setTimeout(() => el.remove(), 300); ctaOff = null; };
    el.querySelector('button').onclick = () => { try { sessionStorage.setItem('gdCtaMid', '1'); } catch {} kill(); };
    el.querySelector('a').onclick = () => { try { sessionStorage.setItem('gdCtaMid', '1'); } catch {} };
    document.body.appendChild(el);
    let raf = 0;
    const check = () => {
      raf = 0;
      const r = body.getBoundingClientRect(), p = -r.top / Math.max(1, r.height - innerHeight * 0.6);
      if (p > 0.45 && p < 0.9 && !el.classList.contains('on')) { el.classList.add('on'); try { sessionStorage.setItem('gdCtaMid', '1'); } catch {} setTimeout(() => el.classList.contains('on') && kill(), 14000); }
      if (p >= 0.92) kill();
    };
    const on = () => { if (!raf) raf = requestAnimationFrame(check); };
    addEventListener('scroll', on, { passive: true });
    ctaOff = kill;
  }

  // หัวข้อติดบนจอ (จอเล็กที่ไม่มีสารบัญข้าง) + ส่วนต่างๆ ค่อยๆ ปรากฏตอนเลื่อนถึง
  let stickOff = null;
  function stickyHead() {
    stickOff?.();
    const hs = [...$main.querySelectorAll('.gd-h2[id]')]; if (hs.length < 2) return;
    const bar = document.createElement('div'); bar.className = 'gd-stick'; bar.setAttribute('aria-hidden', 'true');
    document.body.appendChild(bar);
    const top = () => Math.max(document.querySelector('.lb-top')?.getBoundingClientRect().bottom || 0, document.querySelector('.gd-subnav')?.getBoundingClientRect().bottom || 0);
    let raf = 0, cur = -1;
    const calc = () => {
      raf = 0; const t = top() + 8; let k = -1;
      hs.forEach((h, i) => { if (h.getBoundingClientRect().top < t) k = i; });
      bar.style.top = Math.max(0, top()) + 'px';
      if (k !== cur) { cur = k; if (k >= 0) { const h = hs[k]; const num = h.querySelector('.gd-n')?.textContent; bar.innerHTML = `${num ? `<span>${esc(num)}</span>` : ''}${esc([...h.childNodes].filter(x => !(x.classList && x.classList.contains('gd-n'))).map(x => x.textContent).join('').trim())}`; } }
      bar.classList.toggle('on', k >= 0);
    };
    const on = () => { if (!raf) raf = requestAnimationFrame(calc); };
    addEventListener('scroll', on, { passive: true }); calc();
    stickOff = () => { removeEventListener('scroll', on); bar.remove(); stickOff = null; };
  }
  function reveal() {
    if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const els = [...$main.querySelectorAll('.gd-item, .gd-cm, .gd-flag, .gd-h2')].filter(el => el.getBoundingClientRect().top > innerHeight);
    els.forEach(el => el.classList.add('gd-rv'));
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    els.forEach(el => io.observe(el));
    setTimeout(() => els.forEach(el => el.classList.add('in')), 20000);   // กันพลาด: แสดงทั้งหมดแน่นอน
  }

  // ---------- ⏰ เตือนฉัน: คำตอบที่มี "ภายใน N วัน/เดือน/ปี" → เลือกวันเริ่มนับ แล้วเพิ่มลงปฏิทิน (.ics หรือ Google) ----------
  const DL = /ภายใน\s*([0-9๐-๙]+)\s*(วัน|เดือน|ปี)/g;
  const thNum = t => Number(String(t).replace(/[๐-๙]/g, d => '๐๑๒๓๔๕๖๗๘๙'.indexOf(d)));
  const addSpan = (d, n, u) => { const x = new Date(d); if (u === 'วัน') x.setDate(x.getDate() + n); else if (u === 'เดือน') x.setMonth(x.getMonth() + n); else x.setFullYear(x.getFullYear() + n); return x; };
  const ymd = d => `${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}`;
  const thLong = d => `${d.getDate()} ${MONTHS[d.getMonth()]} ${d.getFullYear() + 543}`;
  function deadlines(g) {
    const flat = g.sections.flatMap(s => s.items);
    $main.querySelectorAll('.gd-item[id^="q"]').forEach((el, k) => {
      const it = flat[k]; if (!it) return;
      const found = [...String(it.a).replace(/\*\*/g, '').matchAll(DL)].map(m => ({ n: thNum(m[1]), u: m[2], label: m[0].replace(/\s+/g, ' ') })).filter(x => x.n > 0 && x.n < 4000);
      if (!found.length) return;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'gd-remind'; b.textContent = '⏰ เตือนฉัน';
      b.addEventListener('click', () => remindSheet(g, it, found, b));
      (el.querySelector('.gd-cites') || el.querySelector('.gd-ans') || el).appendChild(b);
    });
  }
  function remindSheet(g, it, found, btn) {
    lastFocus = btn; removeSheet(); lastFocus = btn;
    const today = new Date(); const iso = `${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, '0')}-${String(today.getDate()).padStart(2, '0')}`;
    const bg = document.createElement('div'); bg.className = 'gd-sheet-bg';
    bg.innerHTML = `<div class="gd-sheet gd-remsheet" role="dialog" aria-modal="true" aria-labelledby="gd-rm-t"><div class="gd-grab" aria-hidden="true"></div>
      <div class="gd-sheet-h"><h2 id="gd-rm-t">⏰ เตือนก่อนครบกำหนด</h2><button class="gd-x" type="button" aria-label="ปิด">✕</button></div>
      <p class="gd-rm-q">${esc(it.q)}</p>
      ${found.length > 1 ? `<div class="gd-rm-pick">${found.map((f, i) => `<label><input type="radio" name="gdrm" value="${i}"${i ? '' : ' checked'}> ${esc(f.label)}</label>`).join('')}</div>` : `<p class="gd-rm-span">กำหนด: <b>${esc(found[0].label)}</b></p>`}
      <label class="gd-rm-d">นับจากวันที่ <input type="date" value="${iso}"></label>
      <p class="gd-rm-due">ครบกำหนด <b data-due></b></p>
      <div class="gd-sbtns"><button type="button" class="p" data-ics>เพิ่มลงปฏิทินในเครื่อง</button><a data-gcal target="_blank" rel="noopener">Google Calendar</a></div>
      <p class="gd-rm-note">ปฏิทินจะเตือน 1 วันก่อน และเช้าวันครบกำหนด · วิธีนับวันบางเรื่องไม่นับวันแรก ถ้าสำคัญมากควรถามเจ้าหน้าที่หรือทนายอีกครั้ง</p></div>`;
    bg.addEventListener('click', e => { if (e.target === bg || e.target.closest('.gd-x')) closeSheet(); });
    document.body.appendChild(bg); document.addEventListener('keydown', onKey);
    const $d = bg.querySelector('input[type=date]'), $due = bg.querySelector('[data-due]'), $g = bg.querySelector('[data-gcal]');
    const pick = () => found[+(bg.querySelector('input[name=gdrm]:checked')?.value || 0)];
    const due = () => { const [y, m, d] = ($d.value || iso).split('-').map(Number); const f = pick(); return addSpan(new Date(y, m - 1, d), f.n, f.u); };
    const title = () => `ครบกำหนด: ${it.q.length > 60 ? it.q.slice(0, 60) + '…' : it.q}`;
    const details = () => `${pick().label} นับจากวันที่ ${thLong(new Date($d.value || iso))}\n${location.origin}/guide/${g.slug}\n(เตือนจาก Vellum เรียนรู้ · ข้อมูลทั่วไป ไม่ใช่คำปรึกษากฎหมาย)`;
    const paint = () => { const d = due(), e = new Date(d); e.setDate(e.getDate() + 1); $due.textContent = thLong(d); $g.href = `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(title())}&dates=${ymd(d)}/${ymd(e)}&details=${encodeURIComponent(details())}`; };
    bg.querySelectorAll('input').forEach(i => i.addEventListener('input', paint)); bg.querySelectorAll('input[type=radio]').forEach(i => i.addEventListener('change', paint)); paint();
    bg.querySelector('[data-ics]').addEventListener('click', () => {
      const d = due(), e = new Date(d); e.setDate(e.getDate() + 1);
      const escI = t => String(t).replace(/\\/g, '\\\\').replace(/;/g, '\;').replace(/,/g, '\\,').replace(/\n/g, '\\n');
      const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Vellum//Guide//TH', 'CALSCALE:GREGORIAN', 'BEGIN:VEVENT',
        `UID:${Date.now()}-${Math.random().toString(36).slice(2)}@vellumcheck.com`, `DTSTAMP:${new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+/, '')}`,
        `DTSTART;VALUE=DATE:${ymd(d)}`, `DTEND;VALUE=DATE:${ymd(e)}`, `SUMMARY:${escI(title())}`, `DESCRIPTION:${escI(details())}`, `URL:${location.origin}/guide/${g.slug}`,
        'BEGIN:VALARM', 'ACTION:DISPLAY', `DESCRIPTION:${escI(title())}`, 'TRIGGER:-PT15H', 'END:VALARM',
        'BEGIN:VALARM', 'ACTION:DISPLAY', `DESCRIPTION:${escI(title())}`, 'TRIGGER:PT9H', 'END:VALARM',
        'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
      const url = URL.createObjectURL(new Blob([ics], { type: 'text/calendar;charset=utf-8' }));
      const a = document.createElement('a'); a.href = url; a.download = `vellum-${g.slug}.ics`; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 30000);
      toast('⏰ เปิดไฟล์ปฏิทินแล้ว กด "เพิ่ม" ในแอปปฏิทินได้เลย');
    });
  }

  // ---------- ✅ ฉันควรทำอะไรต่อ: รวมเช็กลิสต์ + กำหนดเวลาทั้งเรื่องไว้ที่เดียว (+ เส้นเวลาเมื่อมีหลายกำหนด) ----------
  const DAYS = { 'วัน': 1, 'เดือน': 30, 'ปี': 365 };
  function syncPlan() {
    document.querySelectorAll('.gd-pk').forEach(b => { const src = document.querySelector(`.gd-check[data-ck="${CSS.escape(b.dataset.ck)}"] .gd-ck[data-i="${b.dataset.i}"]`); if (src) b.setAttribute('aria-checked', src.getAttribute('aria-checked')); });
    const all = document.querySelectorAll('.gd-pk'), n = [...all].filter(b => b.getAttribute('aria-checked') === 'true').length, out = document.querySelector('[data-plan-n]');
    if (out) { out.textContent = all.length ? `${toTh(n)}/${toTh(all.length)}` : ''; out.closest('.gd-plan')?.classList.toggle('all', all.length && n === all.length); document.querySelector('[data-plan-bar]')?.style.setProperty('--p', all.length ? n / all.length : 0); }
  }
  function planCard(g) {
    const body = document.getElementById('gd-body'); if (!body) return;
    const flat = g.sections.flatMap(s => s.items);
    const qTitle = el => (el.querySelector('.gd-q')?.textContent || '').replace(/[?？]\s*$/, '');
    const ACT_Q = /(เช็กลิสต์|ต้องทำ|ควรทำ|ทำอะไร|ทำยังไง|ทำอย่างไร|ขั้นตอน|เตรียม|หลักฐาน|เอกสาร|ตรวจ|ต้องมี|ใช้อะไร|ยื่น)/;
    const checks = [...$main.querySelectorAll('.gd-item .gd-check')].map(ul => ({ ul, item: ul.closest('.gd-item') })).filter(x => ACT_Q.test(x.item.querySelector('.gd-q')?.textContent || ''));
    const dls = [];
    $main.querySelectorAll('.gd-item[id^="q"]').forEach((el, k) => {
      const it = flat[k]; if (!it) return;
      const found = [...String(it.a).replace(/\*\*/g, '').matchAll(DL)].map(m => ({ n: thNum(m[1]), u: m[2], label: m[0].replace(/\s+/g, ' ') })).filter(x => x.n > 0 && x.n < 4000);
      found.forEach((f, j) => dls.push({ ...f, days: f.n * DAYS[f.u], el, it, found, j }));
    });
    if (!checks.length && !dls.length) return;
    const uniq = []; for (const d of dls.sort((a, b) => a.days - b.days)) if (!uniq.some(x => x.days === d.days && x.el === d.el)) uniq.push(d);
    const tl = [...new Map(uniq.map(d => [d.days, d])).values()];
    const box = document.createElement('section'); box.className = 'gd-plan'; box.setAttribute('aria-labelledby', 'gd-plan-h');
    box.innerHTML = `<header class="gd-plan-hd"><span class="gd-plan-i" aria-hidden="true">${mascot('point', 46)}</span><div><h2 id="gd-plan-h">ฉันควรทำอะไรต่อ</h2><p>รวมสิ่งที่ต้องทำและกำหนดเวลาจากเรื่องนี้ไว้ที่เดียว</p></div>${checks.length ? '<span class="gd-plan-n" data-plan-n></span>' : ''}</header>
      ${checks.length ? '<div class="gd-plan-bar" data-plan-bar aria-hidden="true"><i></i></div>' : ''}
      ${tl.length >= 2 ? `<div class="gd-tl" role="list" aria-label="เส้นเวลา">
          <div class="gd-tl-s" role="listitem"><span class="gd-tl-d" aria-hidden="true"></span><b>เริ่มนับ</b><small>วันที่เกิดเหตุของแต่ละข้อ</small></div>
          ${tl.map(d => `<a class="gd-tl-s" role="listitem" href="#${d.el.id}" data-go="${d.el.id}"><span class="gd-tl-d" aria-hidden="true"></span><b>${esc(toTh(d.label.replace(/^ภายใน\s*/, '')))}</b><small>${esc(qTitle(d.el))}</small></a>`).join('')}
        </div><p class="gd-tl-note">แต่ละกำหนดอาจเริ่มนับจากเหตุการณ์ต่างกัน · กดจุดเพื่ออ่านเงื่อนไขในข้อนั้น</p>` : ''}
      ${dls.length ? `<h3>⏱ กำหนดเวลา</h3><ul class="gd-plan-dl">${uniq.map((d, i) => `<li><span class="gd-plan-dt"><span class="gd-plan-due">${esc(toTh(d.label))}</span><a href="#${d.el.id}" data-go="${d.el.id}">${esc(qTitle(d.el))}</a></span><button type="button" class="gd-remind" data-rm="${i}">⏰ เตือนฉัน</button></li>`).join('')}</ul>` : ''}
      ${checks.length ? `<h3>☑ เช็กลิสต์จากเรื่องนี้</h3>${checks.map(({ ul, item }) => `<div class="gd-plan-g"><a class="gd-plan-q" href="#${item.id}" data-go="${item.id}">${esc(qTitle(item))}</a><ul>${[...ul.querySelectorAll('.gd-ck')].map(b => `<li><button type="button" class="gd-ck gd-pk" role="checkbox" aria-checked="${b.getAttribute('aria-checked')}" data-ck="${esc(ul.dataset.ck)}" data-i="${b.dataset.i}"><span class="gd-ck-b" aria-hidden="true"></span><span class="gd-ck-t">${esc(b.querySelector('.gd-ck-t').textContent.trim())}</span></button></li>`).join('')}</ul></div>`).join('')}` : ''}
      <p class="gd-plan-ft">ติ๊กแล้วจำไว้ในเครื่องนี้ · เป็นแนวทางทั่วไป ไม่ใช่คำปรึกษากฎหมาย</p>`;
    box.addEventListener('click', e => {
      const pk = e.target.closest('.gd-pk');
      if (pk) { e.stopPropagation(); document.querySelector(`.gd-check[data-ck="${CSS.escape(pk.dataset.ck)}"] .gd-ck[data-i="${pk.dataset.i}"]`)?.click(); return; }
      const rm = e.target.closest('[data-rm]'); if (rm) { const d = uniq[+rm.dataset.rm]; remindSheet(g, d.it, [d.found[d.j], ...d.found.filter((_, x) => x !== d.j)], rm); return; }
      const go = e.target.closest('[data-go]'); if (go) { e.preventDefault(); const el = document.getElementById(go.dataset.go); el?.scrollIntoView({ behavior: 'smooth', block: 'start' }); el?.classList.add('gd-flash'); setTimeout(() => el?.classList.remove('gd-flash'), 2000); }
    });
    body.after(box); syncPlan();
  }

  // ---------- แถบล่างบนมือถือ: สารบัญ · เก็บไว้ · แชร์ · ข้อถัดไป ----------
  let dockOff = null;
  function dock(g) {
    dockOff?.();
    if (matchMedia('(min-width: 1024px)').matches) return;
    const items = () => [...$main.querySelectorAll('.gd-item[id]')];
    const el = document.createElement('nav'); el.className = 'gd-dock'; el.setAttribute('aria-label', 'เครื่องมืออ่าน');
    const I = d => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
    el.innerHTML = `<button type="button" data-d="toc">${I('<path d="M4 6h16M4 12h16M4 18h10"/>')}<span>สารบัญ</span></button>
      <button type="button" data-d="save" aria-pressed="false">${I('<path d="M12 3.5l2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/>')}<span>เก็บไว้</span></button>
      <button type="button" data-d="share">${I('<path d="M12 15V4M8 8l4-4 4 4"/><path d="M5 12v6.5A1.5 1.5 0 0 0 6.5 20h11a1.5 1.5 0 0 0 1.5-1.5V12"/>')}<span>แชร์</span></button>
      <button type="button" data-d="next" class="p">${I('<path d="M12 5v14M6 13l6 6 6-6"/>')}<span data-nx>ข้อถัดไป</span></button>`;
    document.body.appendChild(el); document.body.classList.add('gd-has-dock');
    const $save = el.querySelector('[data-d=save]'), $nx = el.querySelector('[data-nx]');
    const paintSave = () => { const on = savedList().some(x => x.slug === g.slug); $save.setAttribute('aria-pressed', on); $save.querySelector('span').textContent = on ? 'เก็บแล้ว' : 'เก็บไว้'; };
    const nextItem = () => items().find(x => x.getBoundingClientRect().top > 96);
    el.addEventListener('click', async e => {
      const b = e.target.closest('[data-d]'); if (!b) return;
      const k = b.dataset.d;
      if (k === 'save') { const top = $main.querySelector('.gd-star'); if (top) top.click(); else toggleSaved(g); paintSave(); $save.classList.remove('pop'); void $save.offsetWidth; $save.classList.add('pop'); }
      else if (k === 'share') {
        const url = location.origin + '/guide/' + g.slug;
        if (navigator.share) { try { await navigator.share({ title: g.title, url }); } catch {} }
        else { toast((await copyText(url)) ? '🔗 คัดลอกลิงก์แล้ว' : 'คัดลอกไม่ได้'); }
      }
      else if (k === 'next') { const n = nextItem(); if (n) { n.scrollIntoView({ behavior: 'smooth', block: 'start' }); } else (document.querySelector('.gd-plan') || document.querySelector('.gd-fin:not([hidden])') || $main.lastElementChild)?.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
      else if (k === 'toc') tocSheet(b);
    });
    let raf = 0, lastY = scrollY;
    const calc = () => {
      raf = 0; const y = scrollY, down = y > lastY + 6, up = y < lastY - 6;
      if (down && y > 300) el.classList.add('tuck'); else if (up || y < 300) el.classList.remove('tuck');
      document.body.classList.toggle('gd-tuck', el.classList.contains('tuck'));
      if (Math.abs(y - lastY) > 6) lastY = y;
      $nx.textContent = nextItem() ? 'ข้อถัดไป' : 'ท้ายเรื่อง';
    };
    const on = () => { if (!raf) raf = requestAnimationFrame(calc); };
    addEventListener('scroll', on, { passive: true }); paintSave(); calc();
    const topEl = document.querySelector('.lb-top'), topTr = () => dispatchEvent(new Event('scroll'));
    topEl?.addEventListener('transitionend', topTr);
    dockOff = () => { removeEventListener('scroll', on); topEl?.removeEventListener('transitionend', topTr); el.remove(); document.body.classList.remove('gd-has-dock', 'gd-tuck'); dockOff = null; };
    function tocSheet(btn) {
      lastFocus = btn; removeSheet(); lastFocus = btn;
      const hs = [...$main.querySelectorAll('.gd-h2[id]')];
      let cur = 0; hs.forEach((h, i) => { if (h.getBoundingClientRect().top < innerHeight * 0.4) cur = i; });
      const extra = [document.querySelector('.gd-plan') ? ['gd-plan', '✅', 'ฉันควรทำอะไรต่อ'] : null].filter(Boolean);
      const bg = document.createElement('div'); bg.className = 'gd-sheet-bg';
      bg.innerHTML = `<div class="gd-sheet gd-tocsheet" role="dialog" aria-modal="true" aria-labelledby="gd-ts-t"><div class="gd-grab" aria-hidden="true"></div>
        <div class="gd-sheet-h"><h2 id="gd-ts-t">ในเรื่องนี้</h2><button class="gd-x" type="button" aria-label="ปิด">✕</button></div>
        <ol>${hs.map((h, i) => { const n = h.querySelector('.gd-n')?.textContent; let c = 0, x = h.nextElementSibling; while (x && !x.classList.contains('gd-h2')) { if (x.classList.contains('gd-item')) c++; x = x.nextElementSibling; } return `<li><a href="#${h.id}" class="${i < cur ? 'done' : i === cur ? 'on' : ''}"><span class="n">${i < cur ? '✓' : n ? esc(n) : '!'}</span><span class="t">${esc([...h.childNodes].filter(y => !(y.classList && y.classList.contains('gd-n'))).map(y => y.textContent).join('').replace(/^🚩\s*/, '').trim())}</span>${c ? `<small>${toTh(c)} ข้อ</small>` : ''}</a></li>`; }).join('')}
        ${extra.map(([id, ic, t]) => `<li><a href="#${id}"><span class="n">${ic}</span><span class="t">${t}</span></a></li>`).join('')}</ol></div>`;
      bg.addEventListener('click', e => {
        if (e.target === bg || e.target.closest('.gd-x')) return closeSheet();
        const a = e.target.closest('a'); if (!a) return; e.preventDefault(); const id = a.getAttribute('href').slice(1); closeSheet(); setTimeout(() => document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' }), 60);
      });
      document.body.appendChild(bg); document.addEventListener('keydown', onKey); bg.querySelector('.gd-x').focus();
    }
  }

  // ---------- 👍👎 ช่วยได้ไหม (ท้ายเรื่อง) ----------
  const T0 = Date.now();
  const vid = () => { let v = LS.get('gdVid'); if (!/^[a-z0-9]{16,40}$/.test(v || '')) { v = (crypto.randomUUID?.() || Math.random().toString(36) + Math.random().toString(36)).replace(/[^a-z0-9]/g, '').slice(0, 32); LS.set('gdVid', v); } return v; };
  function voteBox(g) {
    const body = document.getElementById('gd-body'); if (!body || !g.published) return;
    let mine = {}; try { mine = JSON.parse(LS.get('gdVotes') || '{}') || {}; } catch {}
    const box = document.createElement('section'); box.className = 'gd-vote';
    const v = g.votes || {}, n = (v.up || 0) + (v.down || 0);
    const stat = g.isAdmin ? `<p class="gd-vote-s">🛠️ แอดมิน: 👍 ${v.up || 0} · 👎 ${v.down || 0}${Object.keys(v.why || {}).length ? ' · ' + Object.entries(v.why).map(([k, c]) => `${esc(k)} ${c}`).join(' · ') : ''}</p>`
      : n >= 10 ? `<p class="gd-vote-s">👍 ${Math.round(v.up / n * 100)}% บอกว่าช่วยได้ (จาก ${n.toLocaleString('en-US')} คน)</p>` : '';
    const paint = () => {
      const my = mine[g.slug];
      box.innerHTML = `<h3>เรื่องนี้ช่วยคุณได้ไหม?</h3>
        <div class="gd-vote-b"><button type="button" data-v="1" aria-pressed="${my === 1}">👍 ช่วยได้</button><button type="button" data-v="-1" aria-pressed="${my === -1}">👎 ยังไม่ช่วย</button></div>
        <div class="gd-vote-why" hidden><span>บอกเราหน่อย ไม่ช่วยเพราะ…</span>${['อ่านยาก', 'ไม่ตรงปัญหา', 'ข้อมูลน่าจะผิด', 'สั้นไป'].map(w => `<button type="button" data-why="${w}">${w}</button>`).join('')}</div>
        ${my ? '<p class="gd-vote-ty">ขอบคุณครับ 🙏 คะแนนของคุณช่วยให้คู่มือดีขึ้น</p>' : ''}${stat}`;
    };
    const send = async (val, why) => {
      const secs = Math.round((Date.now() - T0) / 1000);
      try {
        const r = await fetch(`/api/guides/${encodeURIComponent(g.slug)}/vote`, { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ v: val, vid: vid(), why, secs }) });
        const d = await r.json().catch(() => ({}));
        if (!r.ok) { toast('⚠️ ' + (d.error || 'ส่งไม่สำเร็จ')); return false; }
        mine[g.slug] = val; LS.set('gdVotes', JSON.stringify(mine)); return true;
      } catch { toast('⚠️ ส่งไม่สำเร็จ ลองใหม่อีกครั้ง'); return false; }
    };
    box.addEventListener('click', async e => {
      const b = e.target.closest('[data-v]'); const w = e.target.closest('[data-why]');
      if (b) { const val = +b.dataset.v; if (await send(val)) { paint(); if (val < 0) box.querySelector('.gd-vote-why').hidden = false; } }
      if (w) { if (await send(-1, w.dataset.why)) { paint(); toast('ขอบคุณครับ เราจะปรับเรื่องนี้ให้ดีขึ้น'); } }
    });
    paint();
    const fin = $main.querySelector('.gd-fin'); (fin || body).after(box);
  }

  // ---------- ป้ายแจ้งเตือนเล็กๆ ล่างจอ ----------
  let toastT = 0;
  function toast(html, ms = 2600) {
    let t = document.querySelector('.gd-toast');
    if (!t) { t = document.createElement('div'); t.className = 'gd-toast'; t.setAttribute('role', 'status'); document.body.appendChild(t); }
    t.innerHTML = html; t.classList.add('on');
    clearTimeout(toastT); if (ms) toastT = setTimeout(() => t.classList.remove('on'), ms);
    return t;
  }
  const hideToast = () => { clearTimeout(toastT); document.querySelector('.gd-toast')?.classList.remove('on'); };

  // ---------- ลิงก์ส่งทีละข้อ: ปุ่ม 🔗 มุมขวาของแต่ละคำถาม · เปิดลิงก์ #qN แล้วเลื่อนไปข้อนั้นพร้อมกะพริบ ----------
  function qLinks(g) {
    $main.querySelectorAll('.gd-item[id^="q"]').forEach(el => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'gd-qlink'; b.setAttribute('aria-label', 'คัดลอกลิงก์ข้อนี้'); b.title = 'คัดลอกลิงก์ข้อนี้';
      b.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/></svg>';
      b.addEventListener('click', async () => {
        const url = `${location.origin}/guide/${g.slug}#${el.id}`;
        const q = el.querySelector('.gd-q')?.textContent || g.title;
        if (navigator.share && matchMedia('(pointer: coarse)').matches) { try { await navigator.share({ title: q, url }); } catch {} return; }
        const ok = await copyText(url);
        toast(ok ? '🔗 คัดลอกลิงก์ข้อนี้แล้ว ส่งให้เพื่อนได้เลย' : 'คัดลอกไม่ได้ ลองกดค้างที่ลิงก์ด้านบนแทน');
      });
      el.appendChild(b);
    });
    const m = /^#(q\d+)$/.exec(location.hash);
    const el = m && document.getElementById(m[1]);
    if (el) requestAnimationFrame(() => { el.scrollIntoView({ block: 'center' }); el.classList.add('gd-flash'); setTimeout(() => el.classList.remove('gd-flash'), 2400); });
  }

  // ---------- จำที่อ่านค้าง: กลับมาเปิดเรื่องเดิม ขึ้นป้าย "อ่านต่อ" (ไม่กดก็หายเอง) ----------
  let spotOff = null;
  function resumeSpot(g) {
    spotOff?.();
    const items = [...$main.querySelectorAll('.gd-item[id^="q"]')];
    if (items.length < 3) return;
    let all = {}; try { all = JSON.parse(LS.get('gdPos') || '{}') || {}; } catch {}
    const saved = all[g.slug];
    if (saved && !location.hash && saved.i >= 1 && saved.i < items.length && Date.now() - saved.t < 60 * 864e5) {
      const q = (items[saved.i].querySelector('.gd-q')?.textContent || '').trim();
      const t = toast(`<span>📖 อ่านค้างไว้ที่ “${esc(q.length > 34 ? q.slice(0, 34) + '…' : q)}”</span><button type="button" data-go>อ่านต่อ ›</button><button type="button" data-x aria-label="ปิด">✕</button>`, 12000);
      t.querySelector('[data-go]').onclick = () => { hideToast(); items[saved.i].scrollIntoView({ behavior: 'smooth', block: 'start' }); };
      t.querySelector('[data-x]').onclick = hideToast;
    }
    let raf = 0, last = -1;
    const save = () => {
      raf = 0;
      let i = 0; items.forEach((el, k) => { if (el.getBoundingClientRect().top < innerHeight * 0.4) i = k; });
      const end = document.getElementById('gd-body')?.getBoundingClientRect().bottom < innerHeight;
      if (i === last && !end) return; last = i;
      try { all = JSON.parse(LS.get('gdPos') || '{}') || {}; } catch { all = {}; }
      if (end || i < 1) delete all[g.slug]; else all[g.slug] = { i, t: Date.now() };
      const keys = Object.keys(all).sort((a, b) => all[b].t - all[a].t).slice(0, 40);
      LS.set('gdPos', JSON.stringify(Object.fromEntries(keys.map(k => [k, all[k]]))));
      if (scrollY > 600) { const t = document.querySelector('.gd-toast [data-go]'); if (t) hideToast(); }
    };
    const on = () => { if (!raf) raf = requestAnimationFrame(save); };
    addEventListener('scroll', on, { passive: true });
    spotOff = () => { removeEventListener('scroll', on); hideToast(); spotOff = null; };
  }

  // ---------- แถบบน + เมนูย่อย: ไอคอน แคปซูล ตัวนับของฉัน (แต่งจาก JS ไม่แตะ guide.html) ----------
  (() => {
    const ICON = { '/library': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H9v16H5.5A1.5 1.5 0 0 1 4 18.5z" class="a"/><path d="M9 4h4v16H9z"/><path d="m14.2 5.3 3.3-.9 2.8 14.9-3.3.9z"/></svg>', '/guide': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 9.5 12 5l9.5 4.5L12 14z" class="a"/><path d="M6.5 11.6v4.2c1.4 1.5 3.3 2.2 5.5 2.2s4.1-.7 5.5-2.2v-4.2M21.5 9.5v5"/></svg>', '/guide?mine=saved': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 7.5A2 2 0 0 1 5.5 5.5h4l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2z" class="a"/><path d="M3.5 10.5h17"/></svg>', '/library?saved=1': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 4h10a1 1 0 0 1 1 1v15l-6-3.5L6 20V5a1 1 0 0 1 1-1z" class="a"/></svg>' };
    document.querySelectorAll('.gd-subnav a').forEach(a => {
      const h = a.getAttribute('href') || '';
      if (ICON[h] && !a.querySelector('.gd-nv-i')) a.insertAdjacentHTML('afterbegin', `<span class="gd-nv-i" aria-hidden="true">${ICON[h]}</span>`);
      if (/mine=/.test(h)) { const n = savedList().length + qsList().length; if (n) a.insertAdjacentHTML('beforeend', `<span class="gd-nv-n">${n > 99 ? '99+' : n}</span>`); }
    });
    const name = document.querySelector('.lb-name');
    if (name && !name.querySelector('.gd-nv-tag')) { const t = [...name.childNodes].find(x => x.nodeType === 3 && x.textContent.trim()); if (t) { t.remove(); name.insertAdjacentHTML('beforeend', '<span class="gd-nv-tag">เรียนรู้</span>'); } }
    document.querySelector('.lb-back')?.insertAdjacentHTML('afterbegin', '<span class="gd-nv-i" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 3.5h7l4 4v12a1 1 0 0 1-1 1h-10a1 1 0 0 1-1-1v-15a1 1 0 0 1 1-1z" class="a"/><path d="M13.5 3.5v4h4M9 12h6M9 15.5h6"/></svg></span>');
  })();

  // ---------- โหมดมืด: ตามการตั้งค่าเครื่อง หรือกดปุ่ม 🌙 ในแถบเมนู (จำไว้ในเครื่อง) ----------
  (() => {
    const mq = matchMedia('(prefers-color-scheme: dark)');
    let mem = null, last = 0; // ค่าที่เลือกล่าสุด (ใช้ได้แม้ localStorage ถูกบล็อก) · กันแตะซ้ำเร็ว
    const want = () => { if (mem !== null) return mem; const v = LS.get('gdTheme'); return v ? v === 'dark' : mq.matches; };
    let btn = null;
    const apply = () => {
      const d = want(); document.documentElement.classList.toggle('gd-dark', d);
      document.querySelector('meta[name="theme-color"]')?.setAttribute('content', d ? '#0B121C' : '#0E1A2B');
      if (btn) { btn.classList.toggle('is-dark', d); btn.innerHTML = `<span class="gd-th-ic" aria-hidden="true">${d ? '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>' : '<svg viewBox="0 0 24 24"><path d="M20 14.6A8.2 8.2 0 0 1 9.4 4a8.2 8.2 0 1 0 10.6 10.6z"/></svg>'}</span><span class="gd-th-l">${d ? 'โหมดสว่าง' : 'โหมดมืด'}</span>`; btn.setAttribute('aria-label', d ? 'เปลี่ยนเป็นโหมดสว่าง' : 'เปลี่ยนเป็นโหมดมืด'); }
    };
    const nav = document.querySelector('.gd-subnav');
    if (nav) {
      btn = document.createElement('button'); btn.type = 'button'; btn.className = 'gd-theme';
      btn.addEventListener('click', () => { const now = Date.now(); if (now - last < 450) return; last = now; mem = !want(); LS.set('gdTheme', mem ? 'dark' : 'light'); apply(); document.dispatchEvent(new CustomEvent('gd-theme-toggle', { detail: { dark: want() } })); });
      nav.appendChild(btn);
      // จอใหญ่: ย้ายแท็บเข้าแถบหัวเว็บ (แบบเดียวกับคลังกฎหมาย) · จอเล็ก: เป็นแถวแท็บใต้หัวเว็บ
      const wide = matchMedia('(min-width: 821px)'), top = document.querySelector('.lb-topnav'), home = nav.parentNode, after = nav.nextSibling;
      const place = () => { if (wide.matches && top) { top.insertBefore(nav, top.querySelector('.lb-back')); nav.classList.add('in-top'); } else { home.insertBefore(nav, after); nav.classList.remove('in-top'); } };
      wide.addEventListener?.('change', place); place();
    }
    mq.addEventListener?.('change', apply);
    apply();
  })();

  // ---------- แถบความคืบหน้าการอ่าน + น้องม้วนเดินตาม (อ่านจบ = ดีใจ) ----------
  // ความคืบหน้าการอ่านต่อเรื่อง (เก็บค่าสูงสุด 0–100) · ใช้แสดงบนการ์ด
  // 🕘 ประวัติการอ่าน: ทุกเรื่องที่เปิด (ล่าสุดก่อน · เก็บในเครื่อง 120 เรื่อง)
  const histAll = () => { try { const a = JSON.parse(LS.get('gdHist') || '[]'); return Array.isArray(a) ? a : []; } catch { return []; } };
  function histAdd(g) { const a = histAll().filter(x => x.slug !== g.slug); a.unshift({ slug: g.slug, t: Date.now(), c: snapOf(g) }); LS.set('gdHist', JSON.stringify(a.slice(0, 120))); }
  const ago = t => { const m = Math.round((Date.now() - t) / 60000); return m < 1 ? 'เมื่อสักครู่' : m < 60 ? `${toTh(m)} นาทีที่แล้ว` : m < 1440 ? `${toTh(Math.round(m / 60))} ชั่วโมงที่แล้ว` : m < 2880 ? 'เมื่อวาน' : m < 43200 ? `${toTh(Math.round(m / 1440))} วันที่แล้ว` : thDate(new Date(t).toISOString().slice(0, 10)); };
  const progAll = () => { try { return JSON.parse(LS.get('gdProg') || '{}') || {}; } catch { return {}; } };
  const progOf = slug => (slug && progAll()[slug]?.p) || 0;
  const snapOf = g => ({ slug: g.slug, title: g.title, category: g.category, categoryIcon: g.categoryIcon, scene: g.scene, mood: g.mood, cardText: g.cardText, intro: g.intro, minutes: g.minutes, updated: g.updated, reviewed: g.reviewed });
  function setProg(slug, pc, g) {
    const a = progAll(); a[slug] = { p: Math.max(pc, a[slug]?.p || 0), t: Date.now(), c: g ? snapOf(g) : a[slug]?.c };
    const keys = Object.keys(a).sort((x, y) => (a[y].p >= 100) - (a[x].p >= 100) || a[y].t - a[x].t).slice(0, 1500);   // เรื่องที่อ่านจบไม่หลุด
    LS.set('gdProg', JSON.stringify(Object.fromEntries(keys.map(k => [k, a[k]]))));
    pushProg(slug, a[slug].p);
  }
  // ☁️ ล็อกอินแล้ว: ซิงก์ความคืบหน้ากับบัญชี (/api/guides/me/reads) → อ่านจบบนมือถือ ไปเปิดบนคอม/โน้ตบุ๊กก็ขึ้น "อ่านแล้ว"
  let acct = null, pushQ = {}, pushT = 0;
  function pushProg(slug, p) { if (acct === false || !slug) return; pushQ[slug] = Math.max(p, pushQ[slug] || 0); clearTimeout(pushT); pushT = setTimeout(flushProg, p >= 100 ? 200 : 2500); }
  function flushProg() {
    const items = Object.entries(pushQ).map(([slug, p]) => ({ slug, p })); pushQ = {}; clearTimeout(pushT);
    if (!items.length || acct === false) return;
    fetch('/api/guides/me/reads', { method: 'POST', credentials: 'same-origin', keepalive: items.length < 60, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ items }) })
      .then(r => { if (r.status === 401) acct = false; else if (r.ok) acct = true; }).catch(() => {});
  }
  addEventListener('pagehide', flushProg); document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') flushProg(); });
  async function syncReads() {
    try {
      const r = await fetch('/api/guides/me/reads', { credentials: 'same-origin', cache: 'no-store' });
      if (!r.ok) { if (r.status === 401) acct = false; return false; }
      acct = true;
      const d = await r.json(), srv = new Map(), ow = LS.get('gdProgOwner'); let ch = false;
      const other = !!(ow && d.who && ow !== d.who);   // เครื่องนี้เคยเป็นของอีกบัญชี → ไม่เอาความคืบหน้าของคนก่อนมาปน ใช้ของบัญชีนี้อย่างเดียว
      const a = other ? {} : progAll(); if (other) ch = true; if (d.who) LS.set('gdProgOwner', d.who);
      (d.reads || []).forEach(x => { srv.set(x.slug, x.p); const cur = a[x.slug]; if (!cur || cur.p < x.p || (!cur.c && x.c)) { a[x.slug] = { p: Math.max(x.p, cur?.p || 0), t: cur?.t || x.t || Date.now(), c: cur?.c || x.c || undefined }; ch = true; } });
      Object.entries(a).forEach(([s, v]) => { if (v.p > (srv.get(s) || 0)) pushQ[s] = v.p; });   // เรื่องที่อ่านในเครื่องนี้ก่อนล็อกอิน → ส่งขึ้นบัญชี
      if (ch) { const keys = Object.keys(a).sort((x, y) => (a[y].p >= 100) - (a[x].p >= 100) || a[y].t - a[x].t).slice(0, 1500); LS.set('gdProg', JSON.stringify(Object.fromEntries(keys.map(k => [k, a[k]])))); }
      flushProg(); return ch;
    } catch { return false; }
  }
  // อ่านจบครั้งแรก: วงกลมเช็กสีเขียว + "อ่านคู่มือสำเร็จแล้ว" สั้นๆ ไม่บังการอ่าน
  function donePop() {
    document.querySelector('.gd-donepop')?.remove();
    const el = document.createElement('div'); el.className = 'gd-donepop'; el.setAttribute('role', 'status');
    el.innerHTML = '<svg viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="23"/><path d="M15 27.5l7.5 7.5L38 19"/></svg><span><b>อ่านคู่มือสำเร็จแล้ว</b><small>บันทึกลงความสำเร็จของคุณแล้ว</small></span>';
    document.body.appendChild(el); requestAnimationFrame(() => el.classList.add('on'));
    setTimeout(() => { el.classList.remove('on'); setTimeout(() => el.remove(), 400); }, 2600);
  }
  function finish(g) {
    const f = $main.querySelector('.gd-fin'); if (!f || !f.hidden) return;
    const n = Object.values(progAll()).filter(v => v.p >= 100).length + (progOf(g.slug) >= 100 ? 0 : 1);
    f.querySelector('[data-fin-n]').innerHTML = n > 1 ? `📚 อ่านจบรวม <b>${toTh(n)}</b> เรื่อง` : '🌱 เรื่องแรกของคุณ!';
    f.querySelector('.gd-fin-m').innerHTML = mascot('party', 104);
    const vb = $main.querySelector('.gd-vote'); if (vb) { vb.classList.add('in-fin'); f.after(vb); }
    const sv = f.querySelector('[data-fin-save]'); const paintS = () => { sv.textContent = isSaved(g.slug) ? '★ เก็บไว้แล้ว' : '⭐ เก็บไว้'; };
    sv.onclick = () => { toggleSaved(g); paintS(); }; paintS();
    f.querySelector('[data-fin-snap]')?.addEventListener('click', () => snapSummary(g));
    f.querySelector('[data-fin-next]').onclick = () => { const a = $main.querySelector('.gd-next .gd-lc'); if (a) location.href = a.getAttribute('href'); else location.href = '/guide'; };
    f.hidden = false; requestAnimationFrame(() => f.classList.add('on'));
  }
  let progOff = null;
  function readProgress(g) {
    progOff?.();
    const body = document.getElementById('gd-body');
    if (!body) return;
    const bar = document.createElement('div');
    bar.className = 'gd-prog'; bar.setAttribute('aria-hidden', 'true');
    bar.innerHTML = `<i></i><span class="gd-prog-m">${mascot('curious', 34)}</span><b class="gd-prog-say">อ่านจบแล้ว! เก่งมาก 🎉</b>`;
    document.body.appendChild(bar);
    const fill = bar.querySelector('i'), walker = bar.querySelector('.gd-prog-m');
    let done = false, raf = 0, idle = 0;
    const calc = () => {
      raf = 0;
      const r = body.getBoundingClientRect(), total = r.height - innerHeight * 0.6;
      const p = Math.max(0, Math.min(1, total > 0 ? -r.top / total : 1));
      fill.style.width = (p * 100).toFixed(1) + '%';
      document.documentElement.style.setProperty('--gd-p', p.toFixed(3));
      walker.style.left = `calc(${(p * 100).toFixed(1)}% - ${(p * 34).toFixed(1)}px)`;
      bar.classList.add('walk'); clearTimeout(idle); idle = setTimeout(() => bar.classList.remove('walk'), 220);
      const need = minSec * 1000 - (Date.now() - t0) - hiddenMs;   // ต้องอยู่หน้านี้นานพอ — เลื่อนพรวดลงล่างสุดไม่นับว่าอ่านจบ
      if (p >= 0.985 && !done && need > 0 && !wasDone) { clearTimeout(waitT); waitT = setTimeout(on, need + 50); if (!hinted) { hinted = true; toast('อ่านให้ครบก่อนนะ แล้วจะนับว่าอ่านจบ 📖'); } }
      if (p >= 0.985 && !done && (need <= 0 || wasDone)) { done = true; if (moved && g && !wasDone) { donePop(); wasDone = true; } walker.innerHTML = mascot('party', 34); bar.classList.add('done'); setTimeout(() => bar.classList.remove('done'), 3200); if (moved && g) finish(g); }
      else if (p < 0.9 && done) { done = false; walker.innerHTML = mascot('curious', 34); }
      if (moved && g) { const pc = Math.min(Math.round(p * 100), done ? 100 : 97); if (pc > best + 4 || (pc >= 98 && best < 100)) { best = pc >= 98 ? 100 : pc; setProg(g.slug, best, g); } }
    };
    let moved = false, best = progOf(g?.slug), wasDone = best >= 100, hinted = false, waitT = 0, hiddenMs = 0, hidAt = 0;
    const t0 = Date.now(), minSec = Math.max(20, Math.min(90, (g?.minutes || 3) * 60 * 0.2));
    const vis = () => { if (document.visibilityState === 'hidden') hidAt = Date.now(); else if (hidAt) { hiddenMs += Date.now() - hidAt; hidAt = 0; } };
    document.addEventListener('visibilitychange', vis);
    const on = () => { moved = true; if (!raf) raf = requestAnimationFrame(calc); };
    addEventListener('scroll', on, { passive: true }); addEventListener('resize', on);
    calc(); bar.classList.remove('walk');
    progOff = () => { removeEventListener('scroll', on); removeEventListener('resize', on); document.removeEventListener('visibilitychange', vis); clearTimeout(waitT); bar.remove(); progOff = null; };
  }

  // ---------- อ่านต่อ: 3 เรื่องในหมวดเดียวกันที่ชื่อ/เนื้อหาใกล้เคียงที่สุด ----------
  const grams = t => { const s = String(t || '').replace(/\*\*/g, '').replace(/[\s?？!.,:()"'“”0-9๐-๙]+/g, ''); const out = new Set(); for (let i = 0; i < s.length - 1; i++) out.add(s.slice(i, i + 2)); return out; };
  async function readNext(g) {
    // ค้นด้วยหัวข้อตอน/ข้อความปก (เป็นวลีสั้น ค้นตรงๆ ได้) หลายคำพร้อมกัน แล้วรวมคะแนน · ถ้าไม่เจออะไรใช้เรื่องในหมวดเดียวกัน
    const terms = [...new Set([...(g.coverLines || []), ...g.sections.map(s => s.title)]
      .flatMap(t => String(t).replace(/\*\*/g, '').split(/\s+|และ|หรือ/)).map(t => t.replace(/[?？!.,:()"'“”]/g, '').trim()).filter(t => t.length >= 4))].slice(0, 6);
    const hits = new Map();
    const add = (x, w) => { if (x.slug === g.slug) return; const h = hits.get(x.slug) || { x, n: 0 }; h.n += w; hits.set(x.slug, h); };
    const res = await Promise.all([...terms.map(t => get(listUrl({ q: t, limit: 12 })).then(d => [d, 1]).catch(() => null)),
      get(listUrl({ cat: g.category, limit: 30 })).then(d => [d, 0]).catch(() => null)]);
    if (location.pathname !== '/guide/' + g.slug) return;
    res.forEach(r => { if (r) (r[0].cats || []).forEach(G => G.items.forEach(x => add(x, r[1] + (x.category === g.category ? 0.3 : 0)))); });
    const pool = [...hits.values()];
    if (!pool.length) return;
    const me = grams(g.title + ' ' + (g.cardText || '') + ' ' + g.sections.map(s => s.title).join(' '));
    const score = x => { const o = grams(x.title + ' ' + (x.cardText || '')); let k = 0; o.forEach(t => { if (me.has(t)) k++; }); return k / Math.sqrt(o.size + 1); };
    const pick = pool.map(h => [h.n + score(h.x), h.x]).sort((a, b) => b[0] - a[0]).slice(0, 3).map(x => x[1]);
    const sec = document.createElement('section');
    sec.className = 'gd-next';
    sec.innerHTML = `<h2 class="gd-next-h"><span aria-hidden="true">${mascot('wave', 40)}</span>อ่านต่อเรื่องใกล้กัน</h2><div class="gd-grid">${pick.map(lcard).join('')}</div>`;
    const at = $main.querySelector('.gd-disc');
    at ? at.before(sec) : $main.appendChild(sec);
    lazyCards();
  }

  // ---------- จอคอม: ตัวใหญ่ขึ้น ไฮไลต์น้อยลง ปกใหญ่ขึ้น สารบัญข้างซ้าย (มือถือไม่เปลี่ยน) ----------
  (() => {
    const st = document.createElement('style');
    st.textContent = `@media (min-width: 1024px) {
  .gd-main { max-width: 820px; }
  .gd-q { font-size: 18px; line-height: 1.6; }
  .gd-a { font-size: 17.5px; line-height: 1.85; padding: 12px 16px; margin-top: 10px; }
  .gd-item { padding: 18px 22px 18px 58px; margin-bottom: 14px; }
  .gd-sum { padding: 16px 22px; } .gd-sum h2 { font-size: 18px; } .gd-sum li { font-size: 17.5px; line-height: 1.85; margin: 2px 0; }
  .gd-h2 { font-size: 24px; margin: 36px 0 14px; scroll-margin-top: 80px; }
  .gd-flag { font-size: 16.5px; line-height: 1.7; padding: 14px 18px; }
  .gd-cta p, .gd-disc { font-size: 16px; }
  .gd-a .gd-hl:nth-of-type(n+3), .gd-sum li .gd-hl:nth-of-type(n+3) { background: none; padding: 0; }
  .gd-a .gd-hl { font-weight: 600; }
  .gd-cover { padding: 20px 24px; gap: 24px; border-radius: 20px; }
  .gd-cover h1 { font-size: 34px; line-height: 1.3; }
  .gd-cover small { font-size: 14px; padding: 2px 12px; margin-bottom: 10px; }
  .gd-cover:not([data-layout="banner"]) .gd-cover-art { zoom: 1.4; }
  .gd-cover[data-layout="banner"] .gd-cover-art { height: 230px; }
  .gd-cover > .gd-cover-m { zoom: 1.3; }
}
.gd-toc { display: none; }
@media (min-width: 1024px) and (max-width: 1359.98px) {
  body.gd-has-toc .gd-main { margin-left: 250px; margin-right: 24px; max-width: none; }
  body.gd-has-toc .gd-toc { left: 16px !important; width: 210px !important; }
}
@media (min-width: 1024px) {
  .gd-toc { display: block; position: fixed; top: 130px; left: calc(50% - 410px - 250px); width: 220px; max-height: calc(100vh - 160px); overflow: auto; font-size: 14.5px; line-height: 1.45; }
  .gd-toc b { display: block; font-size: 13px; color: #8a7a5c; letter-spacing: .02em; margin: 0 0 8px 12px; }
  .gd-toc a { display: block; padding: 7px 12px; border-left: 3px solid #eadfc8; color: #5b5140; text-decoration: none; }
  .gd-toc a:hover { color: #1f2a3a; background: #fbf6ea; }
  .gd-toc a.on { border-left-color: #d9731a; color: #1f2a3a; font-weight: 700; background: #fff6ea; }
}
.gd-prog { position: fixed; left: 0; right: 0; bottom: 0; height: 5px; background: rgba(217, 115, 26, .12); z-index: 40; pointer-events: none; padding-bottom: env(safe-area-inset-bottom); }
.gd-prog i { display: block; height: 5px; width: 0; background: linear-gradient(90deg, #f6b26b, #d9731a); border-radius: 0 3px 3px 0; }
.gd-prog-m { position: absolute; bottom: 4px; left: 0; line-height: 0; transition: left .15s linear; filter: drop-shadow(0 2px 2px rgba(60, 30, 0, .2)); }
.gd-prog.walk .gd-prog-m { animation: gdBob .22s ease-in-out infinite alternate; }
@keyframes gdBob { from { transform: translateY(0) rotate(-4deg); } to { transform: translateY(-3px) rotate(4deg); } }
.gd-prog-say { position: absolute; right: 44px; bottom: 14px; font-size: 13px; background: #1f2a3a; color: #fff; padding: 5px 10px; border-radius: 10px; opacity: 0; transform: translateY(6px); transition: opacity .25s, transform .25s; white-space: nowrap; }
.gd-prog.done .gd-prog-say { opacity: 1; transform: none; }
.gd-prog.done .gd-prog-m { animation: gdBob .3s ease-in-out 6 alternate; }
.gd-next { margin: 34px 0 8px; }
.gd-next-h { display: flex; align-items: center; gap: 8px; font-size: 20px; margin: 0 0 12px; }
.gd-next-h span { line-height: 0; }
.gd-next .gd-grid { display: grid; gap: 12px; }
@media (min-width: 720px) { .gd-next .gd-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.gd-qlink { position: absolute; top: 8px; right: 8px; width: 32px; height: 32px; display: grid; place-items: center; border: 0; border-radius: 10px; background: transparent; color: #a39377; cursor: pointer; opacity: .55; transition: opacity .15s, background .15s, color .15s; }
.gd-item:hover .gd-qlink, .gd-qlink:focus-visible { opacity: 1; }
.gd-qlink:hover { background: #fff3e2; color: #d9731a; opacity: 1; }
.gd-item .gd-q { padding-right: 30px; }
.gd-item { scroll-margin-top: 90px; }
.gd-item.gd-flash { animation: gdFlash 2.2s ease-out; }
@keyframes gdFlash { 0%, 35% { box-shadow: 0 0 0 4px rgba(240, 138, 36, .55), 0 3px 0 #efe6d2; } 100% { box-shadow: 0 3px 0 #efe6d2; } }
.gd-toast { position: fixed; left: 50%; bottom: calc(22px + env(safe-area-inset-bottom)); transform: translate(-50%, 20px); max-width: min(560px, calc(100vw - 24px)); box-sizing: border-box; display: flex; align-items: center; gap: 10px; background: #1f2a3a; color: #fff; font-size: 14px; padding: 9px 10px 9px 14px; border-radius: 14px; box-shadow: 0 10px 30px rgba(0, 0, 0, .25); z-index: 60; opacity: 0; pointer-events: none; transition: opacity .25s, transform .25s; }
.gd-toast.on { opacity: 1; transform: translate(-50%, 0); pointer-events: auto; }
.gd-toast span { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.gd-toast button { font: inherit; font-size: 14px; border: 0; cursor: pointer; border-radius: 9px; padding: 5px 10px; white-space: nowrap; }
.gd-toast [data-go] { background: #F08A24; color: #1b1006; font-weight: 700; }
.gd-toast [data-x] { background: transparent; color: #aab4c3; padding: 5px 6px; }
.gd-subnav { align-items: center; }
.gd-theme { margin-left: auto; font: inherit; font-size: 13px; background: transparent; color: #A9B4C4; border: 1px solid #2A3B55; border-radius: 999px; padding: 2px 11px; cursor: pointer; }
.gd-theme:hover { color: #fff; border-color: #F08A24; }
html.gd-dark { color-scheme: dark; --navy-900: #0B1220; --navy-800: #131F32; --navy-700: #1B2A40; --line: #29384D; --ink: #F1F5F9; --ink-2: #A8B5C7; --ink-3: #8C9AAF; --o-soft: #1C2A40; --o-text: #F2A04A; --shadow: none; }
html.gd-dark .gd-item { background: #131F32; border-color: #29384D; box-shadow: 0 3px 0 #060B14; }
html.gd-dark .gd-item::before { background: #F2A04A; color: #1b1006; }
html.gd-dark .gd-n { background: #F2A04A; color: #1b1006; }
html.gd-dark .gd-a { background: #1B2A40; color: #C3CCD8; }
html.gd-dark .gd-hl, html.gd-dark .gd-sum .gd-hl { color: #FFE9C7; background: linear-gradient(transparent 58%, rgba(242, 160, 74, .42) 58%, rgba(242, 160, 74, .42) 94%, transparent 94%); }
html.gd-dark .gd-a .gd-hl:nth-of-type(n+3), html.gd-dark .gd-sum li .gd-hl:nth-of-type(n+3) { background: none; }
html.gd-dark .gd-sum { background: #1C2A40; }
html.gd-dark .gd-flag { background: #1C2A40; border-color: #4E2329; color: var(--ink-2); }
html.gd-dark .gd-flag b { color: #FF9AA3; }
html.gd-dark .gd-draft { background: #1C2A40; color: #F0D98A; border-color: #5A4A22; }
html.gd-dark .gd-chip.ok { background: #12302A; color: #42B58A; } html.gd-dark .gd-chip.wait { background: #1C2A40; color: #F0D98A; }
html.gd-dark .gd-law { border-color: #5A4528; }
html.gd-dark .gd-cta { background: #131F32; border: 1px solid #29384D; }
html.gd-dark .gd-grid .gd-lc { background: #131F32; border-color: #29384D; color: var(--ink); box-shadow: none; }
html.gd-dark .gd-grid .gd-lc h3 { color: #F1F5F9; }
html.gd-dark .gd-grid .gd-lc p { color: var(--ink-2); }
html.gd-dark .gd-grid .gd-lc mark { background: rgba(242, 160, 74, .3); color: #FFE9C7; }
html.gd-dark .gd-search input { background-color: #131F32; border-color: #29384D; color: var(--ink); }
html.gd-dark .gd-sheet { background: #131F32; color: var(--ink); }
html.gd-dark .gd-toc b { color: #8C9AAF; } html.gd-dark .gd-toc a { color: #A8B5C7; border-left-color: #29384D; }
html.gd-dark .gd-toc a:hover { background: #131F32; color: #fff; } html.gd-dark .gd-toc a.on { background: #1C2A40; color: #fff; border-left-color: #F2A04A; }
html.gd-dark .gd-qlink { color: #8C9AAF; } html.gd-dark .gd-qlink:hover { background: #1C2A40; color: #F2A04A; }
html.gd-dark .gd-cover, html.gd-dark .gd-panel, html.gd-dark .gd-lc-img { filter: brightness(.92); }
html.gd-dark { --char-800: #1B2A40; }
html.gd-dark .gd-stext { color: #D9DFE7; }
html.gd-dark .gd-easy { background: #142338; color: var(--ink-2); } html.gd-dark .gd-easy b { color: #8DBBF2; }
html.gd-dark .gd-src.warn { color: #F0C36A; }
html.gd-dark .gd-x { color: var(--ink); }
html.gd-dark .gd-sbtns > * { background: #1B2A40; color: var(--ink); }
html.gd-dark .gd-side { background: #131F32; border-color: #29384D; }
html.gd-dark .gd-side-c { color: var(--ink-2); } html.gd-dark .gd-side-c b { background: #1B2A40; color: var(--ink-3); }
html.gd-dark .gd-side-c:hover { background: #1B2A40; } html.gd-dark .gd-side-c.on { background: #1C2A40; color: #F2A04A; }
html.gd-dark .gd-chips button { background: #131F32; border-color: #29384D; color: var(--ink-2); }
html.gd-dark .gd-toast { background: #F1F5F9; color: #0B1220; } html.gd-dark .gd-toast [data-x] { color: #44526A; }
.gd-snap { display: block; width: 100%; margin: 12px 0 2px; font: inherit; font-size: 14px; font-weight: 600; color: #9A4A06; background: #fff; border: 1.5px dashed #F3C79A; border-radius: 10px; padding: 8px 12px; cursor: pointer; }
.gd-snap:hover { border-style: solid; border-color: #F08A24; }
.gd-snapsheet { max-width: 520px; }
.gd-snapsheet img { display: block; width: 100%; max-height: 62vh; object-fit: contain; border-radius: 12px; margin: 8px 0 12px; box-shadow: 0 6px 20px rgba(0, 0, 0, .15); -webkit-touch-callout: default; }
.gd-snapbtns { display: flex; gap: 8px; }
.gd-snapbtns > * { flex: 1; text-align: center; font: inherit; font-size: 15px; font-weight: 600; border: 1px solid var(--line); border-radius: 10px; padding: 10px 0; background: #fff; color: var(--ink); text-decoration: none; cursor: pointer; }
.gd-snapbtns .p { background: #F08A24; border-color: #F08A24; color: #1b1006; }
.gd-snaphint { font-size: 12.5px; color: var(--ink-3); text-align: center; margin: 10px 0 0; }
@media (min-width: 720px) { .gd-snapbg { align-items: center; } .gd-snapsheet { border-radius: 16px; } }
html.gd-dark .gd-snap { background: #131F32; border-color: #5A4528; color: #F2A04A; }
html.gd-dark .gd-snapbtns > * { background: #1B2A40; color: var(--ink); } html.gd-dark .gd-snapbtns .p { background: #F2A04A; color: #1b1006; }
.gd-star, .gd-rush { font: inherit; font-size: 12.5px; border: 1px solid #e3d2b4; background: #fffaf2; color: #8a5a1e; border-radius: 999px; padding: 2px 11px; cursor: pointer; }
.gd-star.on { background: #FFF1C9; border-color: #F0C24A; color: #7a5200; font-weight: 600; }
.gd-rush[aria-pressed="true"] { background: #1f2a3a; border-color: #1f2a3a; color: #fff; }
.gd-a-rush { display: none; }
.gd-rushing .gd-a-rush { display: block; }
.gd-rushing .gd-a-rush + .gd-cites, .gd-rushing .gd-cm, .gd-rushing .gd-a-full { display: none; }
.gd-a-rush b { color: var(--ink); }
.gd-rushing .gd-h2 { margin-top: 22px; }
.gd-rushing .gd-item { padding-top: 10px; padding-bottom: 10px; }
html.gd-dark .gd-star, html.gd-dark .gd-rush { background: #131F32; border-color: #3A4255; color: #E0B878; }
html.gd-dark .gd-star.on { background: #3A2E10; color: #F6D27A; }
html.gd-dark .gd-rush[aria-pressed="true"] { background: #F2A04A; color: #1b1006; border-color: #F2A04A; }
.gd-lc { position: relative; }
.gd-lcstar { position: absolute; top: 10px; right: 10px; z-index: 5; width: 40px; height: 40px; border-radius: 50%; border: 0; display: grid; place-items: center; font-size: 22px; line-height: 1; color: #9a7a4a; background: rgba(255, 255, 255, .88); box-shadow: 0 2px 8px rgba(30, 20, 0, .18); cursor: pointer; transition: transform .15s, background .15s, color .15s; -webkit-backdrop-filter: blur(4px); backdrop-filter: blur(4px); }
.gd-lcstar:hover { transform: scale(1.08); color: #E8A400; }
.gd-lcstar.on { color: #F2B200; background: #fff; }
.gd-lcstar.on { animation: gdStar .35s ease-out; }
@keyframes gdStar { 0% { transform: scale(.7); } 60% { transform: scale(1.2); } 100% { transform: none; } }
@media (max-width: 1023.98px) { .gd-lcstar { left: 8px; right: auto; top: 8px; width: 34px; height: 34px; font-size: 19px; } }
.gd-lc-foot { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-top: auto; }
.gd-lc-upd { font-size: 11.5px; color: #8592A6; white-space: nowrap; }
.gd-grid .gd-lc-upd { color: #6A768A; }
html.gd-dark .gd-lcstar { background: rgba(19, 31, 50, .88); color: #A8B5C7; } html.gd-dark .gd-lcstar.on { color: #F6C445; }
html.gd-dark .gd-grid .gd-lc-upd { color: #8C9AAF; }
.gd-lcprog { position: absolute; left: 0; right: 0; top: 0; z-index: 4; height: 5px; background: rgba(255, 255, 255, .55); pointer-events: none; }
.gd-lcprog i { display: block; height: 100%; background: linear-gradient(90deg, #f6b26b, #e8791a); }
.gd-lcprog.done i { background: #23946B; }
.gd-lcprog b { position: absolute; left: 10px; top: 10px; font-size: 11.5px; font-weight: 700; color: #7a4a10; background: rgba(255, 255, 255, .92); border-radius: 999px; padding: 2px 9px; box-shadow: 0 1px 4px rgba(0, 0, 0, .12); white-space: nowrap; }
.gd-lcprog.done b { color: #17734f; }
@media (max-width: 1023.98px) { .gd-lcprog b { left: auto; right: auto; top: auto; bottom: 8px; left: 8px; } }
.gd-lcnew { position: absolute; z-index: 5; top: 14px; left: 50%; transform: translateX(-50%); font-size: 12px; font-weight: 700; color: #fff; background: #E8791A; border-radius: 999px; padding: 3px 11px; box-shadow: 0 3px 10px rgba(232, 121, 26, .4); pointer-events: none; white-space: nowrap; animation: gdStar .4s ease-out; }
.gd-qstar { position: absolute; top: 8px; right: 42px; width: 32px; height: 32px; display: grid; place-items: center; border: 0; border-radius: 10px; background: transparent; color: #a39377; font-size: 19px; line-height: 1; cursor: pointer; opacity: .6; transition: opacity .15s, background .15s, color .15s; }
.gd-item:hover .gd-qstar, .gd-qstar:focus-visible, .gd-qstar.on { opacity: 1; }
.gd-qstar:hover { background: #fff3e2; color: #E8A400; }
.gd-qstar.on { color: #F2B200; animation: gdStar .35s ease-out; }
.gd-item .gd-q { padding-right: 64px; }
.gd-qs-list { display: grid; gap: 10px; }
@media (min-width: 1024px) { .gd-qs-list { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.gd-qs-i { position: relative; background: #fff; border: 2px solid #e6dcc6; border-radius: 16px; padding: 12px 14px; box-shadow: 0 3px 0 #efe6d2; }
.gd-qs-i .gd-qstar { top: 6px; right: 6px; opacity: 1; }
.gd-qs-i .gd-q { padding-right: 34px; margin-top: 4px; }
.gd-qs-from a { font-size: 12px; color: #9A4A06; text-decoration: none; background: #FFF1E3; border-radius: 999px; padding: 2px 9px; display: inline-block; max-width: calc(100% - 40px); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.gd-qs-row { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin-top: 8px; }
.gd-qs-go { margin-left: auto; font-size: 13px; font-weight: 700; color: #E8791A; text-decoration: none; }
.gd-qs .gd-more { margin-top: 10px; }
html.gd-dark .gd-qs-i { background: #131F32; border-color: #29384D; box-shadow: 0 3px 0 #060B14; }
html.gd-dark .gd-qs-from a { background: #1C2A40; color: #F2A04A; }
html.gd-dark .gd-qstar:hover { background: #1C2A40; }
html.gd-dark .gd-lcprog b { background: rgba(19, 31, 50, .92); color: #F2A04A; } html.gd-dark .gd-lcprog.done b { color: #42B58A; }
.gd-mine h2 { display: flex; align-items: center; }
.gd-mine-all, .gd-shelf h3 a { margin-left: auto; font-size: 13px; font-weight: 600; color: #E8791A; text-decoration: none; }
.gd-shelf { margin: 6px 0 12px; }
.gd-shelf h3 { display: flex; align-items: center; gap: 6px; font-size: 15px; margin: 8px 0 6px; }
.gd-shelf-row { display: flex; gap: 10px; overflow-x: auto; scroll-snap-type: x mandatory; padding: 2px 2px 10px; scrollbar-width: thin; -webkit-overflow-scrolling: touch; }
.gd-mc { flex: 0 0 236px; scroll-snap-align: start; display: flex; gap: 10px; align-items: center; min-height: 76px; box-sizing: border-box; background: #fff; border: 1px solid #E6EAF0; border-radius: 14px; padding: 8px 10px 8px 8px; text-decoration: none; color: var(--ink); box-shadow: 0 2px 8px rgba(14, 26, 43, .05); transition: transform .15s, border-color .15s; position: relative; overflow: hidden; }
.gd-mc:hover { transform: translateY(-2px); border-color: #F3C79A; }
.gd-mc-img { flex: none; width: 60px; height: 60px; border-radius: 10px; overflow: hidden; background: #FFF4E6; display: grid; place-items: center; position: relative; }
.gd-mc-img svg { width: 100%; height: 100%; }
.gd-mc-b { min-width: 0; display: flex; flex-direction: column; gap: 2px; }
.gd-mc-b small { font-size: 11px; color: #9A4A06; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.gd-mc-b b { font-size: 13.5px; line-height: 1.4; font-weight: 600; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.gd-mc-p { position: absolute; left: 0; right: 0; bottom: 0; height: 4px; background: #F1E6D6; }
.gd-mc-p i { display: block; height: 100%; background: #E8791A; } .gd-mc-p.done i { background: #23946B; }
.gd-mq-q { flex: none; width: 36px; height: 36px; border-radius: 50%; background: #16263D; color: #ffd84d; font-weight: 800; display: grid; place-items: center; margin-left: 4px; }
.gd-mc-more { flex-basis: 150px; justify-content: center; flex-direction: column; align-items: flex-start; background: #FFF6EA; border-style: dashed; border-color: #F3C79A; padding-left: 16px; }
.gd-mc-more b { color: #E8791A; font-size: 15px; } .gd-mc-more small { color: #9A4A06; font-size: 12.5px; }
.gd-mine-h { display: flex; align-items: center; gap: 12px; font-size: 28px; margin: 10px 0 14px; }
.gd-mine-h span { display: flex; flex-direction: column; } .gd-mine-h small { font-size: 13px; font-weight: 500; color: var(--ink-3); }
.gd-mtabs { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; margin-bottom: 12px; }
.gd-mtabs button { flex: none; font: inherit; font-size: 14px; border: 1px solid #DCE1E8; background: #fff; color: var(--ink-2); border-radius: 999px; padding: 6px 14px; cursor: pointer; display: flex; gap: 8px; align-items: center; }
.gd-mtabs button b { font-size: 12px; background: #F1F3F6; border-radius: 999px; padding: 0 8px; color: var(--ink-3); }
.gd-mtabs button[aria-selected="true"] { background: #1f2a3a; border-color: #1f2a3a; color: #fff; } .gd-mtabs button[aria-selected="true"] b { background: #F08A24; color: #1b1006; }
.gd-mtools { display: flex; gap: 8px; margin-bottom: 14px; align-items: center; }
.gd-mtools .gd-search { flex: 1; display: block; position: relative; }
.gd-mtools .gd-search input { width: 100%; box-sizing: border-box; font: inherit; font-size: 14px; border: 1.5px solid #DCE1E8; border-radius: 10px; padding: 8px 12px; background: #fff; }
.gd-mtools select { font: inherit; font-size: 13.5px; border: 1.5px solid #DCE1E8; border-radius: 10px; padding: 8px; background: #fff; color: var(--ink); }
.gd-mempty { text-align: center; padding: 30px 10px; color: var(--ink-3); } .gd-mempty a { color: #E8791A; font-weight: 700; text-decoration: none; }
.gd-mine-lib { font-size: 13px; color: var(--ink-3); margin-top: 24px; } .gd-mine-lib a { color: #E8791A; }
.is-mine .gd-grid { display: grid; gap: 12px; }
@media (min-width: 1024px) { .is-mine { max-width: 1100px; } .is-mine .gd-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
html.gd-dark .gd-mc, html.gd-dark .gd-mtabs button, html.gd-dark .gd-mtools input, html.gd-dark .gd-mtools select { background: #131F32; border-color: #29384D; color: var(--ink); }
html.gd-dark .gd-mc-more { background: #1C2A40; border-color: #5A4528; } html.gd-dark .gd-mc-img { background: #1B2A40; }
html.gd-dark .gd-mtabs button[aria-selected="true"] { background: #F2A04A; color: #1b1006; } html.gd-dark .gd-mtabs button[aria-selected="true"] b { background: #1b1006; color: #F2A04A; }
html.gd-dark .gd-mc-p { background: #29384D; }
.gd-pub { font: inherit; font-size: 12px; font-weight: 700; border: 1.5px solid #E0B44A; background: #FFF7D6; color: #6b5000; border-radius: 999px; padding: 3px 10px; cursor: pointer; }
.gd-pub.on { border-color: #23946B; background: #E4F4EE; color: #17734f; }
.gd-lc .gd-pub { position: absolute; z-index: 6; top: 10px; left: 10px; }
@media (max-width: 1023.98px) { .gd-lc .gd-pub { left: 50px; } }
.gd-adminbar .gd-pub { margin-left: 8px; }
.gd-adminbar small { color: #8a6d1e; }
.gd-pubcat { margin-left: auto; display: flex; align-items: center; gap: 6px; font-size: 12.5px; font-weight: 600; color: var(--ink-3); }
.gd-sec > h2 { display: flex; align-items: center; flex-wrap: wrap; gap: 6px; }
.gd-pubcat button { font: inherit; font-size: 12px; border: 1px solid #DCE1E8; background: #fff; color: var(--ink-2); border-radius: 999px; padding: 2px 10px; cursor: pointer; }
.gd-pubcat button[data-on="1"] { border-color: #23946B; color: #17734f; }
html.gd-dark .gd-pub { background: #1C2A40; color: #F0D98A; } html.gd-dark .gd-pub.on { background: #12302A; color: #42B58A; }
html.gd-dark .gd-pubcat button { background: #131F32; border-color: #29384D; color: var(--ink-2); }
.gd-prob { margin: 4px 0 18px; }
.gd-prob h2 { display: flex; align-items: center; gap: 10px; font-size: 20px; margin: 0 0 10px; }
.gd-prob h2 span { display: flex; flex-direction: column; } .gd-prob h2 small { font-size: 13px; font-weight: 500; color: var(--ink-3); }
.gd-prob-g { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
@media (min-width: 720px) { .gd-prob-g { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.gd-prob-g button { display: flex; align-items: center; gap: 8px; text-align: left; font: inherit; font-size: 14px; font-weight: 600; color: var(--ink); background: #fff; border: 1.5px solid #E6DCC6; border-radius: 14px; padding: 10px 12px; cursor: pointer; box-shadow: 0 2px 0 #efe6d2; transition: transform .12s, border-color .12s, background .12s; line-height: 1.35; }
.gd-prob-g button span { font-size: 22px; flex: none; }
.gd-prob-g button:hover { transform: translateY(-2px); border-color: #F0A55A; }
.gd-prob-g button[aria-expanded="true"] { background: #FFF1E3; border-color: #E8791A; box-shadow: 0 2px 0 #f3c79a; }
.gd-prob-out { margin-top: 12px; background: #FFFaF3; border: 1.5px dashed #F3C79A; border-radius: 16px; padding: 12px; animation: gdPop2 .25s ease-out; }
@keyframes gdPop2 { from { opacity: 0; transform: translateY(-4px); } to { opacity: 1; transform: none; } }
.gd-prob-h { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; font-size: 14px; color: var(--ink-2); margin: 0 0 10px; }
.gd-prob-more { margin-left: auto; font: inherit; font-size: 13px; font-weight: 700; color: #E8791A; background: none; border: 0; cursor: pointer; }
.gd-prob-load { display: flex; align-items: center; gap: 10px; margin: 0; color: var(--ink-2); font-size: 14px; }
.gd-cta2 { display: flex; gap: 14px; align-items: center; background: linear-gradient(135deg, #16263D, #24395A); padding: 18px; border-radius: 18px; }
.gd-cta2 .gd-cta-m { flex: none; line-height: 0; }
.gd-cta2 p { margin: 0 0 4px; color: #C9D3E0; font-size: 14px; } .gd-cta2 .gd-cta-k { color: #fff; font-weight: 700; font-size: 16.5px; }
.gd-cta2 a { display: inline-block; margin-top: 8px; padding: 10px 18px; }
.gd-cta2 small { display: block; color: #8FA0B6; font-size: 12px; margin-top: 6px; }
@media (max-width: 520px) { .gd-cta2 { flex-direction: column; align-items: flex-start; } .gd-cta2 a { display: block; text-align: center; } }
.gd-ctamid { position: fixed; z-index: 45; left: 50%; bottom: calc(18px + env(safe-area-inset-bottom)); transform: translate(-50%, 140%); width: min(560px, calc(100vw - 20px)); box-sizing: border-box; display: flex; align-items: center; gap: 10px; background: #fff; border: 2px solid #F3C79A; border-radius: 18px; padding: 8px 10px; box-shadow: 0 14px 40px rgba(14, 26, 43, .22); transition: transform .35s cubic-bezier(.2, .9, .3, 1.2); }
.gd-ctamid.on { transform: translate(-50%, 0); }
.gd-ctamid > span { line-height: 0; flex: none; }
.gd-ctamid p { margin: 0; flex: 1; min-width: 0; font-size: 13.5px; line-height: 1.35; } .gd-ctamid p small { display: block; color: var(--ink-3); font-size: 12px; }
.gd-ctamid a { flex: none; background: #F08A24; color: #1b1006; font-weight: 700; font-size: 13.5px; text-decoration: none; border-radius: 10px; padding: 8px 12px; }
.gd-ctamid button { flex: none; border: 0; background: none; color: var(--ink-3); font-size: 15px; cursor: pointer; padding: 4px; }
@media (max-width: 520px) { .gd-ctamid a { padding: 7px 9px; font-size: 12.5px; } .gd-ctamid > span { display: none; } }
html.gd-dark .gd-prob-g button { background: #131F32; border-color: #29384D; box-shadow: 0 2px 0 #060B14; } html.gd-dark .gd-prob-g button[aria-expanded="true"] { background: #1C2A40; border-color: #F2A04A; }
html.gd-dark .gd-prob-out { background: #10161F; border-color: #5A4528; }
html.gd-dark .gd-ctamid { background: #131F32; border-color: #5A4528; color: var(--ink); }
.gd-vd { display: inline-block; font-weight: 800; font-size: .92em; border-radius: 8px; padding: 1px 9px; margin-right: 7px; vertical-align: 1px; white-space: nowrap; }
.gd-vd.ok { background: #DDF3E8; color: #17734f; } .gd-vd.no { background: #FBE3E5; color: #B3303B; } .gd-vd.must { background: #FFEFD6; color: #9A4A06; } .gd-vd.free { background: #E4EEFB; color: #1d4f91; }
html.gd-dark .gd-vd.ok { background: #12302A; color: #42B58A; } html.gd-dark .gd-vd.no { background: #3A1A1F; color: #FF9AA3; } html.gd-dark .gd-vd.must { background: #2E2210; color: #F2B66A; } html.gd-dark .gd-vd.free { background: #142338; color: #8DBBF2; }
@media (max-width: 1023.98px) {
  .gd-q { font-size: 16px; line-height: 1.55; }
  .gd-a { font-size: 15.5px; line-height: 1.78; padding: 10px 12px; }
  .gd-sum li { font-size: 15.5px; line-height: 1.75; margin: 3px 0; }
  .gd-h2 { font-size: 20px; scroll-margin-top: 110px; }
}
.gd-a { color: #33415A; text-wrap: pretty; } .gd-q { text-wrap: pretty; } .gd-sum li { text-wrap: pretty; }
html.gd-dark .gd-a { color: #C3CCD8; }
.gd-stick { position: fixed; left: 0; right: 0; z-index: 19; display: flex; align-items: center; gap: 8px; padding: 7px clamp(16px, 4vw, 40px); background: rgba(255, 255, 255, .94); -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px); border-bottom: 1px solid #E6EAF0; font-size: 14px; font-weight: 700; color: #14202E; transform: translateY(-110%); opacity: 0; transition: transform .2s, opacity .2s; pointer-events: none; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.gd-stick.on { transform: none; opacity: 1; }
.gd-stick span { flex: none; min-width: 22px; height: 22px; border-radius: 50%; background: #0E1A2B; color: #fff; font-size: 12px; display: grid; place-items: center; }
@media (min-width: 1024px) { .gd-stick { display: none; } }
html.gd-dark .gd-stick { background: rgba(11, 18, 32, .94); border-color: #29384D; color: var(--ink); } html.gd-dark .gd-stick span { background: #F2A04A; color: #1b1006; }
.gd-skel i { display: block; height: 14px; border-radius: 7px; margin: 10px 0; background: linear-gradient(90deg, #E9ECF1 25%, #F4F6F9 50%, #E9ECF1 75%); background-size: 200% 100%; animation: gdSk 1.2s linear infinite; }
.gd-skel i.big { height: 26px; } .gd-skel .w30 { width: 30%; } .gd-skel .w40 { width: 40%; } .gd-skel .w50 { width: 50%; } .gd-skel .w60 { width: 60%; } .gd-skel .w70 { width: 70%; } .gd-skel .w80 { width: 80%; } .gd-skel .w90 { width: 90%; }
.gd-skel .cv { display: flex; gap: 14px; align-items: center; background: #FBF6EC; border-radius: 16px; padding: 14px; margin: 10px 0 16px; } .gd-skel .cv > div { flex: 1; }
.gd-skel .art { width: 130px; height: 140px; border-radius: 12px; flex: none; margin: 0; }
.gd-skel .box { background: #fff; border: 2px solid #EEE7D8; border-radius: 16px; padding: 8px 16px; margin: 12px 0; min-height: 40px; } .gd-skel .box.tall { height: 170px; }
@keyframes gdSk { to { background-position: -200% 0; } }
html.gd-dark .gd-skel i { background: linear-gradient(90deg, #1B2A40 25%, #22324A 50%, #1B2A40 75%); background-size: 200% 100%; } html.gd-dark .gd-skel .cv { background: #131F32; } html.gd-dark .gd-skel .box { background: #131F32; border-color: #29384D; }
.gd-rv { opacity: 0; transform: translateY(14px); transition: opacity .5s ease, transform .5s ease; } .gd-rv.in { opacity: 1; transform: none; }
.gd-fin { display: flex; align-items: center; gap: 16px; margin: 28px 0 10px; padding: 18px 20px; border-radius: 20px; background: radial-gradient(circle at 15% 50%, #FFF4C9, transparent 55%), linear-gradient(135deg, #FFF6E8, #FFE3C4); border: 2px solid #F3C79A; opacity: 0; transform: translateY(16px) scale(.98); transition: opacity .45s, transform .45s cubic-bezier(.2, .9, .3, 1.3); }
.gd-fin.on { opacity: 1; transform: none; }
.gd-fin-m { flex: none; line-height: 0; }
.gd-fin h2 { margin: 0 0 4px; font-size: 22px; color: #14202E; } .gd-fin p { margin: 0; color: #5a4a30; font-size: 15px; }
.gd-fin-b { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
.gd-fin-b button { font: inherit; font-size: 14px; font-weight: 700; border: 1.5px solid #E6CBA2; background: #fff; color: #5a3a10; border-radius: 12px; padding: 8px 14px; cursor: pointer; }
.gd-fin-b button.p { background: #F08A24; border-color: #F08A24; color: #1b1006; }
@media (max-width: 520px) { .gd-fin { flex-direction: column; text-align: center; } .gd-fin-b { justify-content: center; } }
html.gd-dark .gd-fin { background: linear-gradient(135deg, #1C2A40, #1C2A40); border-color: #5A4528; } html.gd-dark .gd-fin h2 { color: #FFE9C7; } html.gd-dark .gd-fin p { color: #E0C49A; } html.gd-dark .gd-fin-b button { background: #131F32; color: var(--ink); border-color: #5A4528; } html.gd-dark .gd-fin-b button.p { background: #F2A04A; color: #1b1006; }
.gd-mstats { display: flex; flex-wrap: wrap; gap: 10px; margin: 0 0 16px; }
.gd-ms-k { flex: 1 1 90px; background: #fff; border: 1px solid #E6EAF0; border-radius: 14px; padding: 10px 14px; } .gd-ms-k b { display: block; font-size: 26px; color: #E8791A; line-height: 1.2; } .gd-ms-k small { color: var(--ink-3); font-size: 12.5px; }
.gd-ms-b { flex: 2 1 240px; display: flex; align-items: center; gap: 12px; background: linear-gradient(135deg, #FFF6E8, #FFE7CC); border: 1px solid #F3C79A; border-radius: 14px; padding: 10px 14px; } .gd-ms-b > span { font-size: 34px; } .gd-ms-b p { margin: 0; } .gd-ms-b b { display: block; font-size: 16px; } .gd-ms-b small { color: #8a5a1e; font-size: 12.5px; }
.gd-ms-c { flex: 1 1 100%; display: flex; flex-wrap: wrap; gap: 6px; } .gd-ms-c span { font-size: 12.5px; background: #F1F3F6; border-radius: 999px; padding: 3px 10px; color: var(--ink-2); } .gd-ms-c b { color: #E8791A; }
html.gd-dark .gd-ms-k { background: #131F32; border-color: #29384D; } html.gd-dark .gd-ms-b { background: linear-gradient(135deg, #1C2A40, #1C2A40); border-color: #5A4528; } html.gd-dark .gd-ms-b small { color: #E0B878; } html.gd-dark .gd-ms-c span { background: #1B2A40; }
@media (prefers-reduced-motion: reduce) { .gd-rv { opacity: 1 !important; transform: none !important; } .gd-fin { transition: none; } .gd-skel i { animation: none; } }
.gd-msearch { margin: 0 0 8px; } .gd-msearch .gd-search { display: block; position: relative; }
.gd-msearch input { width: 100%; box-sizing: border-box; font: inherit; font-size: 16px; border: 1.5px solid #DCE1E8; border-radius: 12px; padding: 10px 12px 10px 38px; background: #fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' fill='none' stroke='%2378859a' stroke-width='2' stroke-linecap='round'%3E%3Ccircle cx='7' cy='7' r='5'/%3E%3Cpath d='M11 11l4 4'/%3E%3C/svg%3E") 13px 50% no-repeat; }
.gd-msearch input:focus { outline: none; border-color: #E8791A; box-shadow: 0 0 0 3px rgba(232, 121, 26, .15); }
@media (min-width: 1024px) { .gd-msearch { display: none; } }
.gd-hot { display: flex; gap: 6px; align-items: center; overflow-x: auto; padding: 2px 0 10px; font-size: 13px; color: var(--ink-3); }
.gd-hot span { flex: none; } .gd-hot button { flex: none; font: inherit; font-size: 13px; border: 1px dashed #E0C49A; background: #FFFaF3; color: #8a5a1e; border-radius: 999px; padding: 3px 11px; cursor: pointer; }
.gd-hot button:hover { border-style: solid; border-color: #E8791A; }
.gd-loose { font-size: 13.5px; color: #8a5a1e; background: #FFF6EA; border-radius: 10px; padding: 8px 12px; }
.gd-remind { font: inherit; font-size: 12.5px; font-weight: 700; border: 1.5px solid #BFD3F2; color: #1d4f91; background: #EEF5FF; border-radius: 999px; padding: 3px 12px; cursor: pointer; }
.gd-ans > .gd-remind { margin-top: 8px; }
.gd-rm-q { font-weight: 600; margin: 4px 0 10px; } .gd-rm-span, .gd-rm-due { margin: 6px 0; } .gd-rm-due b { color: #E8791A; font-size: 18px; }
.gd-rm-pick { display: flex; flex-direction: column; gap: 6px; margin: 6px 0 10px; } .gd-rm-pick label { display: flex; gap: 8px; align-items: center; }
.gd-rm-d { display: flex; align-items: center; gap: 10px; margin: 8px 0; } .gd-rm-d input { font: inherit; font-size: 16px; border: 1.5px solid #DCE1E8; border-radius: 10px; padding: 6px 10px; }
.gd-rm-note { font-size: 12.5px; color: var(--ink-3); margin: 12px 0 0; }
.gd-remsheet .gd-sbtns .p, .gd-remsheet [data-ics] { background: #F08A24; border-color: #F08A24; color: #1b1006; font-weight: 700; cursor: pointer; }
.gd-vote { margin: 22px 0 8px; text-align: center; background: #fff; border: 1.5px solid #E6EAF0; border-radius: 18px; padding: 16px; }
.gd-vote h3 { margin: 0 0 10px; font-size: 17px; }
.gd-vote-b { display: flex; justify-content: center; gap: 10px; }
.gd-vote-b button { font: inherit; font-size: 15px; font-weight: 700; border: 1.5px solid #DCE1E8; background: #fff; border-radius: 12px; padding: 8px 18px; cursor: pointer; transition: transform .12s; }
.gd-vote-b button:hover { transform: translateY(-2px); } .gd-vote-b button[aria-pressed="true"] { background: #FFF1E3; border-color: #E8791A; color: #9A4A06; }
.gd-vote-why { margin-top: 10px; display: flex; flex-wrap: wrap; gap: 6px; justify-content: center; align-items: center; font-size: 13px; color: var(--ink-3); }
.gd-vote-why button { font: inherit; font-size: 13px; border: 1px solid #DCE1E8; background: #F7F8FA; border-radius: 999px; padding: 3px 11px; cursor: pointer; }
.gd-vote-ty { margin: 10px 0 0; font-size: 13.5px; color: #17734f; } .gd-vote-s { margin: 8px 0 0; font-size: 13px; color: var(--ink-3); }
html.gd-dark .gd-msearch input, html.gd-dark .gd-rm-d input { background-color: #131F32; border-color: #29384D; color: var(--ink); }
html.gd-dark .gd-hot button, html.gd-dark .gd-loose { background: #1C2A40; border-color: #5A4528; color: #E0B878; }
html.gd-dark .gd-remind { background: #142338; border-color: #2A4A78; color: #8DBBF2; }
html.gd-dark .gd-vote, html.gd-dark .gd-vote-b button, html.gd-dark .gd-vote-why button { background: #131F32; border-color: #29384D; color: var(--ink); }
html.gd-dark .gd-vote-b button[aria-pressed="true"] { background: #1C2A40; border-color: #F2A04A; color: #F2A04A; }
.gd-auditbar { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin-top: 6px; }
.gd-auditbar button { font: inherit; font-size: 12.5px; border: 1px solid #E0C97A; background: #fff; border-radius: 999px; padding: 2px 10px; cursor: pointer; color: #5a4600; }
.gd-auditbar button[aria-pressed="true"] { background: #1f2a3a; color: #fff; border-color: #1f2a3a; }
.gd-audit { margin-top: 8px; background: #fff; border: 1px solid #F0E2A8; border-radius: 10px; padding: 6px 10px; color: var(--ink-2); }
.gd-audit summary { cursor: pointer; font-weight: 700; color: #5a4600; }
.gd-audit ul { margin: 6px 0; padding-left: 18px; font-size: 13px; line-height: 1.55; } .gd-audit li { margin: 4px 0; } .gd-audit li.lv-red { color: #9b1c27; }
.gd-audit a { color: #1d4f91; } .gd-audit small { color: var(--ink-3); }
.gd-item.gd-flagged.lv-red { box-shadow: 0 0 0 3px rgba(207, 70, 81, .45), 0 3px 0 #efe6d2; } .gd-item.gd-flagged.lv-yellow { box-shadow: 0 0 0 3px rgba(224, 180, 74, .5), 0 3px 0 #efe6d2; }
html.gd-dark .gd-audit, html.gd-dark .gd-auditbar button { background: #131F32; border-color: #5A4A22; color: var(--ink-2); } html.gd-dark .gd-audit summary { color: #F0D98A; } html.gd-dark .gd-audit li.lv-red { color: #FF9AA3; } html.gd-dark .gd-audit a { color: #8DBBF2; }
/* ===== ท้ายเรื่อง: จุดระวัง · การ์ดอ่านจบ · ให้คะแนน (ปรับให้สวยขึ้น) ===== */
.gd-flags { background: #fff; border: 1.5px solid #F3D3D6; border-radius: 18px; padding: 6px; display: grid; gap: 4px; }
.gd-flags .gd-flag { display: flex; gap: 12px; align-items: flex-start; margin: 0; background: transparent; border: 0; border-radius: 12px; padding: 12px 14px; font-size: inherit; }
.gd-flags .gd-flag + .gd-flag { border-top: 1px dashed #F1D9DB; border-radius: 0 0 12px 12px; }
.gd-flag-i { flex: none; width: 26px; height: 26px; border-radius: 50%; background: #FCEBEC; color: #C23845; font-weight: 800; font-size: 13px; display: grid; place-items: center; margin-top: 1px; }
.gd-flags .gd-flag b { display: block; color: #9B1C27; font-weight: 700; font-size: 1.02em; line-height: 1.45; }
.gd-flags .gd-flag small { display: inline-block; margin-top: 4px; font-size: 12.5px; color: #8A5A5F; background: #FBF1F2; border-radius: 999px; padding: 1px 10px; }
html.gd-dark .gd-flags { background: #131F32; border-color: #3A2328; }
html.gd-dark .gd-flags .gd-flag { background: transparent; border-color: transparent; } html.gd-dark .gd-flags .gd-flag + .gd-flag { border-top-color: #2E2329; }
html.gd-dark .gd-flag-i { background: #3A1A1F; color: #FF9AA3; } html.gd-dark .gd-flags .gd-flag b { color: #FFB3B9; } html.gd-dark .gd-flags .gd-flag small { background: #241A20; color: #D7A7AC; }
.gd-fin { position: relative; overflow: hidden; padding: 22px 24px; gap: 20px; border-radius: 22px; border: 0;
  background: radial-gradient(circle at 12% 30%, rgba(255, 214, 102, .55), transparent 40%), radial-gradient(circle at 92% 110%, rgba(240, 138, 36, .35), transparent 45%), linear-gradient(135deg, #FFF8EC, #FFE6C9);
  box-shadow: 0 12px 30px rgba(180, 90, 12, .14), inset 0 0 0 1.5px rgba(240, 138, 36, .35); }
.gd-fin::before { content: ""; position: absolute; inset: 0; pointer-events: none; opacity: .55;
  background-image: radial-gradient(circle, #F08A24 0 2px, transparent 2.6px), radial-gradient(circle, #23946B 0 1.6px, transparent 2.2px), radial-gradient(circle, #E65A7A 0 1.6px, transparent 2.2px);
  background-size: 90px 70px, 120px 90px, 150px 110px; background-position: 10px 12px, 50px 40px, 80px 20px; }
.gd-fin > * { position: relative; }
.gd-fin-m { width: 124px; height: 124px; border-radius: 50%; display: grid; place-items: center; background: radial-gradient(circle, #fff 55%, rgba(255, 255, 255, 0) 70%); }
.gd-fin-k { display: inline-block; font-size: 12px; font-weight: 700; letter-spacing: .04em; color: #B45A0C; background: rgba(255, 255, 255, .75); border-radius: 999px; padding: 2px 10px; }
.gd-fin h2 { font-size: 26px; margin: 4px 0 6px; }
.gd-fin-s { display: flex; flex-wrap: wrap; gap: 6px; } .gd-fin-s span { font-size: 13.5px; color: #5a4a30; background: rgba(255, 255, 255, .7); border-radius: 999px; padding: 3px 11px; } .gd-fin-s span:empty { display: none; }
@media (max-width: 520px) { .gd-fin-s { justify-content: center; } .gd-fin h2 { font-size: 24px; } }
.gd-fin-b button { border-radius: 999px; padding: 9px 16px; box-shadow: 0 2px 0 rgba(120, 70, 10, .12); transition: transform .12s; } .gd-fin-b button:hover { transform: translateY(-2px); }
html.gd-dark .gd-fin { background: radial-gradient(circle at 12% 30%, rgba(242, 160, 74, .28), transparent 42%), radial-gradient(circle at 95% 110%, rgba(242, 160, 74, .08), transparent 45%), linear-gradient(135deg, #131F32, #131F32); box-shadow: 0 12px 30px rgba(0, 0, 0, .35), inset 0 0 0 1.5px rgba(242, 160, 74, .35); }
html.gd-dark .gd-fin::before { opacity: .35; } html.gd-dark .gd-fin-m { background: radial-gradient(circle, rgba(255, 233, 199, .18) 55%, transparent 70%); }
html.gd-dark .gd-fin h2 { color: #FFF2DE; } html.gd-dark .gd-fin-k { background: rgba(242, 160, 74, .18); color: #F6B26B; } html.gd-dark .gd-fin-s span { background: rgba(255, 255, 255, .08); color: #E6D3B8; }
html.gd-dark .gd-fin-b button { background: rgba(255, 255, 255, .06); border-color: rgba(255, 255, 255, .14); color: #F3E6D3; } html.gd-dark .gd-fin-b button.p { background: #F2A04A; border-color: #F2A04A; color: #1b1006; }
.gd-vote { border-radius: 20px; padding: 18px; background: #fff; border: 1.5px solid #E6EAF0; }
.gd-vote.in-fin { margin-top: -6px; border-top-left-radius: 0; border-top-right-radius: 0; border-style: dashed; border-color: #F3C79A; background: #FFFCF7; }
.gd-vote-b button { border-radius: 999px; padding: 10px 22px; min-width: 130px; box-shadow: 0 2px 0 #E6EAF0; }
.gd-vote-b button[aria-pressed="true"] { box-shadow: 0 0 0 3px rgba(240, 138, 36, .25); }
.gd-vote-s { opacity: .8; }
html.gd-dark .gd-vote { background: #101A2B; border-color: #22324A; } html.gd-dark .gd-vote.in-fin { background: #151C2C; border-color: #5A4528; }
html.gd-dark .gd-vote-b button { background: #1B2A40; border-color: #29384D; box-shadow: none; }
.gd-cta2 { position: relative; overflow: hidden; border-radius: 22px; box-shadow: 0 14px 34px rgba(14, 26, 43, .22); }
.gd-cta2::after { content: ""; position: absolute; right: -60px; top: -60px; width: 220px; height: 220px; border-radius: 50%; background: radial-gradient(circle, rgba(240, 138, 36, .35), transparent 65%); pointer-events: none; }
.gd-cta2 a { border-radius: 999px; box-shadow: 0 6px 16px rgba(240, 138, 36, .35); }
html.gd-dark .gd-cta.gd-cta2 { background: linear-gradient(135deg, #16263D, #22385A); border: 1px solid #2C4266; }
/* ===== สารบัญข้าง (สวยขึ้น) ===== */
@media (min-width: 1024px) {
  .gd-toc { background: #fff; border: 1px solid #E8E1D2; border-radius: 18px; padding: 14px 12px 12px; box-shadow: 0 10px 28px rgba(14, 26, 43, .08); font-size: 14px; }
  .gd-toc-h { display: flex; align-items: center; gap: 8px; padding: 0 4px; }
  .gd-toc-h > div { flex: 1; min-width: 0; } .gd-toc-h b { display: block; margin: 0; font-size: 15px; color: #14202E; letter-spacing: 0; }
  .gd-toc-h small { display: block; font-size: 11.5px; color: #8a7a5c; white-space: nowrap; }
  .gd-toc-m { line-height: 0; flex: none; }
  .gd-toc-p { flex: none; min-width: 38px; text-align: center; font-size: 12px; font-weight: 800; color: #B45A0C; background: #FFF1E3; border-radius: 999px; padding: 2px 8px; }
  .gd-toc.fin .gd-toc-p { background: #DDF3E8; color: #17734f; }
  .gd-toc-bar { height: 4px; border-radius: 4px; background: #F3EDE2; margin: 10px 4px 8px; overflow: hidden; } .gd-toc-bar i { display: block; height: 100%; width: 0; background: linear-gradient(90deg, #f6b26b, #e8791a); transition: width .2s; }
  .gd-toc.fin .gd-toc-bar i { background: #23946B; }
  .gd-toc ol { list-style: none; margin: 0; padding: 0; position: relative; }
  .gd-toc ol::before { content: ""; position: absolute; left: 17px; top: 14px; bottom: 14px; width: 2px; background: #EFE7D8; }
  .gd-toc a { display: flex; align-items: flex-start; gap: 10px; padding: 7px 8px; border: 0; border-radius: 12px; color: #5b5140; text-decoration: none; position: relative; line-height: 1.4; }
  .gd-toc a .n { flex: none; width: 20px; height: 20px; margin-top: 1px; border-radius: 50%; display: grid; place-items: center; font-size: 11px; font-weight: 800; background: #fff; color: #8a7a5c; box-shadow: 0 0 0 2px #E6DCC6; position: relative; z-index: 1; transition: background .2s, color .2s, box-shadow .2s; }
  .gd-toc a.flag .n { color: #C23845; box-shadow: 0 0 0 2px #F3C6CA; }
  .gd-toc a:hover { background: #FBF6EA; color: #1f2a3a; }
  .gd-toc a.done .n { background: #E8791A; color: #fff; box-shadow: 0 0 0 2px #E8791A; font-size: 0; }
  .gd-toc a.done .n::after { content: "✓"; font-size: 11px; }
  .gd-toc a.on { background: #FFF1E3; color: #14202E; font-weight: 700; border: 0; }
  .gd-toc a.on .n { background: #14202E; color: #fff; box-shadow: 0 0 0 3px rgba(232, 121, 26, .45); }
  .gd-toc-top { display: block; width: 100%; margin-top: 8px; font: inherit; font-size: 12.5px; color: #8a7a5c; background: none; border: 1px dashed #E6DCC6; border-radius: 10px; padding: 6px; cursor: pointer; }
  .gd-toc-top:hover { color: #E8791A; border-color: #F0A55A; }
  html.gd-dark .gd-toc { background: #101A2B; border-color: #22324A; box-shadow: 0 10px 28px rgba(0, 0, 0, .3); }
  html.gd-dark .gd-toc-h b { color: #F1F5F9; } html.gd-dark .gd-toc-h small { color: #8C9AAF; }
  html.gd-dark .gd-toc-p { background: #1C2A40; color: #F2A04A; } html.gd-dark .gd-toc.fin .gd-toc-p { background: #12302A; color: #42B58A; }
  html.gd-dark .gd-toc-bar, html.gd-dark .gd-toc ol::before { background: #22324A; }
  html.gd-dark .gd-toc a { color: #A8B5C7; } html.gd-dark .gd-toc a:hover { background: #172233; color: #fff; }
  html.gd-dark .gd-toc a .n { background: #101A2B; color: #8C9AAF; box-shadow: 0 0 0 2px #29384D; }
  html.gd-dark .gd-toc a.on { background: #1C2A40; color: #fff; } html.gd-dark .gd-toc a.on .n { background: #F2A04A; color: #1b1006; }
  html.gd-dark .gd-toc a.done .n { background: #F2A04A; box-shadow: 0 0 0 2px #F2A04A; color: #1b1006; }
  html.gd-dark .gd-toc a.flag .n { color: #FF9AA3; box-shadow: 0 0 0 2px #4E2329; }
  html.gd-dark .gd-toc-top { border-color: #29384D; color: #8C9AAF; }
}
/* ===== แผงค้นหา/หมวด หน้ารวม (สวยขึ้น) ===== */
.gd-side-hero, .gd-side-hot, .gd-side-mine { display: none; }
.gd-hot { padding-top: 6px; line-height: 1.6; }
@media (min-width: 1024px) {
  .gd-lay { grid-template-columns: 252px minmax(0, 1fr); }
  .gd-main.is-list > .gd-hot { display: none; }
  .gd-side { gap: 3px; padding: 14px 12px; border-radius: 20px; border-color: #E8E1D2; box-shadow: 0 10px 28px rgba(14, 26, 43, .07); top: 80px; max-height: calc(100vh - 100px); overflow: auto; scrollbar-width: thin; }
  .gd-side > * { flex-shrink: 0; } /* จอโน้ตบุ๊กเตี้ย: กันแถวหมวดถูกบีบจนตัวหนังสือซ้อน ให้เลื่อนในกล่องแทน */
  .gd-side-c { min-height: 46px; }
  .gd-side-hero { display: flex; align-items: center; gap: 8px; padding: 2px 4px 10px; } .gd-side-hero svg { flex: none; }
  .gd-side-hero p { margin: 0; line-height: 1.3; } .gd-side-hero b { display: block; font-size: 15px; } .gd-side-hero small { font-size: 12px; color: var(--ink-3); }
  .gd-side .gd-search input { border-radius: 12px; padding-top: 10px; padding-bottom: 10px; }
  .gd-side-hot { display: flex; flex-wrap: wrap; gap: 5px; margin: 8px 0 4px; line-height: 1.6; }
  .gd-side-hot button { font: inherit; font-size: 12px; border: 1px dashed #E0C49A; background: #FFFaF3; color: #8a5a1e; border-radius: 999px; padding: 2px 9px; cursor: pointer; }
  .gd-side-hot button:hover { border-style: solid; border-color: #E8791A; }
  .gd-side-h { margin: 12px 4px 4px; font-size: 12px; font-weight: 700; letter-spacing: .04em; color: #9a8a6c; }
  .gd-side-c { position: relative; overflow: hidden; display: flex; align-items: center; gap: 10px; padding: 8px 10px; border-radius: 12px; line-height: 1.35; }
  .gd-side-c .ic { flex: none; width: 32px; height: 32px; border-radius: 10px; display: grid; place-items: center; font-size: 17px; background: #F6F2EA; transition: transform .15s; }
  .gd-side-c:hover .ic { transform: scale(1.08) rotate(-4deg); }
  .gd-side-c .nm { flex: 1; min-width: 0; display: flex; flex-direction: column; }
  .gd-side-c .nm small { font-size: 11px; color: #23946B; font-weight: 600; }
  .gd-side-c b { flex: none; }
  .gd-side-c .pg { position: absolute; left: 10px; bottom: 3px; height: 2px; border-radius: 2px; background: #23946B; opacity: .55; max-width: calc(100% - 20px); }
  .gd-side-c.on { background: linear-gradient(90deg, #FFF1E3, #FFF8F0); box-shadow: inset 3px 0 0 #E8791A; }
  .gd-side-c.on .ic { background: #fff; box-shadow: 0 2px 6px rgba(232, 121, 26, .25); }
  .gd-side-mine { display: flex; align-items: center; gap: 10px; margin-top: 10px; padding: 10px 12px; border-radius: 14px; text-decoration: none; color: var(--ink); background: linear-gradient(135deg, #FFF6E8, #FFE7CC); border: 1px solid #F3C79A; }
  .gd-side-mine > span:first-child { font-size: 20px; } .gd-side-mine > span:nth-child(2) { flex: 1; font-weight: 700; font-size: 14px; display: flex; flex-direction: column; }
  .gd-side-mine small { font-weight: 500; font-size: 11.5px; color: #8a5a1e; } .gd-side-mine em { font-style: normal; color: #E8791A; font-size: 20px; }
  .gd-side-mine:hover { border-color: #E8791A; }
  html.gd-dark .gd-side { background: #101A2B; border-color: #22324A; box-shadow: 0 10px 28px rgba(0, 0, 0, .3); }
  html.gd-dark .gd-side-c .ic { background: #1B2A40; } html.gd-dark .gd-side-c.on { background: linear-gradient(90deg, #1C2A40, #18202D); } html.gd-dark .gd-side-c.on .ic { background: #1C2A40; box-shadow: none; }
  html.gd-dark .gd-side-c .nm small { color: #42B58A; } html.gd-dark .gd-side-h { color: #8C9AAF; }
  html.gd-dark .gd-side-hot button { background: #1C2A40; border-color: #5A4528; color: #E0B878; }
  html.gd-dark .gd-side-mine { background: linear-gradient(135deg, #1C2A40, #1C2A40); border-color: #5A4528; color: var(--ink); } html.gd-dark .gd-side-mine small { color: #E0B878; }
}
/* ===== แถบบน + เมนูย่อย (สวยขึ้น) ===== */
.lb-top { background: linear-gradient(180deg, #0E1A2B, #12203A) !important; }
.lb-mark { width: 34px; height: 34px; border-radius: 10px; background: linear-gradient(145deg, #FFB25C, #EE7A12); box-shadow: 0 4px 12px rgba(240, 138, 36, .35), inset 0 1px 0 rgba(255, 255, 255, .45); font-size: 19px; transition: transform .2s; }
.lb-brand:hover .lb-mark { transform: rotate(-6deg) scale(1.05); }
.lb-name b { font-size: 17px; letter-spacing: .01em; color: #fff; }
.gd-nv-tag { display: inline-block; margin-left: 2px; font-size: 12.5px; font-weight: 700; color: #1b1006; background: #FFD7A8; border-radius: 999px; padding: 1px 10px; vertical-align: 2px; }
.lb-back { background: rgba(255, 255, 255, .06); border-color: rgba(255, 255, 255, .14) !important; border-radius: 999px !important; padding: 6px 14px !important; transition: background .15s, border-color .15s; }
.lb-back:hover { background: #F08A24 !important; border-color: #F08A24 !important; color: #1b1006 !important; }
.gd-subnav { gap: 6px !important; padding: 8px clamp(12px, 4vw, 40px) !important; background: #16263D !important; border-bottom: 1px solid rgba(255, 255, 255, .06); overflow-x: auto; scrollbar-width: none; }
.gd-subnav::-webkit-scrollbar { display: none; }
.gd-subnav a { display: inline-flex; align-items: center; gap: 6px; flex: none; padding: 6px 14px 6px 10px !important; border-radius: 999px; color: #B3BDCB !important; font-size: 14px; transition: background .15s, color .15s; box-shadow: none !important; }
.gd-subnav a:hover { background: rgba(255, 255, 255, .07); color: #fff !important; }
.gd-subnav a[aria-current="page"] { background: #fff; color: #14202E !important; font-weight: 700; box-shadow: 0 2px 10px rgba(0, 0, 0, .25) !important; }
.gd-nv-i { font-size: 15px; line-height: 1; }
.gd-nv-n { min-width: 18px; height: 18px; padding: 0 5px; box-sizing: border-box; border-radius: 999px; background: #F08A24; color: #1b1006; font-size: 11px; font-weight: 800; display: inline-grid; place-items: center; }
.gd-theme { flex: none; border-radius: 999px !important; background: rgba(255, 255, 255, .06) !important; border-color: rgba(255, 255, 255, .14) !important; padding: 5px 12px !important; }
.gd-theme:hover { border-color: #F08A24 !important; color: #fff !important; }
html.gd-dark .lb-top { background: linear-gradient(180deg, #08101C, #0B1220) !important; }
html.gd-dark .gd-subnav { background: #0E1828 !important; }
html.gd-dark .gd-subnav a[aria-current="page"] { background: #F2A04A; color: #1b1006 !important; }
@media (max-width: 520px) { .gd-subnav a { padding: 5px 11px 5px 8px !important; font-size: 13.5px; } .gd-nv-tag { font-size: 11.5px; padding: 1px 8px; } }
@media (prefers-reduced-motion: reduce) { .gd-ctamid { transition: none; } }

/* มือถือ: แถบอ่านคืบหน้าไม่ลอยทับเนื้อหา — ตอนแถบล่างโผล่ใช้เส้นบนขอบแถบล่าง ตอนแถบล่างหลบเหลือเส้นบางชิดขอบจอ ไม่มีน้องม้วนเดิน */
@media (max-width: 1023px) {
  .gd-prog { height: 3px; padding-bottom: 0; background: transparent; transition: opacity .2s; }
  .gd-prog i { height: 3px; }
  .gd-prog-m { display: none; }
  .gd-prog-say { right: 50%; transform: translate(50%, 6px); bottom: calc(14px + env(safe-area-inset-bottom)); }
  .gd-prog.done .gd-prog-say { transform: translate(50%, 0); }
  body.gd-has-dock:not(.gd-tuck) .gd-prog i { opacity: 0; }
  body.gd-has-dock:not(.gd-tuck) .gd-prog-say { bottom: calc(80px + env(safe-area-inset-bottom)); }
  .gd-dock::before { content: ''; position: absolute; left: 16px; right: 16px; top: -1px; height: 3px; border-radius: 3px; background: linear-gradient(90deg, #f6b26b, #d9731a); transform-origin: left center; transform: scaleX(var(--gd-p, 0)); pointer-events: none; }
}

/* ปกการ์ดแบบ "ปกติ" บนมือถือ: กรอบโค้งลอยในพื้นพาสเทล มีแสง/เงาให้มีมิติ · น้องม้วนไม่โดนป้ายบัง · ดาว/ป้ายสถานะเล็กลงไม่ทับรูป */
@media (max-width: 1023.98px) {
  html body .gd-grid:not(.gd-ed) .gd-lc-img { flex: 0 0 124px; background: radial-gradient(120% 80% at 30% 15%, #fffaf0 0%, #f6ecdd 55%, #ead9c2 100%); }
  html.gd-dark body .gd-grid:not(.gd-ed) .gd-lc-img { background: radial-gradient(120% 80% at 30% 15%, #2b3d58 0%, #1d2c44 60%, #16233a 100%); }
  html body .gd-grid:not(.gd-ed) .gd-lc-frame { inset: 10px 10px 34px 10px; border-radius: 16px; overflow: hidden; box-shadow: 0 0 0 2.5px rgba(255,255,255,.75), 0 10px 18px -8px rgba(40,20,0,.35); transform: rotate(-1.2deg); }
  html body .gd-grid:not(.gd-ed) .gd-lc:nth-child(even) .gd-lc-frame { transform: rotate(1.2deg); }
  html body .gd-grid:not(.gd-ed) .gd-lc-frame > svg { width: 100%; height: 100%; }
  html body .gd-grid:not(.gd-ed) .gd-lc-frame::after { content: ''; position: absolute; inset: 0; border-radius: inherit; background: linear-gradient(160deg, rgba(255,255,255,.35), rgba(255,255,255,0) 40%); pointer-events: none; }
  html body .gd-grid:not(.gd-ed) .gd-lc-mz { left: auto; right: 2px; bottom: 2px; z-index: 3; }
  html body .gd-grid:not(.gd-ed) .gd-lc-mz svg { width: 58px; height: 58px; }
  html body .gd-grid:not(.gd-ed) .gd-lcstar { top: 14px; left: 14px; width: 28px; height: 28px; font-size: 15px; background: rgba(255,255,255,.88); color: #8a7a60; box-shadow: 0 2px 6px rgba(0,0,0,.15); }
  html.gd-dark body .gd-grid:not(.gd-ed) .gd-lcstar { background: rgba(19,31,50,.82); color: #c8d2e0; }
  html body .gd-grid:not(.gd-ed) .gd-lc-img ~ .gd-pub, html body .gd-grid:not(.gd-ed) .gd-lc .gd-pub { font-size: 10.5px; padding: 1px 7px; }
}

/* ปกการ์ด (ปกติ/มือถือ) รอบ 2: ภาพเดียวกันเบลอเป็นแสงสีด้านหลัง · เทปวาชิแปะมุมกรอบ (สีตามลำดับการ์ด) · ประกายดาวเล็ก · น้องม้วนมีเงา · กดแล้วกรอบยกขึ้น */
@media (max-width: 1023.98px) {
  html body .gd-grid:not(.gd-ed) .gd-lc-amb { display: block; position: absolute; inset: -20px; filter: blur(18px) saturate(1.25); opacity: .7; transform: scale(1.15); pointer-events: none; }
  html.gd-dark body .gd-grid:not(.gd-ed) .gd-lc-amb { opacity: .42; }
  html body .gd-grid:not(.gd-ed) .gd-lc-amb * { animation: none !important; }
  html body .gd-grid:not(.gd-ed) .gd-lc-frame { box-shadow: 0 0 0 3px #fff, 0 0 0 4px rgba(0,0,0,.06), 0 14px 22px -10px rgba(40,20,0,.45); transition: transform .25s cubic-bezier(.3,1.4,.5,1); }
  html.gd-dark body .gd-grid:not(.gd-ed) .gd-lc-frame { box-shadow: 0 0 0 3px rgba(255,255,255,.9), 0 14px 24px -10px rgba(0,0,0,.6); }
  html body .gd-grid:not(.gd-ed) .gd-lc:active .gd-lc-frame { transform: rotate(0deg) translateY(-3px) scale(1.03); }
  html body .gd-grid:not(.gd-ed) .gd-lc-img::before { content: ''; position: absolute; z-index: 4; top: 4px; left: 50%; width: 46px; height: 14px; margin-left: -23px; transform: rotate(-4deg); background: repeating-linear-gradient(135deg, rgba(255,255,255,.35) 0 4px, rgba(255,255,255,0) 4px 8px), var(--tape, #f7c9d6); opacity: .92; border-radius: 2px; box-shadow: 0 1px 2px rgba(0,0,0,.12); pointer-events: none; }
  html body .gd-grid:not(.gd-ed) .gd-lc:nth-child(4n+2) .gd-lc-img::before { --tape: #bfe3d4; transform: rotate(3deg); }
  html body .gd-grid:not(.gd-ed) .gd-lc:nth-child(4n+3) .gd-lc-img::before { --tape: #f9dfa0; transform: rotate(-2deg); }
  html body .gd-grid:not(.gd-ed) .gd-lc:nth-child(4n+4) .gd-lc-img::before { --tape: #c9d6f5; transform: rotate(5deg); }
  html body .gd-grid:not(.gd-ed) .gd-lc-img::after { content: '✦'; position: absolute; z-index: 4; right: 8px; top: 12px; font-size: 12px; color: #fff; text-shadow: 0 0 6px rgba(255,220,140,.9); animation: gdTw 2.6s ease-in-out infinite; pointer-events: none; }
  html body .gd-grid:not(.gd-ed) .gd-lc:nth-child(odd) .gd-lc-img::after { animation-delay: 1.1s; }
  @keyframes gdTw { 0%,100% { opacity: .25; transform: scale(.7) rotate(0deg); } 50% { opacity: 1; transform: scale(1.15) rotate(20deg); } }
  html body .gd-grid:not(.gd-ed) .gd-lc-mz { filter: drop-shadow(0 4px 4px rgba(40,20,0,.3)); }
  html body .gd-grid:not(.gd-ed) .gd-lc { box-shadow: 0 10px 24px -14px rgba(0,0,0,.55), inset 0 1px 0 rgba(255,255,255,.06); }
  html body .gd-grid:not(.gd-ed) .gd-lc.is-off .gd-lc-img::after { animation: none; }
}
@media (prefers-reduced-motion: reduce) { html body .gd-grid:not(.gd-ed) .gd-lc-img::after { animation: none; } }
@media (max-width: 1023.98px) { html body .gd-grid:not(.gd-ed) .gd-lc .gd-pub { top: auto !important; right: auto !important; bottom: 6px !important; left: 10px !important; z-index: 6; } }

/* หน้ารวม: เลื่อนลื่น ไม่มีจอว่าง — มือถือเลิกใช้ภาพเบลอซ้อน + mask/clip-path รายการ์ด (สร้างเลเยอร์เยอะ iPhone วาดไม่ทันตอนเลื่อนเร็ว)
   ใช้พื้นพาสเทลไล่สีแทน · ระหว่างรอรูป: โครงกระพริบเงาวิ่ง · รูปมาแล้ว: ค่อยๆ ลอยขึ้น */
@media (max-width: 1023.98px) {
  html body .gd-ed > .gd-lc { -webkit-mask-image: none !important; mask-image: none !important; isolation: auto; overflow: hidden; }
  html body .gd-ed > .gd-lc .gd-lc-img, html body .gd-grid .gd-lc-img { -webkit-clip-path: none !important; clip-path: none !important; transform: none !important; }
  html body .gd-grid .gd-lc-amb { display: none !important; }
  html body .gd-grid .gd-lc-img { background: linear-gradient(150deg, #fdf3e4, #f3e3f0); }
  html body .gd-grid .gd-lc:nth-child(4n+2) .gd-lc-img { background: linear-gradient(150deg, #e6f5ef, #e3ecfa); }
  html body .gd-grid .gd-lc:nth-child(4n+3) .gd-lc-img { background: linear-gradient(150deg, #fdf6dc, #fbe6dc); }
  html body .gd-grid .gd-lc:nth-child(4n+4) .gd-lc-img { background: linear-gradient(150deg, #eae8fb, #e2f2fb); }
  html.gd-dark body .gd-grid .gd-lc-img { background: linear-gradient(150deg, #2a3a55, #1f2c45); }
  html body .gd-grid .gd-lc-mz { filter: none !important; }
}
.gd-lc-img[data-sc]:empty { background: linear-gradient(100deg, rgba(255,255,255,0) 30%, rgba(255,255,255,.55) 50%, rgba(255,255,255,0) 70%) 0 0 / 220% 100%, linear-gradient(150deg, #f6ecdc, #ecdfcc) !important; animation: gdShim 1.2s linear infinite; }
html.gd-dark .gd-lc-img[data-sc]:empty { background: linear-gradient(100deg, rgba(255,255,255,0) 30%, rgba(255,255,255,.08) 50%, rgba(255,255,255,0) 70%) 0 0 / 220% 100%, linear-gradient(150deg, #22324c, #1a2740) !important; }
@keyframes gdShim { from { background-position: 120% 0, 0 0; } to { background-position: -120% 0, 0 0; } }
.gd-lc-img.gd-pop .gd-lc-frame { animation: gdPop .45s cubic-bezier(.2,1.3,.4,1) both; }
@keyframes gdPop { from { opacity: 0; transform: translateY(10px) scale(.94); } to { opacity: 1; } }
html body .gd-grid:not(.gd-ed) .gd-lc-img.gd-pop .gd-lc-frame { animation-name: gdPopT; }
@keyframes gdPopT { from { opacity: 0; transform: translateY(10px) rotate(-4deg) scale(.92); } to { opacity: 1; } }
@media (prefers-reduced-motion: reduce) { .gd-lc-img[data-sc]:empty { animation: none; } .gd-lc-img.gd-pop .gd-lc-frame { animation: none; } }

/* ภาพช่องการ์ตูน: ซูมเข้า 12% จากขอบล่าง (คน/ของใหญ่ขึ้น พื้นหลังรกน้อยลง) · ขอบมืดอ่อนๆ ดึงสายตาเข้ากลาง · จอคอมไม่ใหญ่เกิน 680px */
html body figure.gd-cm > svg:first-of-type { transform: scale(1.12); transform-origin: 50% 100%; }
html body figure.gd-cm::after { content: ''; position: absolute; inset: 0; pointer-events: none; z-index: 1; background: radial-gradient(120% 90% at 50% 45%, rgba(0,0,0,0) 60%, rgba(40,25,10,.16) 100%); }
html body figure.gd-cm > .gd-cm-m, html body figure.gd-cm > .gd-cm-bub, html body figure.gd-cm > .gd-cm-cap { z-index: 2; }
@media (min-width: 1024px) { html body figure.gd-cm { max-width: 680px; margin-left: auto; margin-right: auto; } }
@media (prefers-reduced-motion: reduce) { .gd-prog-m { animation: none !important; transition: none !important; } }`;
    document.head.appendChild(st);
  })();
  // 🧭 แผงข้างขวา (คอมจอกว้าง): มาตราที่อ้าง · ศัพท์ · อ่านต่อ · ทางลัด — สร้างจากเนื้อหาในหน้า ไม่ยิง API เพิ่ม
  let railObs = null;
  function deskRail(g) {
    document.querySelector('.gd-rail')?.remove(); railObs?.disconnect(); document.body.classList.remove('gd-has-rail');
    const laws = new Map();
    $main.querySelectorAll('button.gd-law[data-sec]').forEach(b => { const k = b.dataset.law + '|' + b.dataset.sec; if (!laws.has(k)) laws.set(k, b); });
    const getTerms = () => [...new Set([...$main.querySelectorAll('.gd-term[data-t]:not(.demo)')].map(b => b.dataset.t))];
    if (!laws.size) return;
    const rail = document.createElement('aside'); rail.className = 'gd-rail'; rail.setAttribute('aria-label', 'ข้อมูลประกอบเรื่องนี้');
    const L = [...laws.values()];
    const svgI = d => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
    const IC = { law: svgI('<path d="M12 3v18M5 7h14M7 7l-3 7a3 3 0 0 0 6 0zM17 7l-3 7a3 3 0 0 0 6 0zM8 21h8"/>'), term: svgI('<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M9 8h6"/>'), next: svgI('<path d="M5 12h14M13 6l6 6-6 6"/>'), star: svgI('<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>'), link: svgI('<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>') };
    rail.innerHTML = `<div class="gd-rl-act"><button type="button" data-rl="star">${IC.star}<span>เก็บไว้</span></button><button type="button" data-rl="link">${IC.link}<span>คัดลอกลิงก์</span></button></div>
      ${L.length ? `<section class="gd-rl-c"><h3>${IC.law}มาตราที่อ้างในเรื่องนี้<i>${toTh(L.length)}</i></h3><ul>${L.slice(0, 4).map((b, i) => `<li><button type="button" data-rlaw="${i}"><b>${esc(b.textContent.replace(/\s*›\s*$/, ''))}</b>${b.dataset.easy ? `<small>${esc(b.dataset.easy)}</small>` : ''}</button></li>`).join('')}</ul>${L.length > 4 ? `<p class="gd-rl-more">และอีก ${toTh(L.length - 4)} มาตราในเนื้อหา</p>` : ''}</section>` : ''}
      <section class="gd-rl-c gd-rl-terms" hidden><h3>${IC.term}ศัพท์ในเรื่องนี้<i></i></h3><div class="gd-rl-tags"></div></section>
      <section class="gd-rl-c gd-rl-next" hidden><h3>${IC.next}อ่านต่อเรื่องใกล้กัน</h3><ul></ul></section>`;
    document.body.appendChild(rail); document.body.classList.add('gd-has-rail');
    const star = () => $main.querySelector('.gd-acts .gd-star, .gd-star');
    const syncStar = () => { const s = star(), on = s?.getAttribute('aria-pressed') === 'true', b = rail.querySelector('[data-rl=star]'); if (!b) return; b.classList.toggle('on', on); b.querySelector('span').textContent = on ? 'เก็บแล้ว' : 'เก็บไว้'; b.hidden = !s; };
    syncStar();
    const fillNext = () => { const as = [...$main.querySelectorAll('.gd-next a.gd-lc')].slice(0, 3); if (!as.length) return false;
      const sec = rail.querySelector('.gd-rl-next'); sec.querySelector('ul').innerHTML = as.map((a, i) => { const im = a.querySelector('.gd-lc-img'), sc = im?.dataset.sc, sv = sc && window.VCScenes?.svg?.(sc, 'rl' + i); return `<li><a href="${esc(a.getAttribute('href'))}">${sv ? `<span class="gd-rl-th">${sv}</span>` : ''}<b>${esc(a.querySelector('h3')?.textContent || '')}</b></a></li>`; }).join(''); sec.hidden = false; return true; };
    const fillTerms = () => { const t = getTerms(), sec = rail.querySelector('.gd-rl-terms'); if (!t.length || !sec) return; sec.querySelector('i').textContent = toTh(t.length);
      sec.querySelector('.gd-rl-tags').innerHTML = t.slice(0, 10).map(x => `<button type="button" data-rterm="${esc(x)}">${esc(x)}</button>`).join(''); sec.hidden = false; };
    [0, 700, 1800, 4000].forEach(ms => setTimeout(() => { if (rail.isConnected) { fillTerms(); syncStar(); } }, ms));
    if (!fillNext()) { railObs = new MutationObserver(() => { if (fillNext()) railObs.disconnect(); }); railObs.observe($main, { childList: true }); }
    rail.addEventListener('click', e => {
      const t = e.target.closest('button'); if (!t) return;
      if (t.dataset.rlaw) return L[+t.dataset.rlaw]?.click();
      if (t.dataset.rterm) { const n = t.dataset.rterm, el = [...$main.querySelectorAll('.gd-term[data-t]:not(.demo):not(.chip)')].find(x => x.dataset.t === n && x.offsetParent) || $main.querySelector(`.gd-term.chip[data-t="${CSS.escape(n)}"]`);
        if (!el) return; el.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); setTimeout(() => el.click(), 380); return; }
      if (t.dataset.rl === 'star') { star()?.click(); setTimeout(syncStar, 60); return; }
      if (t.dataset.rl === 'link') { navigator.clipboard?.writeText(location.origin + location.pathname).then(() => { const sp = t.querySelector('span'); sp.textContent = 'คัดลอกแล้ว ✓'; setTimeout(() => { sp.textContent = 'คัดลอกลิงก์'; }, 1600); }); }
    });
  }
  let tocObs = null;
  function deskToc() {
    document.querySelector('.gd-toc')?.remove(); tocObs?.disconnect();
    const hs = [...$main.querySelectorAll('.gd-h2[id]')];
    if (hs.length < 2) return;
    const title = h => esc([...h.childNodes].filter(x => !(x.classList && x.classList.contains('gd-n'))).map(x => x.textContent).join('').replace(/^🚩\s*/, '').trim());
    const mins = Number(($main.querySelector('.gd-meta .gd-min')?.textContent || '').replace(/[๐-๙]/g, d => '๐๑๒๓๔๕๖๗๘๙'.indexOf(d)).match(/\d+/)?.[0] || 0);
    const nav = document.createElement('nav');
    nav.className = 'gd-toc'; nav.setAttribute('aria-label', 'สารบัญ');
    nav.innerHTML = `<div class="gd-toc-h"><span class="gd-toc-m" aria-hidden="true">${mascot('curious', 34)}</span><div><b>ในเรื่องนี้</b><small data-tleft>${mins ? `อ่าน ~${toTh(mins)} นาที` : ''}</small></div><span class="gd-toc-p" data-tp>0%</span></div>
      <div class="gd-toc-bar" aria-hidden="true"><i data-tbar></i></div>
      <ol>${hs.map(h => { const n = h.querySelector('.gd-n')?.textContent; return `<li><a href="#${esc(h.id)}"${n ? '' : ' class="flag"'}><span class="n">${n ? esc(n) : '!'}</span><span class="t">${title(h)}</span></a></li>`; }).join('')}</ol>
      <button type="button" class="gd-toc-top">↑ กลับขึ้นบนสุด</button>`;
    nav.addEventListener('click', e => {
      if (e.target.closest('.gd-toc-top')) { scrollTo({ top: 0, behavior: 'smooth' }); return; }
      const a = e.target.closest('a'); if (!a) return; e.preventDefault(); document.getElementById(a.getAttribute('href').slice(1))?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
    document.body.appendChild(nav); document.body.classList.add('gd-has-toc');
    const as = [...nav.querySelectorAll('a')], $p = nav.querySelector('[data-tp]'), $bar = nav.querySelector('[data-tbar]'), $left = nav.querySelector('[data-tleft]'), $m = nav.querySelector('.gd-toc-m');
    const body = document.getElementById('gd-body');
    let lastMood = 'curious';
    const mark = () => {
      let k = 0; hs.forEach((h, i) => { if (h.getBoundingClientRect().top < innerHeight * 0.4) k = i; });
      as.forEach((x, i) => { x.classList.toggle('on', i === k); x.classList.toggle('done', i < k); });
      if (body) {
        const r = body.getBoundingClientRect(), p = Math.max(0, Math.min(1, -r.top / Math.max(1, r.height - innerHeight * 0.6)));
        const pc = Math.round(p * 100); $p.textContent = pc >= 100 ? '✓' : pc + '%'; $bar.style.width = pc + '%'; nav.style.setProperty('--p', Math.min(100, pc));
        if (mins) $left.textContent = pc >= 100 ? 'อ่านจบแล้ว!' : pc < 3 ? `อ่าน ~${toTh(mins)} นาที` : `เหลือ ~${toTh(Math.max(1, Math.ceil(mins * (1 - p))))} นาที`;
        const mood = pc >= 100 ? 'party' : pc > 50 ? 'happy' : 'curious';
        if (mood !== lastMood) { lastMood = mood; $m.innerHTML = mascot(mood, 34); }
        nav.classList.toggle('fin', pc >= 100);
      }
    };
    let raf = 0; const onScroll = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; mark(); }); };
    addEventListener('scroll', onScroll, { passive: true }); mark();
    tocObs = { disconnect: () => removeEventListener('scroll', onScroll) };
  }


  // ---------- แผ่นตัวบท ----------
  let lastFocus = null;
  function introVideo() {
    window.VPlayer?.open({ src: '/guide-media/intro-howto2.mp4', poster: '/guide-media/intro-howto2.jpg', title: 'ใช้ Vellum เรียนรู้ยังไง?', desc: 'พิมพ์ปัญหาแบบที่พูด เจอคู่มือภาษาง่ายที่ตรงเรื่อง พร้อมมาตราที่อ้างอิง', length: '28 วินาที', kicker: 'คู่มือการใช้งาน', note: 'ตัวอย่างในคลิป: เรื่องโดนเลิกจ้าง · ข้อมูลทั่วไป ไม่ใช่คำปรึกษากฎหมาย', chapters: [[0, 'ปัญหาที่เจอ'], [3.5, 'ค่าชดเชยตามอายุงาน'], [12.8, 'พิมพ์ปัญหา เจอคู่มือ'], [22.8, 'เริ่มใช้งาน']] });
  }
  // ปิดแผ่น: ถ้าแผ่นตัวบทเปิดผ่านประวัติเบราว์เซอร์ (อ่านต่อกันหลายมาตรา) ให้ย้อนประวัติทั้งชุดทีเดียว → กด Back ไม่ต้องกดหลายครั้ง
  let afterClose = null;
  function removeSheet() { document.querySelector('.gd-sheet-bg')?.remove(); document.removeEventListener('keydown', onKey); try { speechSynthesis.cancel(); } catch {} }
  function closeSheet(then) { const dpt = history.state?.vcDepth || 0; afterClose = typeof then === 'function' ? then : null; if (dpt > 0 && document.querySelector('.gd-sheet.sx, .gd-sheet.sv')) { history.go(-dpt); return; } removeSheet(); lastFocus?.focus(); if (afterClose) { const f = afterClose; afterClose = null; f(); } }
  addEventListener('popstate', () => {
    const st = history.state;
    if (st && st.vcCite) { const f = fakeCite(st.vcCite.law, st.vcCite.sec); f.dataset.easy = st.vcCite.easy || ''; openCite(f, null, { pop: true }); return; }
    if (document.querySelector('.gd-sheet-bg')) { removeSheet(); lastFocus?.focus(); }
    if (afterClose) { const f = afterClose; afterClose = null; setTimeout(f, 30); }
  });
  function onKey(e) { if (e.key === 'Escape') closeSheet(); }
  // ---------- กดไฮไลต์ → เปิดตัวบทแล้วชี้ประโยคที่ตรงกับไฮไลต์ ----------
  const citeCache = new Map();
  const getCite = (law, sec) => { const k = law + '|' + sec; if (!citeCache.has(k)) citeCache.set(k, get('/api/lib/cite?law=' + encodeURIComponent(law) + '&sec=' + encodeURIComponent(sec)).catch(e => { citeCache.delete(k); throw e; })); return citeCache.get(k); };
  const TD = { หนึ่ง: 1, เอ็ด: 1, สอง: 2, ยี่: 2, สาม: 3, สี่: 4, ห้า: 5, หก: 6, เจ็ด: 7, แปด: 8, เก้า: 9 }, TU = { สิบ: 10, ร้อย: 100, พัน: 1e3, หมื่น: 1e4, แสน: 1e5 };
  const thWords = w => { let tot = 0, cur = 0, dg = null; for (const t of w.match(/หนึ่ง|เอ็ด|สอง|ยี่|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ|ร้อย|พัน|หมื่น|แสน|ล้าน/g)) { if (t in TD) dg = TD[t]; else if (t === 'ล้าน') { tot = (tot + cur + (dg || 0)) * 1e6; cur = 0; dg = null; } else { cur += (dg ?? 1) * TU[t]; dg = null; } } return String(tot + cur + (dg || 0)); };
  const hlNorm = t => String(t).replace(/[๐-๙]/g, d => '๐๑๒๓๔๕๖๗๘๙'.indexOf(d)).replace(/(\d),(?=\d{3})/g, '$1').replace(/(?:หนึ่ง|เอ็ด|สอง|ยี่|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ|ร้อย|พัน|หมื่น|แสน|ล้าน)+/g, thWords).replace(/[\s"“”'‘’()\[\],.:;·*\-–]/g, '');
  const bi = t => { const s = new Set(); for (let i = 0; i < t.length - 1; i++) s.add(t.slice(i, i + 2)); return s; };
  function bestSpan(body, q) {
    const qn = hlNorm(q), Q = bi(qn); if (Q.size < 4) return null;
    const parts = body.split(/(\s+)/), idx = [], cands = [];
    parts.forEach((p, i) => { if (p.trim()) idx.push(i); });
    for (let i = 0; i < idx.length; i++) {
      let txt = '';
      for (let k = i; k < Math.min(idx.length, i + 6); k++) {
        txt += parts[idx[k]]; const tn = hlNorm(txt);
        if (tn.length > qn.length * 3 + 80 && k > i) break;
        const B = bi(tn); let n = 0; Q.forEach(x => { if (B.has(x)) n++; });
        cands.push({ r: n / Q.size, d: 2 * n / (Q.size + B.size), from: idx[i], to: idx[k] });
      }
    }
    const maxR = Math.max(0, ...cands.map(c => c.r));
    if (maxR < 0.72) return null;
    const best = cands.filter(c => c.r >= maxR - 0.05).sort((a, b) => b.d - a.d)[0];
    return { sc: best.r, before: parts.slice(0, best.from).join(''), hit: parts.slice(best.from, best.to + 1).join(''), after: parts.slice(best.to + 1).join('') };
  }
  async function openHl(mk) {
    const btns = [...mk.closest('.gd-item').querySelectorAll('.gd-cites button.gd-law')];
    if (!btns.length) return;
    let pick = null;
    for (const b of btns) {
      try { const d = await getCite(b.dataset.law, b.dataset.sec); const m = bestSpan(`${d.number} ${d.body}`, mk.textContent); if (m && (!pick || m.sc > pick.m.sc)) pick = { b, m }; } catch {}
    }
    openCite((pick || { b: btns[0] }).b, { q: mk.textContent, m: pick && pick.m });
  }

  // ---------- แผ่นตัวบท (กดปุ่มมาตรา) — อ่านง่ายบนมือถือ + เครื่องมืออ่าน + แยกคำอธิบายของ Vellum ออกจากตัวบท ----------
  const SEC_FS_KEY = 'vc_secfs', SEC_SAVE_KEY = 'vc_saved_secs', SEC_HL_KEY = 'vc_sechl';
  const lsGet = (k, d) => { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch { return d; } };
  const lsSet = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
  // คำสัญญาณในตัวบท (ไฮไลต์เฉพาะคำ ไม่ระบายทั้งประโยค): แดง = ข้อห้าม/โทษ/ผลเสีย · ฟ้า = สิทธิ/หน้าที่
  const SIG_RED = /ห้ามมิให้|ห้าม|มิให้|ต้องระวางโทษ|จำคุก|ปรับไม่เกิน|ปรับตั้งแต่|เป็นโมฆะ|เป็นโมฆียะ|ไม่มีสิทธิ|ใช้บังคับไม่ได้|หมดสิทธิ/g;
  const SIG_BLUE = /มีสิทธิ|มีหน้าที่|ชอบที่จะ|(?<!ถูก)ต้อง(?!ระวางโทษ|การ|ห้าม)|มีอำนาจ|ให้ถือว่า/g;
  function secParas(body) {
    return String(body).split(/\n+/).map(x => x.trim()).filter(Boolean).reduce((a, p) => {
      if (/^\([๐-๙0-9]+\)/.test(p) && a.length) a[a.length - 1].items.push(p); else a.push({ text: p, items: [] });
      return a;
    }, []);
  }
  function sigHtml(t, on) {
    let h = esc(t);
    if (!on) return h;
    let nr = 0, nb = 0;
    h = h.replace(SIG_RED, m => nr++ < 4 ? `<mark class="sg-r">${m}</mark>` : m);
    h = h.replace(/(<mark[^>]*>.*?<\/mark>)|(มีสิทธิ|มีหน้าที่|ชอบที่จะ|(?<!ถูก)ต้อง(?!ระวางโทษ|การ|ห้าม)|มีอำนาจ|ให้ถือว่า)/g, (m, mk, w) => mk || (nb++ < 4 ? `<mark class="sg-b">${w}</mark>` : w));
    return h;
  }
  // ประโยคที่มีคำสัญญาณ (ยกจากตัวบทจริง ตัดให้สั้น) — ใช้ในกล่องอธิบาย ไม่สร้างเนื้อหาขึ้นเอง
  function sigClauses(body, re, max) {
    const out = [], seen = new Set();
    const parts = String(body).replace(/\s*\n\s*/g, ' ').split(/(?<=\S)\s+(?=\S)/);
    for (let i = 0; i < parts.length && out.length < max; i++) {
      re.lastIndex = 0;
      if (!re.test(parts[i])) continue;
      SIG_RED.lastIndex = 0; if (re === SIG_BLUE && SIG_RED.test(parts[i])) continue;
      let s = (parts[i - 1] && parts[i].length < 40 && !/^\([๐-๙0-9]+\)$/.test(parts[i - 1]) ? parts[i - 1] + ' ' : '') + parts[i] + (parts[i + 1] && parts[i].length < 60 ? ' ' + parts[i + 1] : '');
      if (s.length > 150) s = s.slice(0, 148) + '…';
      if (!seen.has(s)) { seen.add(s); out.push(s); }
    }
    return out;
  }
  const thDateShort = iso => { try { return new Date(iso).toLocaleDateString('th-TH', { day: 'numeric', month: 'short', year: 'numeric' }); } catch { return ''; } };
  // ---------- ผู้เกี่ยวข้อง / ป้ายอนุมาตรา / แบบทดสอบ (ทั้งหมดดึงจากถ้อยคำตัวบท ไม่สร้างเนื้อหากฎหมายเอง) ----------
  const ACTORS = ['ผู้ควบคุมข้อมูลส่วนบุคคล', 'เจ้าของข้อมูลส่วนบุคคล', 'นิติบุคคลอาคารชุด', 'เจ้าพนักงานท้องถิ่น', 'พนักงานตรวจแรงงาน', 'พนักงานเจ้าหน้าที่', 'ผู้ประกอบธุรกิจ', 'ผู้ประกอบกิจการ', 'ผู้ได้รับใบอนุญาต', 'ผู้รับใบอนุญาต', 'ผู้จัดการมรดก', 'ผู้เอาประกันภัย', 'ผู้รับประกันภัย', 'ผู้รับประโยชน์', 'ผู้ค้ำประกัน', 'ผู้รับจำนอง', 'ผู้ชำระบัญชี', 'ผู้ประกันตน', 'ผู้ประกอบการ', 'ผู้ให้บริการ', 'ผู้เช่าซื้อ', 'ผู้ขายฝาก', 'ผู้ซื้อฝาก', 'ผู้สั่งจ่าย', 'ผู้สลักหลัง', 'ผู้รับเหมา', 'ผู้ว่าจ้าง', 'ผู้รับจ้าง', 'ผู้ให้เช่า', 'ผู้ให้ยืม', 'ผู้ให้กู้', 'ผู้บริโภค', 'ผู้เสียหาย', 'ผู้ต้องหา', 'ผู้จะซื้อ', 'ผู้จำนอง', 'ผู้ผลิต', 'ผู้นำเข้า', 'ผู้จำหน่าย', 'ผู้ครอบครอง', 'ผู้จัดการ', 'เจ้าของร่วม', 'คณะกรรมการ', 'ผู้ถือหุ้น', 'ผู้รับฝาก', 'ผู้ขนส่ง', 'ผู้ซื้อ', 'ผู้ขาย', 'ผู้เช่า', 'ผู้ยืม', 'ผู้กู้', 'ผู้ฝาก', 'ผู้ทรง', 'ผู้เยาว์', 'นายจ้าง', 'ลูกจ้าง', 'เจ้าหนี้', 'ลูกหนี้', 'นายทะเบียน', 'อธิบดี', 'รัฐมนตรี', 'กรรมการ', 'หุ้นส่วน', 'ทายาท', 'คู่สมรส', 'บิดามารดา', 'นายหน้า', 'ตัวแทน', 'ตัวการ', 'จำเลย', 'โจทก์', 'ศาล', 'เจ้าของ'];
  const ACTOR_RE = new RegExp(ACTORS.join('|'), 'g');
  function actorsOf(body) { const c = new Map(); for (const m of String(body).matchAll(ACTOR_RE)) c.set(m[0], (c.get(m[0]) || 0) + 1); return [...c].sort((a, b) => b[1] - a[1]).slice(0, 6).map(x => x[0]); }
  function itemTag(t) {
    SIG_RED.lastIndex = 0; if (SIG_RED.test(t)) return ['r', 'ข้อห้าม/โทษ'];
    if (/มีสิทธิ|ชอบที่จะ/.test(t)) return ['g', 'สิทธิ'];
    if (/(?<!ถูก)ต้อง(?!ระวางโทษ|การ)|มีหน้าที่/.test(t)) return ['b', 'หน้าที่'];
    if (/มีอำนาจ/.test(t)) return ['p', 'อำนาจ'];
    return ['n', 'รายละเอียด'];
  }
  const QNUM = /(ภายใน|ไม่เกิน|ไม่น้อยกว่า|อย่างน้อย|เกินกว่า|ตั้งแต่)\s*((?:หนึ่ง|เอ็ด|สอง|ยี่|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ|ร้อย|พัน|หมื่น|แสน|ล้าน)+|[0-9๐-๙][0-9๐-๙,]*)\s*(วัน|เดือน|ปี|บาท|คน|ชั่วโมง|ครั้ง|ไร่|เมตร)/;
  function quizOf(body) {
    const m = QNUM.exec(String(body).replace(/\s+/g, ' ')); if (!m) return null;
    const raw = m[2], v = /[0-9๐-๙]/.test(raw) ? +raw.replace(/[๐-๙]/g, d => '๐๑๒๓๔๕๖๗๘๙'.indexOf(d)).replace(/,/g, '') : +thWords(raw);
    if (!v || !isFinite(v)) return null;
    const alt = [v * 2, Math.max(1, Math.round(v / 2)), v + (v >= 100 ? Math.round(v / 4) : v >= 10 ? 5 : 1), v * 3, v + 10].filter(x => x !== v && x > 0);
    const opts = [...new Set([v, ...alt])].slice(0, 4).sort(() => Math.random() - .5);
    const full = String(body).replace(/\s+/g, ' '), at = full.indexOf(m[0]);
    const ctx = full.slice(Math.max(0, at - 70), at).replace(/^\S*\s/, '');
    return { v, unit: m[3], lead: m[1], ctx, opts, sentence: full.slice(Math.max(0, at - 70), at + m[0].length + 30) };
  }
  const fmtN = n => Number(n).toLocaleString('th-TH');
  const SEC_NOTE_KEY = 'vc_sec_notes', SEC_LV_KEY = 'vc_sec_lv', SEC_DARK_KEY = 'vc_sec_dark', SEC_CHK_KEY = 'vc_sec_chk';
  const secId = (law, sec) => law + '|' + sec;
  function openSaved() {
    const list = lsGet(SEC_SAVE_KEY, []), notes = lsGet(SEC_NOTE_KEY, {});
    removeSheet();
    const bg = document.createElement('div'); bg.className = 'gd-sheet-bg';
    bg.innerHTML = `<div class="gd-sheet sx sv" role="dialog" aria-modal="true" aria-labelledby="gd-sv-t"><div class="sx-prog" aria-hidden="true"><i style="width:100%"></i></div><div class="gd-grab" aria-hidden="true"></div>
      <div class="gd-sheet-h"><div class="sx-ht"><h2 id="gd-sv-t">★ มาตราที่บันทึกไว้</h2><small>เก็บไว้ในเครื่องนี้ · ${toTh(list.length)} มาตรา</small></div><button class="gd-x" type="button" aria-label="ปิด">✕</button></div>
      ${list.length ? `<ul class="sx-saved">${list.map((x, i) => `<li><button type="button" data-sv="${i}"><b>${esc(lawShort(x.law))} มาตรา ${esc(toTh(x.sec))}</b>${notes[secId(x.law, x.sec)] ? `<span>📝 ${esc(notes[secId(x.law, x.sec)].slice(0, 80))}</span>` : ''}</button></li>`).join('')}</ul>` : '<p class="sx-empty">ยังไม่มีมาตราที่บันทึก · กด ☆ บันทึก ในหน้าตัวบทเพื่อเก็บไว้อ่านทีหลัง</p>'}</div>`;
    bg.addEventListener('click', e => {
      if (e.target === bg || e.target.closest('.gd-x')) return closeSheet();
      const b = e.target.closest('[data-sv]'); if (!b) return;
      const x = list[+b.dataset.sv], f = document.createElement('button'); f.dataset.law = x.law; f.dataset.sec = x.sec; f.dataset.easy = ''; openCite(f);
    });
    document.body.appendChild(bg); document.addEventListener('keydown', onKey); bg.querySelector('.gd-x').focus();
  }
  const fakeCite = (law, sec) => { const f = document.createElement('button'); f.dataset.law = law; f.dataset.sec = sec; f.dataset.easy = ''; return f; };

  // เปิดลิงก์มาตราโดยตรง (?m=กฎหมาย~มาตรา) / รีเฟรชระหว่างอ่าน → เปิดมาตรานั้นในแผ่น และ Back แล้วกลับมาหน้าคู่มือ ไม่หลุดออก
  function deepCite() {
    const st = history.state;
    if (st && st.vcCite) { const f = fakeCite(st.vcCite.law, st.vcCite.sec); f.dataset.easy = st.vcCite.easy || ''; openCite(f, null, { pop: true }); return; }
    const m = new URLSearchParams(location.search).get('m'); if (!m) return;
    const i = m.lastIndexOf('~'); if (i < 1) return;
    const law = m.slice(0, i), sec = m.slice(i + 1).trim(); if (!/^[0-9๐-๙]+(\/[0-9๐-๙]+)?(\s*[ก-๙]+)?$/.test(sec)) return;
    try { history.replaceState({ vcDepth: 0 }, '', location.pathname + location.hash); } catch {}
    const b = [...document.querySelectorAll('.gd-cites button.gd-law')].find(x => x.dataset.law === law && x.dataset.sec === sec) || fakeCite(law, sec);
    openCite(b);
  }
  const citeUrl = (law, sec) => location.pathname + '?m=' + encodeURIComponent(law + '~' + sec);
  // ---------- เอกสารอ้างอิงทางกฎหมาย (ฉบับประกาศ / แก้ไข / ฉบับรวม) + ตัวอ่าน PDF ----------
  const DOC_SHIELD = '<svg class="sx-dsh" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5 4.5 5.3v6.2c0 4.7 3.2 8.6 7.5 10 4.3-1.4 7.5-5.3 7.5-10V5.3L12 2.5Z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="m8.6 12.2 2.4 2.4 4.6-4.8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const PDF_ICON = '<svg class="sx-pdfi" viewBox="0 0 32 40" aria-hidden="true"><path d="M4 2h17l9 9v25a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2Z" fill="#fff" stroke="#d6dbd8"/><path d="M21 2v7a2 2 0 0 0 2 2h7" fill="#eef1ef" stroke="#d6dbd8"/><rect x="0" y="20" width="24" height="11" rx="2.5" fill="#d64545"/><text x="12" y="28.6" text-anchor="middle" font-size="7.6" font-weight="700" fill="#fff" font-family="system-ui,sans-serif">PDF</text></svg>';
  const thD = x => toTh(thDateShort(x));
  const DOC_KIND = { original: ['ฉบับประกาศต้นฉบับ', 'o'], amendment: ['ฉบับแก้ไขเพิ่มเติม', 'a'], consolidated: ['ฉบับรวมบทบัญญัติ', 'c'], supporting: ['เอกสารประกอบ', 's'] };
  const gzLine = g => g ? `ราชกิจจานุเบกษา เล่ม ${toTh(g.volume)} ${esc(g.section || '')} หน้า ${toTh(g.page)}${g.date ? ' · ' + esc(thD(g.date)) : ''}` : '';
  const beOf = d => d ? toTh(new Date(d).getFullYear() + 543) : '';
  function renderDocs($d, r, cite) {
    if (!$d) return;
    if (!r || !r.docs) { $d.querySelector('.sx-load')?.replaceWith(Object.assign(document.createElement('p'), { className: 'sx-none', textContent: 'ยังโหลดข้อมูลเอกสารทางการไม่ได้ · เปิดตัวบทเต็มได้จากปุ่มคลังกฎหมายด้านล่าง' })); return; }
    const by = k => r.docs.filter(x => x.kind === k), og = by('original')[0], am = by('amendment'), con = by('consolidated')[0];
    const ver = r.trust.status === 'verified', last = am[am.length - 1];
    const touch = am.filter(x => x.touches), notes = r.secNotes || [];
    const pdfDoc = r.docs.find(x => x.pdf && x.secPage) || r.docs.find(x => x.pdf);
    const pageRow = pdfDoc && pdfDoc.secPage ? `หน้า ${toTh(pdfDoc.secPage)} ของ ${esc(DOC_KIND[pdfDoc.kind][0])}`
      : (touch.length && touch[touch.length - 1].gazette ? `ฉบับที่แก้มาตรานี้เริ่มหน้า ${toTh(touch[touch.length - 1].gazette.page)} ในราชกิจจาฯ<small>ยังไม่ได้ระบุหน้าของมาตรานี้โดยตรง</small>`
      : (og && og.gazette ? `ฉบับประกาศเริ่มหน้า ${toTh(og.gazette.page)} ในราชกิจจาฯ<small>ยังไม่ได้ระบุหน้าของมาตรานี้โดยตรง</small>` : '<span class="sx-dmute">ยังไม่มีข้อมูล</span>'));
    const row = (k, v) => `<div><dt>${k}</dt><dd>${v}</dd></div>`;
    const card = (x, i) => {
      const [kl, kc] = DOC_KIND[x.kind], isG = x.kind === 'original' || x.kind === 'amendment';
      const flag = x.kind === 'original' && am.length ? '<span class="sx-dflag old">ถ้อยคำเดิมตอนประกาศ · ไม่ใช่ฉบับปัจจุบัน</span>'
        : x.kind === 'consolidated' ? `<span class="sx-dflag ${ver ? 'ok' : 'wait'}">${ver ? '✓ ฉบับปัจจุบันที่ตรวจแล้ว' : 'ถ้อยคำล่าสุดตามกฤษฎีกา · รอยืนยันฉบับปัจจุบัน'}</span>`
        : x.touches ? '<span class="sx-dflag hit">✎ แก้ไขมาตรานี้</span>' : '';
      const btns = [
        x.pdf ? `<button type="button" class="sx-dbtn p" data-pdf="${i}">${PDF_ICON}<span>อ่านเอกสาร PDF</span></button>` : '',
        x.kind === 'consolidated' ? `<a class="sx-dbtn" href="${esc(x.url)}" target="_blank" rel="noopener noreferrer">↗ <span>${x.exact ? 'ไปยังเว็บไซต์ต้นทาง' : 'ค้นที่เว็บกฤษฎีกา'}</span></a>${cite.slug ? `<a class="sx-dbtn" href="/law-print.html?slug=${encodeURIComponent(cite.slug)}">⬇ <span>PDF ทั้งฉบับ (Vellum)</span></a>` : ''}`
          : isG ? `<a class="sx-dbtn" href="${esc(r.links.ratchakitcha)}" target="_blank" rel="noopener noreferrer">↗ <span>ค้นในราชกิจจานุเบกษา</span></a>` : '',
        isG && x.gazette ? `<button type="button" class="sx-dbtn" data-gzc="${esc(x.title + ' · ' + x.gazette.text)}">⧉ <span>คัดลอกเลขอ้างอิง</span></button>` : '',
      ].join('');
      return `<li class="sx-dc k-${kc}">${PDF_ICON}<div class="sx-dcb"><b>${esc(x.title)}</b>${flag}
        <p class="sx-dcm">${isG ? (x.gazette ? gzLine(x.gazette) : 'ไม่พบเลขอ้างอิงราชกิจจาฯ ในเชิงอรรถ') : x.kind === 'consolidated' ? `${esc(x.agency)}${x.checkedAt ? ' · ตรวจกับต้นฉบับเมื่อ ' + esc(thD(x.checkedAt)) : ''}` : esc(x.agency || '')}</p>
        ${x.pdf ? `<p class="sx-dcm">PDF ตรวจลิงก์เมื่อ ${esc(thD(x.pdf.checkedAt))}${x.secPage ? ` · มาตรานี้อยู่หน้า ${toTh(x.secPage)}` : ''}</p>` : ''}
        <div class="sx-dbtns">${btns}</div></div></li>`;
    };
    const idx = new Map(r.docs.map((x, i) => [x, i]));
    const groups = ['original', 'amendment', 'consolidated', 'supporting'].map(k => [k, by(k)]);
    const tab0 = con ? 'consolidated' : 'original';
    $d.innerHTML = `<header class="sx-dh">${DOC_SHIELD}<h4 id="sxdoc-h">เอกสารอ้างอิงทางกฎหมาย</h4><span class="sx-dbadge ${ver ? 'ok' : 'wait'}">${ver ? 'ตรวจแหล่งที่มาแล้ว' : 'อ้างอิงแหล่งราชการ'}</span></header>
      <p class="sx-dsub">เอกสารต้นฉบับจากหน่วยงานราชการ · Vellum อธิบายให้อ่านง่าย แต่ตรวจกลับไปที่ต้นฉบับได้เสมอ</p>
      <div class="sx-dmain">${PDF_ICON}<div><b>${esc(r.law.title)}</b><small>${esc(r.law.docType)} · ราชกิจจานุเบกษา / สำนักงานคณะกรรมการกฤษฎีกา</small></div></div>
      <dl class="sx-drows">
        ${row('ประเภทเอกสาร', esc(r.law.docType))}
        ${row('หน่วยงานเจ้าของแหล่งข้อมูล', 'ฉบับประกาศ: สำนักเลขาธิการคณะรัฐมนตรี (ราชกิจจานุเบกษา)<br>ฉบับรวม: สำนักงานคณะกรรมการกฤษฎีกา')}
        ${row('ปีที่ประกาศ', og && og.date ? `พ.ศ. ${beOf(og.date)} <small>${esc(thD(og.date))}</small>` : (r.law.yearBE ? `พ.ศ. ${toTh(r.law.yearBE)}` : '—'))}
        ${row('ฉบับแก้ไข', am.length ? `${toTh(am.length)} ฉบับ <small>ล่าสุด พ.ศ. ${beOf(last.date)}</small>` : 'ไม่พบฉบับแก้ไขในเชิงอรรถ')}
        ${row('หน้าที่มีมาตรานี้', pageRow)}
      </dl>
      <div class="sx-dhist"><b>ประวัติของ${esc(cite.number || 'มาตรานี้')}</b>${notes.length ? `<ul>${notes.map(n => { const a = n.act && am.find(x => n.act.replace(/\s/g, '').startsWith(x.title.replace(/\s/g, '').slice(0, 40))); return `<li><span class="sx-dact">${esc(n.action || 'หมายเหตุ')}</span>${esc(n.text)}${a && a.gazette ? `<small>${gzLine(a.gazette)}</small>` : ''}</li>`; }).join('')}</ul>` : '<p>ไม่มีเชิงอรรถการแก้ไขที่มาตรานี้ · ถ้อยคำมาจากฉบับประกาศ (ยกเว้นกรณีที่ฉบับแก้ไขยกเลิกทั้งหมวด ดูรายการฉบับแก้ไข)</p>'}<small class="sx-q">จากเชิงอรรถในตัวบทของกฤษฎีกา</small></div>
      <div class="sx-dtabs" role="tablist" aria-label="ประเภทเอกสาร">${groups.map(([k, xs]) => `<button type="button" role="tab" data-dtab="${k}" aria-selected="${k === tab0}">${DOC_KIND[k][0]}<span>${toTh(xs.length)}</span></button>`).join('')}</div>
      ${groups.map(([k, xs]) => `<ul class="sx-dlist" data-dpanel="${k}" role="tabpanel"${k === tab0 ? '' : ' hidden'}>${xs.length ? xs.map(x => card(x, idx.get(x))).join('') : `<li class="sx-dempty">${k === 'supporting' ? 'ยังไม่มีเอกสารประกอบที่เราเปิดตรวจแล้ว' : 'ไม่พบเอกสารประเภทนี้'}</li>`}</ul>`).join('')}
      <footer class="sx-dtrust">
        <span><i>แหล่งที่มา</i>สำนักงานคณะกรรมการกฤษฎีกา · ราชกิจจานุเบกษา</span>
        <span><i>วันที่ตรวจสอบ</i>${r.trust.checkedAt ? esc(thD(r.trust.checkedAt)) : '—'}</span>
        <span><i>สถานะการตรวจสอบ</i>${ver ? `ยืนยันฉบับปัจจุบันแล้ว${r.trust.verifiedAt ? ' ' + esc(thD(r.trust.verifiedAt)) : ''}` : 'นำเข้าจากกฤษฎีกา · ยังไม่มีผู้ยืนยันฉบับปัจจุบัน'}</span>
        <span><i>ประวัติแก้ไขที่ตรวจสอบได้</i>${toTh(am.length)} ฉบับ · ${toTh(r.trust.footnotes)} เชิงอรรถ</span>
      </footer>
      <p class="sx-dnote">ลิงก์ไปเว็บไซต์ราชการจริงเท่านั้น · PDF ฉบับ Vellum จัดหน้าจากตัวบทกฤษฎีกา ไม่ใช่เอกสารทางราชการ${r.docs.some(x => x.pdf) ? '' : ' · ราชกิจจาฯ ยังไม่มีลิงก์ตรงที่เราตรวจแล้ว ใช้ปุ่มคัดลอกเลขเล่ม/ตอน/หน้าไปค้นได้'}</p>`;
    $d.addEventListener('click', async e => {
      const t = e.target.closest('[data-dtab],[data-pdf],[data-gzc]'); if (!t) return;
      if (t.dataset.dtab) { $d.querySelectorAll('[data-dtab]').forEach(b => b.setAttribute('aria-selected', b === t)); $d.querySelectorAll('[data-dpanel]').forEach(p => { p.hidden = p.dataset.dpanel !== t.dataset.dtab; }); }
      else if (t.dataset.pdf) openPdf(r.docs[+t.dataset.pdf], t);
      else if (t.dataset.gzc) { const ok = await copyText(t.dataset.gzc); const sp = t.querySelector('span'); const o = sp.textContent; sp.textContent = ok ? 'คัดลอกแล้ว' : 'คัดลอกไม่ได้'; setTimeout(() => { sp.textContent = o; }, 1600); }
    });
  }
  function openPdf(doc, from) {
    if (!doc || !doc.pdf) return;
    document.querySelector('.gd-pdf')?.remove();
    const url = doc.pdf.url, page = doc.secPage, src = url + (page ? '#page=' + page : '');
    const touch = matchMedia('(pointer:coarse)').matches || /iPhone|iPad|iPod|Android/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    const box = document.createElement('div');
    box.className = 'gd-pdf'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'เอกสาร PDF: ' + doc.title);
    box.innerHTML = `<div class="gd-pdf-w">
      <header class="gd-pdf-h">${PDF_ICON}<div class="gd-pdf-t"><b>${esc(doc.title)}</b><small>${esc(DOC_KIND[doc.kind][0])}${page ? ' · มาตรานี้อยู่หน้า ' + toTh(page) : ''}</small></div>
        <button type="button" class="gd-pdf-b" data-pf="fs" aria-label="เต็มหน้าจอ">⤢</button><button type="button" class="gd-pdf-b" data-pf="x" aria-label="ปิด">✕</button></header>
      <div class="gd-pdf-v">${touch ? '' : `<iframe title="${esc(doc.title)}" src="${esc(src)}" referrerpolicy="no-referrer"></iframe>`}
        <div class="gd-pdf-fb"${touch ? '' : ' hidden'}>${PDF_ICON}<p>${touch ? 'บนมือถือ เปิดด้วยตัวอ่าน PDF ของเครื่องจะอ่านง่ายกว่า (เลื่อนดูได้ทุกหน้า)' : 'ถ้าเอกสารไม่แสดง เว็บต้นทางอาจไม่อนุญาตให้แสดงในหน้าอื่น'}</p>
          <a class="sx-dbtn p" href="${esc(src)}" target="_blank" rel="noopener noreferrer">↗ <span>เปิดเอกสารจากเว็บไซต์ต้นทาง</span></a>${touch ? '<button type="button" class="sx-dbtn" data-pf="try">ลองแสดงในหน้านี้</button>' : ''}</div></div>
      <footer class="gd-pdf-f"><span>แหล่ง: ${esc(new URL(url).hostname)} · ตรวจลิงก์ ${esc(thD(doc.pdf.checkedAt))}</span><a href="${esc(url)}" target="_blank" rel="noopener noreferrer" download>⬇ ดาวน์โหลด / เปิดต้นฉบับ</a></footer></div>`;
    document.body.appendChild(box);
    const close = () => { document.removeEventListener('keydown', key, true); if (document.fullscreenElement) document.exitFullscreen?.().catch(() => {}); box.remove(); from?.focus({ preventScroll: true }); };
    const key = e => { if (e.key === 'Escape') { e.stopImmediatePropagation(); e.preventDefault(); close(); } };
    document.addEventListener('keydown', key, true);
    const ifr = box.querySelector('iframe');
    if (ifr) { let ok = false; ifr.addEventListener('load', () => { ok = true; }); setTimeout(() => { if (!ok) box.querySelector('.gd-pdf-fb').hidden = false; }, 9000); }
    box.addEventListener('click', e => {
      if (e.target === box) return close();
      const b = e.target.closest('[data-pf]'); if (!b) return;
      if (b.dataset.pf === 'x') close();
      else if (b.dataset.pf === 'fs') { const w = box.querySelector('.gd-pdf-w'); if (document.fullscreenElement) document.exitFullscreen(); else if (w.requestFullscreen) w.requestFullscreen().catch(() => box.classList.toggle('full')); else box.classList.toggle('full'); b.setAttribute('aria-pressed', box.classList.contains('full') || !document.fullscreenElement); }
      else if (b.dataset.pf === 'try') { const v = box.querySelector('.gd-pdf-v'); if (!v.querySelector('iframe')) v.insertAdjacentHTML('afterbegin', `<iframe title="${esc(doc.title)}" src="${esc(src)}" referrerpolicy="no-referrer"></iframe>`); b.remove(); box.querySelector('.gd-pdf-fb').classList.add('mini'); }
    });
    box.querySelector('[data-pf="x"]').focus();
  }

  async function openCite(btn, hl, opts = {}) {
    const { law, sec, easy } = btn.dataset;
    // ประวัติการอ่าน: เปิดมาตราใหม่ = เพิ่มรายการในประวัติเบราว์เซอร์ (Back = มาตราก่อนหน้า) · กดมาตราเดิมซ้ำ/สลับไฮไลต์ = ไม่เพิ่ม
    const st0 = history.state || {};
    if (!opts.pop && !opts.replace && !(st0.vcCite && st0.vcCite.law === law && st0.vcCite.sec === sec)) {
      const depth = (st0.vcDepth || 0) + 1, trail = [...(st0.vcTrail || []), { law, sec }].slice(-10);
      try { history.pushState({ vcCite: { law, sec, easy: easy || '' }, vcDepth: depth, vcTrail: trail }, '', citeUrl(law, sec)); } catch {}
    }
    const st = history.state || {}, trail = st.vcTrail || [], depth = st.vcDepth || 0;
    let bg = document.querySelector('.gd-sheet-bg'), $sh = bg?.querySelector('.gd-sheet.sx:not(.sv)');
    try { speechSynthesis.cancel(); } catch {}
    const dark = document.documentElement.classList.contains('gd-dark') || lsGet(SEC_DARK_KEY, false);   // เว็บโหมดมืด → แผ่นตัวบทมืดเสมอ (แผ่นสว่างบนธีมมืดสีตีกัน อ่านไม่ออก)
    const prevs = trail.slice(0, -1).slice(-3);
    const trailHtml = depth > 1 && prevs.length ? `<div class="sx-trail" aria-label="ประวัติการอ่าน"><button type="button" class="sx-back" data-hback="1">← กลับ ${esc(toTh(trail[trail.length - 2].sec))}</button>${prevs.map((x, i) => `<button type="button" class="sx-crumb" data-hback="${prevs.length - i}">${esc(x.law === law ? '' : lawShort(x.law) + ' ')}ม.${esc(toTh(x.sec))}</button>`).join('<span aria-hidden="true">›</span>')}<span aria-hidden="true">›</span><b>ม.${esc(toTh(sec))}</b></div>` : '';
    if (bg && $sh) {
      // อ่านต่อในแผ่นเดิม: ไม่ปิด/เปิดใหม่ ไม่กระตุก แสดงโครงกำลังโหลดแทน
      $sh.querySelector('#gd-sh-t').textContent = `${lawShort(law)} มาตรา ${toTh(sec)}`;
      $sh.querySelector('.sx-ht small').textContent = law;
      $sh.querySelector('.sx-trail')?.remove();
      if (trailHtml) $sh.querySelector('.gd-sheet-h').insertAdjacentHTML('afterend', trailHtml);
      const old = $sh.querySelector('[data-c]'), fresh = document.createElement('div'); fresh.dataset.c = '';
      fresh.innerHTML = '<div class="sx-skel" aria-label="กำลังโหลดตัวบท"><i></i><i></i><i></i><i></i></div>';
      old.replaceWith(fresh); $sh.scrollTop = 0; $sh.querySelector('.sx-prog i').style.width = '0';
    } else {
      if (!opts.pop) lastFocus = btn;
      removeSheet();
      bg = document.createElement('div'); bg.className = 'gd-sheet-bg';
      bg.innerHTML = `<div class="gd-sheet sx${dark ? ' dark' : ''}" role="dialog" aria-modal="true" aria-labelledby="gd-sh-t"><div class="sx-prog" aria-hidden="true"><i></i></div><div class="gd-grab" aria-hidden="true"></div>
        <div class="gd-sheet-h"><div class="sx-ht"><h2 id="gd-sh-t">${esc(lawShort(law))} มาตรา ${esc(toTh(sec))}</h2><small>${esc(law)}</small></div><button class="gd-x" type="button" aria-label="ปิด">✕</button></div>
        ${trailHtml}<div data-c><div class="sx-skel" aria-label="กำลังโหลดตัวบท"><i></i><i></i><i></i><i></i></div></div></div>`;
      bg.addEventListener('click', e => {
        if (e.target === bg || e.target.closest('.gd-x')) return closeSheet();
        const hb = e.target.closest('[data-hback]'); if (hb) history.go(-Number(hb.dataset.hback));
      });
      document.body.appendChild(bg); document.addEventListener('keydown', onKey);
      $sh = bg.querySelector('.gd-sheet');
      const prog = $sh.querySelector('.sx-prog i');
      $sh.addEventListener('scroll', () => { const m = $sh.scrollHeight - $sh.clientHeight; prog.style.width = (m > 0 ? $sh.scrollTop / m * 100 : 100) + '%'; }, { passive: true });
      bg.querySelector('.gd-x').focus({ preventScroll: true });
    }
    const $c = $sh.querySelector('[data-c]');
    const token = ($sh._tok = ($sh._tok || 0) + 1);
    try {
      const d = await getCite(law, sec);
      if ($sh._tok !== token) return;
      const relP = get('/api/lib/related?law=' + encodeURIComponent(law) + '&sec=' + encodeURIComponent(sec)).catch(() => ({ items: [] }));
      const docP = get('/api/lib/docs?law=' + encodeURIComponent(law) + '&sec=' + encodeURIComponent(sec)).catch(() => null);
      const exP = get('/api/guides/by-law?law=' + encodeURIComponent(law) + '&sec=' + encodeURIComponent(sec)).catch(() => ({ items: [] }));
      const want = String(sec).replace(/[๐-๙]/g, c => '๐๑๒๓๔๕๖๗๘๙'.indexOf(c)).replace(/\s+/g, ''), got = String(d.number || '').replace(/[๐-๙]/g, c => '๐๑๒๓๔๕๖๗๘๙'.indexOf(c)).replace(/^มาตรา|\s+/g, '');
      const match = !got || got === want || got.startsWith(want);
      const paras = secParas(d.body), long = paras.length >= 2 && (paras.length >= 3 || d.body.length > 900);
      const fs = lsGet(SEC_FS_KEY, 17), hlOn = lsGet(SEC_HL_KEY, true), lv = lsGet(SEC_LV_KEY, 2);
      const sid = secId(law, sec), saved = lsGet(SEC_SAVE_KEY, []).some(x => x.law === law && x.sec === sec), note = lsGet(SEC_NOTE_KEY, {})[sid] || '';
      const here = [...document.querySelectorAll('.gd-item')].filter(it => [...it.querySelectorAll('.gd-cites button.gd-law')].some(b => b.dataset.law === law && b.dataset.sec === sec)).slice(0, 3)
        .map(it => ({ id: it.id, q: it.querySelector('.gd-q')?.textContent.trim() || '' })).filter(x => x.q);
      const DUTY_RE = /(?<!ถูก)ต้อง(?!ระวางโทษ|การ|ห้าม)|มีหน้าที่/g;
      const listDuty = paras.find(p => /หน้าที่\s*ดังต่อไปนี้|ต้อง\S*\s*ดังต่อไปนี้/.test(p.text) && p.items.length);
      const duty = (listDuty ? listDuty.items.map(x => x.replace(/^\([๐-๙0-9]+\)\s*/, '')).map(x => x.length > 150 ? x.slice(0, 148) + '…' : x) : sigClauses(d.body, DUTY_RE, 5)).filter(x => !/ดังต่อไปนี้\s*$/.test(x)).slice(0, 8), risk = sigClauses(d.body, SIG_RED, 2), who = actorsOf(d.body), quiz = quizOf(d.body);
      const outRefs = [...new Set([...String(d.body).matchAll(/มาตรา\s*([๐-๙]+(?:\/[๐-๙]+)?)/g)].map(m => m[1]))].filter(x => x.replace(/[๐-๙]/g, c => '๐๑๒๓๔๕๖๗๘๙'.indexOf(c)) !== want).slice(0, 8);
      const chk = lsGet(SEC_CHK_KEY, {})[sid] || [];
      const blk = (lvMin, cls, title, body, open = true) => `<details class="sx-b ${cls}" data-lv="${lvMin}"${open ? ' open' : ''}><summary>${title}</summary><div class="sx-bb">${body}</div></details>`;
      $c.innerHTML = `
        <div class="sx-trust">
          <span class="sx-t ${d.isCurrent ? 'ok' : 'warn'}">${d.isCurrent ? '✓ ฉบับปัจจุบัน' : '⚠️ ยังไม่ยืนยันว่าเป็นฉบับปัจจุบัน'}</span>
          <span class="sx-t">📚 ฉบับรวมสำนักงานคณะกรรมการกฤษฎีกา</span>
          ${d.amended ? '<span class="sx-t">✎ เคยแก้ไขเพิ่มเติม · แสดงถ้อยคำล่าสุด</span>' : ''}
          ${d.asOf ? `<span class="sx-t">🗓 นำเข้าคลัง ${esc(thDateShort(d.asOf))}</span>` : ''}
          ${d.slug ? '' : `<span class="sx-t warn">📄 ${esc(d.sourceNote || 'ยังไม่ได้นำเข้าคลัง')}</span>`}
          <span class="sx-t ${match ? 'ok' : 'warn'}">${match ? '✓ เลขมาตราตรงกับเนื้อหา' : '⚠️ เลขมาตราไม่ตรง โปรดเปิดในคลังเพื่อตรวจ'}</span>
        </div>
        <div class="sx-lv" role="tablist" aria-label="ระดับการอ่าน">${[[1, '🌱 เริ่มต้น'], [2, '📖 ทั่วไป'], [3, '🎓 เชิงลึก']].map(([n, t]) => `<button type="button" role="tab" data-lvset="${n}" aria-selected="${lv === n}">${t}</button>`).join('')}</div>
        ${hl ? `<p class="gd-hlq">${hl.m ? '🔎 ประโยคในตัวบทที่ตรงกับ' : '💬 ไฮไลต์นี้เป็นการสรุปความ ไม่ได้ยกถ้อยคำตรง ๆ — อ่านทั้งมาตราด้านล่างเทียบได้ ·'} <mark class="gd-hl">${esc(hl.q)}</mark></p>` : ''}
        ${easy || who.length ? `<div class="sx-quick">${easy ? `<p class="sx-easy"><span class="sx-badge">💬 สรุปโดย Vellum</span>${esc(easy)}</p>` : ''}${who.length ? `<div class="sx-who"><b>👥 มาตรานี้เกี่ยวกับ</b>${who.map(w => `<span>${esc(w)}</span>`).join('')}<small>คำที่พบในตัวบท</small></div>` : ''}</div>` : ''}
        <div class="sx-tools" role="toolbar" aria-label="เครื่องมืออ่าน">
          <button type="button" data-sx="say" aria-pressed="false">🔊 <span>ฟัง</span></button>
          <span class="sx-fs"><button type="button" data-sx="fs-" aria-label="ตัวอักษรเล็กลง">A−</button><button type="button" data-sx="fs+" aria-label="ตัวอักษรใหญ่ขึ้น">A+</button></span>
          <button type="button" data-sx="hl" aria-pressed="${hlOn}">🖍 <span>ไฮไลต์</span></button>
          <button type="button" data-sx="save" aria-pressed="${saved}">${saved ? '★' : '☆'} <span>${saved ? 'บันทึกแล้ว' : 'บันทึก'}</span></button>
          <button type="button" data-sx="note" aria-pressed="${!!note}">📝 <span>โน้ต</span></button>
          <button type="button" data-sx="copy">📋 <span>คัดลอก</span></button>
          <button type="button" data-sx="share">↗ <span>แชร์</span></button>
          <button type="button" data-sx="full" aria-pressed="false">⤢ <span>โหมดอ่าน</span></button>
          <button type="button" data-sx="dark" aria-pressed="${dark}">🌙 <span>กลางคืน</span></button>
          <button type="button" data-sx="list">★ <span>ที่บันทึกไว้</span></button>
        </div>
        <div class="sx-note"${note ? '' : ' hidden'}><label for="sx-note-t">📝 โน้ตของฉัน <small>เก็บในเครื่องนี้</small></label><textarea id="sx-note-t" rows="3" maxlength="2000" placeholder="จดสิ่งที่อยากจำเกี่ยวกับมาตรานี้…">${esc(note)}</textarea></div>
        ${match ? `${long ? `<nav class="sx-nav" aria-label="วรรคในมาตรานี้">${paras.map((p, i) => `<a href="#sx-p${i}" data-sxp="${i}">วรรค ${toTh(i + 1)}</a>`).join('')}</nav>` : ''}
        <div class="sx-legend${hlOn ? '' : ' off'}"><span class="gd-term t-term demo" aria-hidden="true">📘 คำศัพท์</span><span class="gd-term t-right demo" aria-hidden="true">⚖️ สิทธิ/หน้าที่</span><span class="gd-term t-ban demo" aria-hidden="true">⛔ ข้อห้าม/ข้อยกเว้น</span>${hl && hl.m ? '<span><mark class="gd-match">ประโยคที่คุณกดมา</mark></span>' : ''}<small>แตะคำที่มีเส้นประเพื่อดูความหมาย</small></div>${hlOn ? firstTip() : ''}
        <article class="sx-text" style="--sxfs:${fs}px"><h3 class="sx-no">${esc(d.number)}</h3>${paras.map((p, i) => `<div class="sx-p" id="sx-p${i}">${long ? `<span class="sx-pl">วรรค ${toTh(i + 1)}</span>` : ''}<p>${sigHtml(p.text, false)}</p>${p.items.length ? `<ol class="sx-items">${p.items.map(x => { const [c, t] = itemTag(x); const mm = /^\(([๐-๙0-9]+)\)\s*/.exec(x); return `<li class="sx-it"><div class="sx-ith"><span class="sx-itn">ข้อ (${esc(mm ? mm[1] : '')})</span><span class="sx-tag ${c}">${t}</span></div><p>${sigHtml(mm ? x.slice(mm[0].length) : x, false)}</p></li>`; }).join('')}</ol>` : ''}</div>`).join('')}</article>` : ''}
        <div class="sx-blocks">
          ${blk(1, 'risk', '⚠️ ถ้าไม่ปฏิบัติตาม จะเกิดอะไรขึ้น?', `<div data-risk>${risk.length ? `<p class="sx-k">ในมาตรานี้เอง</p><ul>${risk.map(x => `<li><q>${esc(x)}</q></li>`).join('')}</ul>` : ''}<p class="sx-load">กำลังค้นบทกำหนดโทษที่อ้างถึงมาตรานี้…</p></div><small class="sx-q">ยกจากตัวบทในกฎหมายฉบับเดียวกันเท่านั้น · ไม่แต่งโทษขึ้นเอง</small>`)}
          ${blk(1, 'ex', '📍 ตัวอย่างสถานการณ์จริง', `<div data-ex>${here.length ? `<p class="sx-k">ในคู่มือนี้</p><ul>${here.map(x => `<li><a href="#${esc(x.id)}" data-sxgo="${esc(x.id)}">${esc(x.q)}</a></li>`).join('')}</ul>` : ''}<p class="sx-load">กำลังหาคู่มือเรื่องอื่นที่ใช้มาตรานี้…</p></div>`)}
          ${duty.length ? blk(2, 'chk', `✅ เช็กลิสต์จากมาตรานี้ <span class="sx-cnt">${toTh(chk.filter(Boolean).length)}/${toTh(duty.length)}</span>`, `<ul class="sx-chk">${duty.map((x, i) => `<li><label><input type="checkbox" data-chk="${i}"${chk[i] ? ' checked' : ''}><span>${esc(x)}</span></label></li>`).join('')}</ul><small class="sx-q">สร้างจากประโยค "ต้อง… / มีหน้าที่…" ในตัวบท · ไม่ใช่รายการหน้าที่ครบถ้วนตามกฎหมาย</small>`) : ''}
          ${blk(3, 'rel', '🔗 มาตราที่เกี่ยวข้อง', `${outRefs.length ? `<p class="sx-k">มาตรานี้อ้างถึง</p><div class="sx-refs">${outRefs.map(x => `<button type="button" data-ref="${esc(x)}">มาตรา ${esc(x)}</button>`).join('')}</div>` : ''}<div data-rel><p class="sx-load">กำลังค้นมาตราที่อ้างถึงมาตรานี้…</p></div>`)}
          ${quiz ? blk(3, 'quiz', '🧠 ทดสอบความเข้าใจ', `<p class="sx-qq">ตามมาตรานี้ “…${esc(quiz.ctx)} <b>${esc(quiz.lead)} ____ ${esc(quiz.unit)}</b>” ช่องว่างคือเท่าไร?</p><div class="sx-opts">${quiz.opts.map(o => `<button type="button" data-qz="${o}">${fmtN(o)} ${esc(quiz.unit)}</button>`).join('')}</div><p class="sx-qr" aria-live="polite"></p><small class="sx-q">คำถามสร้างจากตัวเลขในตัวบทมาตรานี้</small>`) : ''}
        </div>
        <section class="sx-doc" data-doc aria-labelledby="sxdoc-h"><header class="sx-dh">${DOC_SHIELD}<h4 id="sxdoc-h">เอกสารอ้างอิงทางกฎหมาย</h4></header><p class="sx-load">กำลังโหลดข้อมูลเอกสารทางการ…</p></section>
        <p class="sx-ai">💡 อยากถามเรื่องของคุณเอง? ใช้ <a href="/">ตรวจสัญญา</a> หรือดูคู่มือที่เกี่ยวข้องด้านบน</p>
        ${d.slug ? `<div class="gd-sbtns"><a class="p" href="/library/${esc(d.slug)}#${esc(keyId(d.key))}">เปิดในคลังกฎหมาย</a><a class="sx-pdfb" href="/law-print.html?slug=${encodeURIComponent(d.slug)}&amp;sec=${encodeURIComponent(d.key)}" title="ฉบับจัดพิมพ์โดย Vellum · ไม่ใช่เอกสารทางราชการ">⬇ PDF</a></div>` : '<p class="sx-nolib">มาตรานี้ยังไม่ได้นำเข้าคลังกฎหมาย · ข้อความด้านบนมาจากฉบับรวมของสำนักงานคณะกรรมการกฤษฎีกา</p>'}`;
      const applyLv = n => { $c.querySelectorAll('[data-lv]').forEach(x => { x.hidden = +x.dataset.lv > n; }); $c.querySelectorAll('[data-lvset]').forEach(b => b.setAttribute('aria-selected', +b.dataset.lvset === n)); };
      applyLv(lv);
      const $t = $c.querySelector('.sx-text');
      if ($t && hl && hl.m) {
        const hit = hl.m.hit.trim(), walker = document.createTreeWalker($t, NodeFilter.SHOW_TEXT);
        const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
        const flat = nodes.map(n => n.nodeValue).join(''), at = flat.indexOf(hit.slice(0, 40));
        if (at >= 0) { let pos = 0; for (const n of nodes) { const L = n.nodeValue.length; if (pos + L > at) { const off = at - pos, mm = document.createElement('mark'); mm.className = 'gd-match'; const r = document.createRange(); r.setStart(n, off); r.setEnd(n, Math.min(L, off + hit.length)); try { r.surroundContents(mm); requestAnimationFrame(() => mm.scrollIntoView({ block: 'center', behavior: 'smooth' })); } catch {} break; } pos += L; } }
      }
      if ($t && hlOn) wrapTerms([...$t.querySelectorAll('.sx-p > p, .sx-it > p')], { sheet: true, max: 4 });
      // ข้อมูลที่ต้องค้นเพิ่ม (โหลดตามหลัง ไม่ให้แผ่นช้า)
      docP.then(r => { if ($sh._tok === token) renderDocs($c.querySelector('[data-doc]'), r, d); });
      relP.then(r => {
        const items = (r && r.items) || [], pen = items.filter(x => x.penalty), oth = items.filter(x => !x.penalty);
        const $r = $c.querySelector('[data-risk]'), $l = $c.querySelector('[data-rel]');
        if ($r) { $r.querySelector('.sx-load')?.remove(); $r.insertAdjacentHTML('beforeend', pen.length ? `<p class="sx-k">บทกำหนดโทษที่อ้างถึงมาตรานี้</p><ul>${pen.map(x => `<li><button type="button" class="sx-lnk" data-ref="${esc(toTh(x.key))}">${esc(x.number)}</button> <q>${esc(x.snippet)}…</q></li>`).join('')}</ul>` : (risk.length ? '' : '<p class="sx-none">ยังไม่พบบทกำหนดโทษที่อ้างถึงมาตรานี้โดยตรงในฉบับเดียวกัน · ผลทางแพ่ง (เช่น เรียกค่าเสียหาย) อาจยังมีตามหลักทั่วไป ดูคำอธิบายในคู่มือ</p>')); }
        if ($l) { $l.innerHTML = items.length ? `<p class="sx-k">มาตราที่อ้างถึงมาตรานี้</p><ul>${items.map(x => `<li><button type="button" class="sx-lnk" data-ref="${esc(toTh(x.key))}">${esc(x.number)}</button>${x.penalty ? ' <span class="sx-tag r">บทกำหนดโทษ</span>' : ''} <q>${esc(x.snippet)}…</q></li>`).join('')}</ul>` : (outRefs.length ? '' : '<p class="sx-none">ไม่พบการอ้างถึงกันในฉบับเดียวกัน</p>'); }
      });
      exP.then(r => {
        const $e = $c.querySelector('[data-ex]'); if (!$e) return;
        const cur = (location.pathname.split('/')[2] || ''), other = ((r && r.items) || []).filter(x => x.slug !== decodeURIComponent(cur) && x.q).slice(0, 4);
        $e.querySelector('.sx-load')?.remove();
        if (other.length) $e.insertAdjacentHTML('beforeend', `<p class="sx-k">ในคู่มือเรื่องอื่น</p><ul>${other.map(x => `<li><a href="/guide/${encodeURIComponent(x.slug)}#${esc(x.id)}">${esc(x.q)}</a> <small>${esc(x.categoryIcon || '')} ${esc(x.title.length > 46 ? x.title.slice(0, 44) + '…' : x.title)}</small></li>`).join('')}</ul>`);
        else if (!here.length) $e.insertAdjacentHTML('beforeend', '<p class="sx-none">ยังไม่มีคู่มือที่ยกตัวอย่างมาตรานี้</p>');
      });
      const txt = `${d.title} ${d.number}\n${d.body}`;
      let speaking = false;
      const $note = $c.querySelector('.sx-note textarea');
      let nt; $note.addEventListener('input', () => { clearTimeout(nt); nt = setTimeout(() => { const all = lsGet(SEC_NOTE_KEY, {}); if ($note.value.trim()) all[sid] = $note.value.trim(); else delete all[sid]; lsSet(SEC_NOTE_KEY, all); }, 400); });
      $c.addEventListener('change', e => {
        const cb = e.target.closest('[data-chk]'); if (!cb) return;
        const all = lsGet(SEC_CHK_KEY, {}), arr = all[sid] || []; arr[+cb.dataset.chk] = cb.checked; all[sid] = arr; lsSet(SEC_CHK_KEY, all);
        const n = arr.filter(Boolean).length, cnt = $c.querySelector('.sx-cnt'); if (cnt) cnt.textContent = `${toTh(n)}/${toTh(duty.length)}`;
      });
      $c.addEventListener('click', async e => {
        const lvb = e.target.closest('[data-lvset]'); if (lvb) { const n = +lvb.dataset.lvset; lsSet(SEC_LV_KEY, n); applyLv(n); return; }
        const p = e.target.closest('[data-sxp]'); if (p) { e.preventDefault(); $sh.querySelector('#sx-p' + p.dataset.sxp)?.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); return; }
        const go = e.target.closest('[data-sxgo]'); if (go) { e.preventDefault(); const id = go.dataset.sxgo; closeSheet(() => document.getElementById(id)?.scrollIntoView({ block: 'start', behavior: 'smooth' })); return; }
        const rf = e.target.closest('[data-ref]'); if (rf) { openCite(fakeCite(law, rf.dataset.ref.replace(/[๐-๙]/g, c => '๐๑๒๓๔๕๖๗๘๙'.indexOf(c)))); return; }
        const qz = e.target.closest('[data-qz]'); if (qz && quiz) {
          const ok = +qz.dataset.qz === quiz.v;
          $c.querySelectorAll('[data-qz]').forEach(b => { b.disabled = true; if (+b.dataset.qz === quiz.v) b.classList.add('ok'); });
          if (!ok) qz.classList.add('no');
          $c.querySelector('.sx-qr').innerHTML = `${ok ? '✓ ถูกต้อง!' : `ยังไม่ใช่ · คำตอบคือ <b>${fmtN(quiz.v)} ${esc(quiz.unit)}</b>`}<br><q>…${esc(quiz.sentence)}…</q>`;
          return;
        }
        const b = e.target.closest('[data-sx]'); if (!b) return;
        const k = b.dataset.sx;
        if (k === 'fs-' || k === 'fs+') { const v = Math.max(15, Math.min(22, lsGet(SEC_FS_KEY, 17) + (k === 'fs+' ? 1 : -1))); lsSet(SEC_FS_KEY, v); $t?.style.setProperty('--sxfs', v + 'px'); }
        else if (k === 'hl') { lsSet(SEC_HL_KEY, !lsGet(SEC_HL_KEY, true)); openCite(btn, hl, { replace: true }); }
        else if (k === 'note') { const box = $c.querySelector('.sx-note'); box.hidden = !box.hidden; b.setAttribute('aria-pressed', !box.hidden); if (!box.hidden) $note.focus(); }
        else if (k === 'full') { const on = $sh.classList.toggle('full'); b.setAttribute('aria-pressed', on); }
        else if (k === 'dark') { const on = $sh.classList.toggle('dark'); lsSet(SEC_DARK_KEY, on); b.setAttribute('aria-pressed', on); }
        else if (k === 'list') openSaved();
        else if (k === 'copy') { const ok = await copyText(`${txt}\n\n(ที่มา: ${d.slug ? `คลังกฎหมาย Vellum · ${location.origin}/library/${d.slug}` : 'ฉบับรวมสำนักงานคณะกรรมการกฤษฎีกา'})`); b.querySelector('span').textContent = ok ? 'คัดลอกแล้ว' : 'คัดลอกไม่ได้'; setTimeout(() => { b.querySelector('span').textContent = 'คัดลอก'; }, 1800); }
        else if (k === 'save') {
          const list = lsGet(SEC_SAVE_KEY, []), i = list.findIndex(x => x.law === law && x.sec === sec);
          if (i >= 0) list.splice(i, 1); else list.unshift({ law, sec, slug: d.slug, key: d.key, at: Date.now() });
          lsSet(SEC_SAVE_KEY, list.slice(0, 200)); const on = i < 0;
          b.setAttribute('aria-pressed', on); b.innerHTML = `${on ? '★' : '☆'} <span>${on ? 'บันทึกแล้ว' : 'บันทึก'}</span>`; toast(on ? '★ บันทึกมาตรานี้ไว้ในเครื่องนี้แล้ว' : 'เอาออกจากที่บันทึกแล้ว');
        }
        else if (k === 'share') {
          const url = d.slug ? `${location.origin}/library/${d.slug}#${keyId(d.key)}` : location.href, title = `${lawShort(law)} มาตรา ${toTh(sec)}`;
          try { if (navigator.share) await navigator.share({ title, url }); else { await copyText(url); toast('คัดลอกลิงก์มาตรานี้แล้ว'); } } catch {}
        }
        else if (k === 'say') {
          if (!('speechSynthesis' in window)) { toast('เครื่องนี้ยังไม่รองรับการอ่านออกเสียง'); return; }
          if (speaking) { speechSynthesis.cancel(); speaking = false; b.setAttribute('aria-pressed', 'false'); b.querySelector('span').textContent = 'ฟัง'; return; }
          speechSynthesis.cancel();
          const u = new SpeechSynthesisUtterance(`${d.number} ${d.body}`.replace(/\s+/g, ' ')); u.lang = 'th-TH';
          const v = speechSynthesis.getVoices().find(x => /^th/i.test(x.lang)); if (v) u.voice = v;
          u.rate = 0.95; u.onend = u.onerror = () => { speaking = false; b.setAttribute('aria-pressed', 'false'); const s = b.querySelector('span'); if (s) s.textContent = 'ฟัง'; };
          speechSynthesis.speak(u); speaking = true; b.setAttribute('aria-pressed', 'true'); b.querySelector('span').textContent = 'หยุด';
        }
      });
    } catch (e) {
      $c.innerHTML = `<p class="gd-src warn">${esc(e.message)}</p>${easy ? `<div class="gd-easy"><b>แปลง่าย ๆ:</b> ${esc(easy)}</div>` : ''}`;
    }
  }

  // ---------- เริ่ม ----------
  const parts = location.pathname.replace(/\/+$/, '').split('/');
  const mine = new URLSearchParams(location.search).get('mine');
  if (parts[1] === 'guide' && parts[2]) viewGuide(decodeURIComponent(parts[2])); else if (mine != null) viewMine(mine); else viewList();
  // 🔀 ตัวสลับมุมมอง: แคปซูลกระจกสีกรม 2 ตัวเลือก (นิตยสาร | ปกติ) ตัวชี้ส้มเลื่อนนุ่ม · ลอยขึ้นตอนเลื่อนผ่านรายการ · จำไว้ในเครื่อง
  (() => {
    const box = document.createElement('div'); box.className = 'gd-lay-t'; box.setAttribute('role', 'radiogroup'); box.setAttribute('aria-label', 'มุมมองรายการคู่มือ'); box.hidden = true;
    box.innerHTML = '<i class="gd-lay-ind" aria-hidden="true"></i>'
      + '<button type="button" role="radio" data-lay="ed"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="8" rx="2"/><rect x="3.5" y="14" width="7.5" height="6.5" rx="2"/><rect x="13" y="14" width="7.5" height="6.5" rx="2"/></svg><span>นิตยสาร</span></button>'
      + '<button type="button" role="radio" data-lay="plain"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="4" width="17" height="4.5" rx="1.6"/><rect x="3.5" y="10" width="17" height="4.5" rx="1.6"/><rect x="3.5" y="16" width="17" height="4.5" rx="1.6"/></svg><span>ปกติ</span></button>' + '<button type="button" class="gd-lay-x" data-lay-x aria-label="ซ่อนตัวสลับมุมมอง" title="ซ่อน"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7 7 17"/></svg></button>'
      + '<button type="button" class="gd-lay-mini" data-lay-open aria-label="แสดงตัวสลับมุมมอง" title="มุมมอง"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="7" height="7" rx="1.8"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.8"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.8"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.8"/></svg></button>';
    const plain = () => LS.get('gdLayout') !== 'ed';   // คนมาครั้งแรก = ปกติเสมอ (นิตยสารเฉพาะคนที่กดเลือกเอง)
    const paint = () => { const p = plain(); box.classList.toggle('is-plain', p); box.querySelectorAll('[data-lay]').forEach(x => x.setAttribute('aria-checked', String((x.dataset.lay === 'plain') === p))); };
    const mini = v => { box.classList.toggle('is-mini', v); LS.set('gdLayMini', v ? '1' : ''); };
    box.classList.toggle('is-mini', LS.get('gdLayMini') === '1');
    box.addEventListener('click', e => {
      if (e.target.closest('[data-lay-x]')) { mini(true); return; }
      if (e.target.closest('[data-lay-open]')) { mini(false); return; }
      const t = e.target.closest('[data-lay]'); if (!t) return;
      const p = t.dataset.lay === 'plain'; if (p === plain()) return;
      LS.set('gdLayout', p ? 'plain' : 'ed');
      const anchor = [...document.querySelectorAll('.gd-grid[data-ed] > .gd-lc')].find(a => a.getBoundingClientRect().bottom > 120);
      document.querySelectorAll('.gd-grid[data-ed]').forEach(g => g.classList.toggle('gd-ed', !p));
      anchor?.scrollIntoView({ block: 'start' }); scrollBy(0, -130);
      paint(); box.classList.remove('shine'); void box.offsetWidth; box.classList.add('shine');
    });
    paint(); document.body.appendChild(box);
    let raf = 0;
    const check = () => { raf = 0; const g = document.querySelector('.gd-grid[data-ed]'); if (!g) { box.hidden = true; box.classList.remove('on'); return; } box.hidden = false;
      const r = g.getBoundingClientRect(); box.classList.toggle('on', r.top < innerHeight * .6 && document.querySelector('.gd-res')?.getBoundingClientRect().bottom > innerHeight * .5); };
    addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(check); }, { passive: true });
    new MutationObserver(() => { if (!raf) raf = requestAnimationFrame(check); }).observe($main, { childList: true, subtree: false });
    setTimeout(check, 800);
  })();
  // ซิงก์กับบัญชีหลังหน้าแรกขึ้น แล้วอัปเดตป้ายบนการ์ดในที่ · กดย้อนกลับ (bfcache) ก็อัปเดตทันที
  syncReads().then(ch => { if (ch) { if (mine != null) viewMine(mine); else paintReads(); } else if (acct) { const a = document.querySelector('[data-acct]'); if (a) a.textContent = '☁️ ซิงก์เรื่องที่อ่านจบกับบัญชีแล้ว · ตรงกันทุกเครื่อง'; } });
  addEventListener('pageshow', e => { if (e.persisted) { paintReads(); syncReads().then(ch => { if (ch) paintReads(); }); } });
})();
