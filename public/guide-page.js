/* Vellum เรียนรู้ — /guide (รายการ) และ /guide/<slug> (อ่าน — ปิดฟัง/ดูคลิปไว้ก่อน)
   เนื้อหามาจาก /api/guides · ตัวบทมาตรามาจาก /api/lib/cite · ใส่ลงหน้าด้วย esc() เสมอ
   เสียงอ่านใช้ Web Speech API ของเบราว์เซอร์ (ไม่มีค่าใช้จ่าย ไม่ส่งข้อมูลออกนอกเครื่อง) */
(() => {
  'use strict';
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

  async function get(url) {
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
  const hlA = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<mark class="gd-hl">$1</mark>');   // คำสำคัญในคำตอบ/สรุป
  const hlB = s => esc(s || '').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');   // กรอบคำพูดการ์ตูน
  // เลือกท่าผสมของน้องม้วนให้ไม่ซ้ำ (ชื่อท่าเดิม → ท่าผสมในตระกูลเดียวกัน แบบคงที่ตาม slug)
  const pickMood = (mood, seed, prev) => (window.VCMascot && VCMascot.pick) ? VCMascot.pick(mood || 'curious', seed, prev) : mood;
  const mascot = (mood, size) => (window.VCMascot && typeof VCMascot.svg === 'function') ? VCMascot.svg(mood || 'curious', size) : '';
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
      el.innerHTML = `<div class="gd-lc-amb">${scene(sc, 'a' + k)}</div><div class="gd-lc-frame">${scene(sc, 'c' + k)}<span class="gd-lc-mz">${mascot(el.dataset.mz, 74)}</span></div>`;
    };
    if (!('IntersectionObserver' in window)) { imgs.forEach(draw); return; }
    cardIO?.disconnect();
    cardIO = new IntersectionObserver(es => es.forEach(e => {
      const card = e.target.closest('.gd-lc');
      if (e.isIntersecting) { draw(e.target); card?.classList.remove('is-off'); } else card?.classList.add('is-off');
    }), { rootMargin: '400px 0px' });
    imgs.forEach(el => cardIO.observe(el));
  }

  // หน้ารวม: ขอการ์ดจากเซิร์ฟเวอร์ทีละ 24 ใบต่อหมวด (ปุ่ม "ดูเพิ่ม") และค้นหาที่เซิร์ฟเวอร์ → คู่มือหลักหมื่นเรื่องก็ไม่หนักเครื่อง
  const PAGE = 24;
  let cardK = 0;
  const listUrl = (o) => '/api/guides?' + new URLSearchParams(Object.entries({ limit: PAGE, ...o }).filter(([, v]) => v !== '' && v != null)).toString();
  const lcard = g => `<a class="gd-lc" href="/guide/${esc(g.slug)}">
          <div class="gd-lc-img" aria-hidden="true" data-sc="${esc(g.scene)}" data-mz="${esc(pickMood(g.mood, g.slug + '#c'))}" data-k="${++cardK}"></div>
          <div class="gd-lc-body">
            <span class="gd-lc-tag"><span class="gd-lc-cat">${g.categoryIcon ? esc(g.categoryIcon) + ' ' : ''}${esc(g.category)}</span>คู่มือ${g.minutes ? ` · ${toTh(g.minutes)} นาที` : ''}${g.reviewed ? '' : '<span class="gd-lc-draft">ฉบับร่าง</span>'}</span>
            <h3>${esc(g.title)}</h3>
            <p>${hl(g.cardText || g.intro)}</p>
            <span class="gd-lc-go">อ่านคู่มือ →</span>
          </div></a>`;
  const moreBtn = G => {
    const left = G.count - G.offset - G.items.length;
    return left > 0 ? `<button type="button" class="gd-more" data-more="${esc(G.name)}" data-next="${G.offset + G.items.length}"><span>ดูเพิ่มอีก ${toTh(Math.min(PAGE, left).toLocaleString('en-US'))} เรื่อง <span aria-hidden="true">↓</span></span>${left > PAGE ? `<small>เหลืออีก ${toTh(left.toLocaleString('en-US'))} เรื่อง</small>` : ''}</button>` : '';
  };
  const secHtml = G => `<section class="gd-sec" data-sec="${esc(G.name)}">
            <h2>${G.icon ? `<span class="gd-ic" aria-hidden="true">${esc(G.icon)}</span>` : ''}${esc(G.name)}<span class="gd-sec-n">${toTh(G.count.toLocaleString('en-US'))} เรื่อง</span></h2>
            ${G.note ? `<p class="gd-sec-d">${esc(G.note)}</p>` : ''}
            <div class="gd-grid">${G.items.map(lcard).join('')}</div>${moreBtn(G)}</section>`;

  async function viewList() {
    document.querySelector('.gd-toc')?.remove(); document.body.classList.remove('gd-has-toc'); progOff?.(); spotOff?.();
    document.title = 'เรียนรู้กฎหมายแบบภาษาง่าย · Vellum';
    try {
      const d = await get(listUrl({}));
      const all = d.all || [];
      const sum = all.reduce((n, c) => n + c.count, 0);
      $main.classList.add('is-list');
      const side = all.length ? `<aside class="gd-side" aria-label="ค้นหาและเลือกหมวด">
          <label class="gd-search"><span class="gd-sr">ค้นหาคู่มือ</span><input type="search" placeholder="ค้นหา เช่น ลาคลอด" autocomplete="off" maxlength="80"></label>
          <p class="gd-side-h">หมวด</p>
          <button type="button" class="gd-side-c on" aria-pressed="true" data-cat=""><span>ทั้งหมด</span><b>${toTh(sum.toLocaleString('en-US'))}</b></button>
          ${all.map(c => `<button type="button" class="gd-side-c" aria-pressed="false" data-cat="${esc(c.name)}"><span>${c.icon ? esc(c.icon) + ' ' : ''}${esc(c.name)}</span><b>${toTh(c.count.toLocaleString('en-US'))}</b></button>`).join('')}
        </aside>` : '';
      $main.innerHTML = `<h1 class="gd-lh">รู้ก่อนเซ็น<em>เรื่องที่คุณเจอ</em></h1>
        <p class="gd-lsub">อ่านง่าย ภาษาง่าย พร้อมตัวบทจริงทุกข้อ</p>
        ${d.isAdmin ? '<div class="gd-draft">คุณเห็นคู่มือฉบับร่างด้วยเพราะเป็นแอดมิน · คนทั่วไปจะเห็นเฉพาะเรื่องที่ตั้ง "reviewed": true แล้ว</div>' : ''}
        ${all.length > 1 ? `<nav class="gd-chips" aria-label="เลือกหมวด"><button type="button" class="on" aria-pressed="true" data-cat="">ทั้งหมด</button>${all.map(c => `<button type="button" aria-pressed="false" data-cat="${esc(c.name)}">${c.icon ? esc(c.icon) + ' ' : ''}${esc(c.name)}</button>`).join('')}</nav>` : ''}
        <div class="gd-lay">${side}<div class="gd-lmain"><div class="gd-res"></div></div></div>`;
      const $res = $main.querySelector('.gd-res');
      const chips = [...$main.querySelectorAll('.gd-chips button, .gd-side-c')];
      const $q = $main.querySelector('.gd-search input');
      let cat = '', q = '', ticket = 0;
      const render = r => {
        $res.innerHTML = r.cats.length ? r.cats.map(secHtml).join('')
          : (sum ? '<p class="gd-empty gd-nofind">ไม่พบคู่มือที่ตรงกับคำค้น ลองคำอื่นดูนะครับ</p>' : '<p class="gd-empty">ยังไม่มีเรื่องที่เผยแพร่ เร็ว ๆ นี้จะมีเพิ่มครับ</p>');
        lazyCards();
      };
      const reload = async () => {
        const my = ++ticket;
        $res.setAttribute('aria-busy', 'true');
        try { const r = await get(listUrl({ cat, q })); if (my === ticket) render(r); }
        catch (e) { if (my === ticket) $res.innerHTML = errBox(e); }
        finally { if (my === ticket) $res.removeAttribute('aria-busy'); }
      };
      render(d);
      chips.forEach(b => b.addEventListener('click', () => {
        cat = b.dataset.cat;
        chips.forEach(x => { const on = x.dataset.cat === cat; x.classList.toggle('on', on); x.setAttribute('aria-pressed', String(on)); });
        reload();
      }));
      let tq = 0;
      if ($q) $q.addEventListener('input', () => { clearTimeout(tq); tq = setTimeout(() => { const v = $q.value.trim(); if (v !== q) { q = v; reload(); } }, 300); });
      // ปุ่ม "ดูเพิ่ม" ของแต่ละหมวด: ขอการ์ดชุดถัดไปแล้วต่อท้าย
      $res.addEventListener('click', async e => {
        const btn = e.target.closest('.gd-more');
        if (!btn || btn.disabled) return;
        btn.disabled = true;
        const my = ticket;
        try {
          const r = await get(listUrl({ cat: btn.dataset.more, q, offset: btn.dataset.next }));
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

  // ---------- อ่านคู่มือ ----------
  const citeBtn = c => c.law
    ? `<button type="button" class="gd-law" data-law="${esc(c.law)}" data-sec="${esc(c.sec)}" data-easy="${esc(c.easy || '')}">${esc(lawShort(c.law))} มาตรา ${esc(toTh(c.sec))} ›</button>`
    : `<span class="gd-law ext" title="${esc(c.note || '')}">${esc(c.label)}</span>`;

  async function viewGuide(slug) {
    $main.classList.remove('is-list');
    let g;
    try { g = await get('/api/guides/' + encodeURIComponent(slug)); }
    catch (e) { $main.innerHTML = e.status === 404 ? `<div class="lb-band"><div><b>ไม่พบคู่มือนี้</b><br><a href="/guide">ดูเรื่องทั้งหมด</a></div></div>` : errBox(e); return; }
    await comicReady(g.sections.map(s => s.panel && s.panel.scene));
    document.title = g.title + ' · เรียนรู้ · Vellum';
    let n = 0, qn = 0;
    const coverMood = pickMood(g.mood, g.slug + '#c');
    let prevMood = coverMood;
    $main.innerHTML = `
      ${g.reviewed ? '' : `<div class="gd-draft" role="note">ฉบับร่าง · ยังไม่ผ่านการตรวจโดยนักกฎหมาย${g.isAdmin ? ' · ตอนนี้เห็นเฉพาะแอดมิน' : ''}</div>`}
      <div class="gd-crumb"><a href="/guide">เรียนรู้</a> › ${esc(g.category)}</div>
      ${g.coverLines.length ? `<div class="gd-cover"${window.VCComic ? ` data-bg="${esc(g.scene)}"` : ''}${g.coverLayout ? ` data-layout="${esc(g.coverLayout)}"` : ''}>${window.VCComic ? VCComic.coverBg(g.scene) : ''}
        ${g.coverLayout === 'banner' && window.VCComic && VCComic.coverWide && VCComic.coverWide(g.scene) ? `<div class="gd-cover-art" aria-hidden="true">${VCComic.coverWide(g.scene, 'cw')}<span class="gd-cover-m">${mascot(coverMood, 78)}</span></div>`
          : scene(g.scene, 'cv') ? `<div class="gd-cover-art" aria-hidden="true">${scene(g.scene, 'cv')}<span class="gd-cover-m">${mascot(coverMood, 66)}</span></div>`
          : `<div class="gd-cover-m" aria-hidden="true">${mascot(coverMood, 112)}</div>`}
        <div class="gd-cover-t"><small>${g.categoryIcon ? esc(g.categoryIcon) + ' ' : ''}คู่มือ · ${esc(g.category)}</small>
          <h1 data-say>${g.coverLines.map((l, i) => `<span>${i ? `<em>${esc(l)}</em>` : esc(l)}</span>`).join(' ')}</h1></div>
      </div>` : `<h1 class="gd-h1" data-say>${esc(g.title)}</h1>`}
      <div class="gd-meta">
        ${g.minutes ? `<span class="gd-chip">อ่าน ${toTh(g.minutes)} นาที</span>` : ''}
        ${g.updated ? `<span class="gd-chip">อัปเดต ${esc(thDate(g.updated))}</span>` : ''}
        ${g.reviewed ? `<span class="gd-chip ok">✓ ตรวจโดยนักกฎหมาย${g.reviewer ? ' · ' + esc(g.reviewer) : ''}</span>` : '<span class="gd-chip wait">⏳ รอนักกฎหมายตรวจ</span>'}
      </div>
      ${g.summary.length ? `<div class="gd-sum" data-say><h2>สรุปใน 30 วินาที</h2><ul>${g.summary.map(s => `<li>${hlA(s)}</li>`).join('')}</ul></div>` : ''}
      <div id="gd-body">
      ${g.sections.map(s => `<h2 class="gd-h2" id="gd-s${n + 1}" data-say><span class="gd-n" aria-hidden="true">${++n}</span>${esc(s.title)}</h2>
        ${s.panel && window.VCComic ? VCComic.panel(s.panel.scene, (prevMood = pickMood(s.panel.mood, g.slug + '#' + n, prevMood)), hlB(s.panel.say), 'ตอนที่ ' + n, 'p' + n, s.panel.layout, s.panel.bubble) : ''}
        ${s.items.map(it => `<div class="gd-item" id="q${++qn}" data-say><p class="gd-q">${esc(it.q)}</p><div class="gd-ans"><p class="gd-a">${hlA(it.a)}</p>
          ${it.cite.length ? `<div class="gd-cites">${it.cite.map(citeBtn).join('')}</div>` : ''}</div></div>`).join('')}`).join('')}
      ${g.redFlags.length ? `<h2 class="gd-h2" id="gd-flags" data-say>🚩 เจอแบบนี้ในสัญญา ระวัง</h2>${g.redFlags.map(f => `<div class="gd-flag" data-say><b>${esc(f.text)}</b>${f.note ? `<br>${esc(f.note)}` : ''}</div>`).join('')}` : ''}
      </div>
      ${g.cta ? `<div class="gd-cta"><p>${esc(g.cta.text)}</p><a href="${esc(g.cta.href)}">${esc(g.cta.button)}</a></div>` : ''}
      <p class="gd-disc">ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย · ตัวบทที่อ้างอิงดึงจากคลังกฎหมายของ Vellum (ฉบับรวมกฤษฎีกา) · หากมีข้อพิพาทควรปรึกษาทนายความ</p>`;

    $main.addEventListener('click', e => { const b = e.target.closest('button.gd-law'); if (b) openCite(b); });
    deskToc();
    readProgress();
    readNext(g);
    qLinks(g);
    resumeSpot(g);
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
        let ok = false;
        try { await navigator.clipboard.writeText(url); ok = true; } catch {
          const ta = document.createElement('textarea'); ta.value = url; ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select();
          try { ok = document.execCommand('copy'); } catch {} ta.remove();
        }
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

  // ---------- โหมดมืด: ตามการตั้งค่าเครื่อง หรือกดปุ่ม 🌙 ในแถบเมนู (จำไว้ในเครื่อง) ----------
  (() => {
    const mq = matchMedia('(prefers-color-scheme: dark)');
    const want = () => { const v = LS.get('gdTheme'); return v ? v === 'dark' : mq.matches; };
    let btn = null;
    const apply = () => {
      const d = want(); document.documentElement.classList.toggle('gd-dark', d);
      document.querySelector('meta[name="theme-color"]')?.setAttribute('content', d ? '#0B121C' : '#0E1A2B');
      if (btn) { btn.textContent = d ? '☀️ สว่าง' : '🌙 มืด'; btn.setAttribute('aria-label', d ? 'เปลี่ยนเป็นโหมดสว่าง' : 'เปลี่ยนเป็นโหมดมืด'); }
    };
    const nav = document.querySelector('.gd-subnav');
    if (nav) {
      btn = document.createElement('button'); btn.type = 'button'; btn.className = 'gd-theme';
      btn.addEventListener('click', () => { LS.set('gdTheme', want() ? 'light' : 'dark'); apply(); });
      nav.appendChild(btn);
    }
    mq.addEventListener?.('change', apply);
    apply();
  })();

  // ---------- แถบความคืบหน้าการอ่าน + น้องม้วนเดินตาม (อ่านจบ = ดีใจ) ----------
  let progOff = null;
  function readProgress() {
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
      walker.style.left = `calc(${(p * 100).toFixed(1)}% - ${(p * 34).toFixed(1)}px)`;
      bar.classList.add('walk'); clearTimeout(idle); idle = setTimeout(() => bar.classList.remove('walk'), 220);
      if (p >= 0.985 && !done) { done = true; walker.innerHTML = mascot('party', 34); bar.classList.add('done'); setTimeout(() => bar.classList.remove('done'), 3200); }
      else if (p < 0.9 && done) { done = false; walker.innerHTML = mascot('curious', 34); }
    };
    const on = () => { if (!raf) raf = requestAnimationFrame(calc); };
    addEventListener('scroll', on, { passive: true }); addEventListener('resize', on);
    calc(); bar.classList.remove('walk');
    progOff = () => { removeEventListener('scroll', on); removeEventListener('resize', on); bar.remove(); progOff = null; };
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
html.gd-dark { color-scheme: dark; --navy-900: #0B121C; --navy-800: #131D2B; --navy-700: #1A2636; --line: #273447; --ink: #E4E9F0; --ink-2: #B4BECC; --ink-3: #8592A6; --o-soft: #2A1F14; --o-text: #F2A65A; --shadow: none; }
html.gd-dark .gd-item { background: #131D2B; border-color: #273447; box-shadow: 0 3px 0 #070C13; }
html.gd-dark .gd-item::before { background: #F08A24; color: #1b1006; }
html.gd-dark .gd-n { background: #F08A24; color: #1b1006; }
html.gd-dark .gd-a { background: #1A2636; color: #C3CCD8; }
html.gd-dark .gd-hl, html.gd-dark .gd-sum .gd-hl { color: #FFE9C7; background: linear-gradient(transparent 58%, rgba(240, 138, 36, .42) 58%, rgba(240, 138, 36, .42) 94%, transparent 94%); }
html.gd-dark .gd-a .gd-hl:nth-of-type(n+3), html.gd-dark .gd-sum li .gd-hl:nth-of-type(n+3) { background: none; }
html.gd-dark .gd-sum { background: #1E1710; }
html.gd-dark .gd-flag { background: #2B171B; border-color: #4E2329; color: var(--ink-2); }
html.gd-dark .gd-flag b { color: #FF9AA3; }
html.gd-dark .gd-draft { background: #2E2812; color: #F0D98A; border-color: #4A3F1A; }
html.gd-dark .gd-chip.ok { background: #12302A; color: #6FD3AE; } html.gd-dark .gd-chip.wait { background: #2E2812; color: #F0D98A; }
html.gd-dark .gd-law { border-color: #5A3D1D; }
html.gd-dark .gd-cta { background: #131D2B; border: 1px solid #273447; }
html.gd-dark .gd-grid .gd-lc { background: #131D2B; border-color: #273447; color: var(--ink); box-shadow: none; }
html.gd-dark .gd-grid .gd-lc h3 { color: #E4E9F0; }
html.gd-dark .gd-grid .gd-lc p { color: var(--ink-2); }
html.gd-dark .gd-grid .gd-lc mark { background: rgba(240, 138, 36, .3); color: #FFE9C7; }
html.gd-dark .gd-search input { background-color: #131D2B; border-color: #273447; color: var(--ink); }
html.gd-dark .gd-sheet { background: #131D2B; color: var(--ink); }
html.gd-dark .gd-toc b { color: #8592A6; } html.gd-dark .gd-toc a { color: #9AA6B6; border-left-color: #273447; }
html.gd-dark .gd-toc a:hover { background: #131D2B; color: #fff; } html.gd-dark .gd-toc a.on { background: #1E1710; color: #fff; border-left-color: #F08A24; }
html.gd-dark .gd-qlink { color: #7D8AA0; } html.gd-dark .gd-qlink:hover { background: #1E1710; color: #F2A65A; }
html.gd-dark .gd-cover, html.gd-dark .gd-panel, html.gd-dark .gd-lc-img { filter: brightness(.92); }
html.gd-dark { --char-800: #1A2636; }
html.gd-dark .gd-stext { color: #D9DFE7; }
html.gd-dark .gd-easy { background: #142338; color: var(--ink-2); } html.gd-dark .gd-easy b { color: #8DBBF2; }
html.gd-dark .gd-src.warn { color: #F0C36A; }
html.gd-dark .gd-x { color: var(--ink); }
html.gd-dark .gd-sbtns > * { background: #1A2636; color: var(--ink); }
html.gd-dark .gd-side { background: #131D2B; border-color: #273447; }
html.gd-dark .gd-side-c { color: var(--ink-2); } html.gd-dark .gd-side-c b { background: #1A2636; color: var(--ink-3); }
html.gd-dark .gd-side-c:hover { background: #1A2636; } html.gd-dark .gd-side-c.on { background: #2A1F14; color: #F2A65A; }
html.gd-dark .gd-chips button { background: #131D2B; border-color: #273447; color: var(--ink-2); }
html.gd-dark .gd-toast { background: #E4E9F0; color: #0B121C; } html.gd-dark .gd-toast [data-x] { color: #44526A; }
@media (prefers-reduced-motion: reduce) { .gd-prog-m { animation: none !important; transition: none !important; } }`;
    document.head.appendChild(st);
  })();
  let tocObs = null;
  function deskToc() {
    document.querySelector('.gd-toc')?.remove(); tocObs?.disconnect();
    const hs = [...$main.querySelectorAll('.gd-h2[id]')];
    if (hs.length < 2) return;
    const nav = document.createElement('nav');
    nav.className = 'gd-toc'; nav.setAttribute('aria-label', 'สารบัญ');
    nav.innerHTML = '<b>ในเรื่องนี้</b>' + hs.map(h => `<a href="#${esc(h.id)}">${esc([...h.childNodes].filter(x => !(x.classList && x.classList.contains('gd-n'))).map(x => x.textContent).join('').trim())}</a>`).join('');
    nav.addEventListener('click', e => { const a = e.target.closest('a'); if (!a) return; e.preventDefault(); document.getElementById(a.getAttribute('href').slice(1))?.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
    document.body.appendChild(nav); document.body.classList.add('gd-has-toc');
    const as = [...nav.querySelectorAll('a')];
    const mark = () => { let k = 0; hs.forEach((h, i) => { if (h.getBoundingClientRect().top < innerHeight * 0.4) k = i; }); as.forEach((x, i) => x.classList.toggle('on', i === k)); };
    let raf = 0; const onScroll = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; mark(); }); };
    addEventListener('scroll', onScroll, { passive: true }); mark();
    tocObs = { disconnect: () => removeEventListener('scroll', onScroll) };
  }

  // ---------- แผ่นตัวบท ----------
  let lastFocus = null;
  function closeSheet() { document.querySelector('.gd-sheet-bg')?.remove(); document.removeEventListener('keydown', onKey); lastFocus?.focus(); }
  function onKey(e) { if (e.key === 'Escape') closeSheet(); }
  async function openCite(btn) {
    lastFocus = btn; closeSheet(); lastFocus = btn;
    const { law, sec, easy } = btn.dataset;
    const bg = document.createElement('div'); bg.className = 'gd-sheet-bg';
    bg.innerHTML = `<div class="gd-sheet" role="dialog" aria-modal="true" aria-labelledby="gd-sh-t"><div class="gd-grab" aria-hidden="true"></div>
      <div class="gd-sheet-h"><h2 id="gd-sh-t">${esc(lawShort(law))} มาตรา ${esc(toTh(sec))}</h2><button class="gd-x" type="button" aria-label="ปิด">✕</button></div>
      <div data-c><p class="gd-src">กำลังโหลดตัวบท…</p></div></div>`;
    bg.addEventListener('click', e => { if (e.target === bg || e.target.closest('.gd-x')) closeSheet(); });
    document.body.appendChild(bg); document.addEventListener('keydown', onKey);
    bg.querySelector('.gd-x').focus();
    const $c = bg.querySelector('[data-c]');
    try {
      const d = await get('/api/lib/cite?law=' + encodeURIComponent(law) + '&sec=' + encodeURIComponent(sec));
      $c.innerHTML = `<p class="gd-src${d.isCurrent ? '' : ' warn'}">${esc(d.title)} · ${d.isCurrent ? 'ตัวบทจากคลัง · ฉบับปัจจุบัน ✓' : 'ตัวบทจากคลัง · ⚠️ ยังไม่ยืนยันว่าเป็นฉบับปัจจุบัน'}</p>
        <div class="gd-stext"></div>
        ${easy ? `<div class="gd-easy"><b>แปลง่าย ๆ:</b> ${esc(easy)}</div>` : ''}
        <div class="gd-sbtns"><a class="p" href="/library/${esc(d.slug)}#${esc(keyId(d.key))}">เปิดในคลังกฎหมาย</a></div>`;
      $c.querySelector('.gd-stext').textContent = `${d.number} ${d.body}`;
    } catch (e) {
      $c.innerHTML = `<p class="gd-src warn">${esc(e.message)}</p>${easy ? `<div class="gd-easy"><b>แปลง่าย ๆ:</b> ${esc(easy)}</div>` : ''}`;
    }
  }

  // ---------- เริ่ม ----------
  const parts = location.pathname.replace(/\/+$/, '').split('/');
  if (parts[1] === 'guide' && parts[2]) viewGuide(decodeURIComponent(parts[2])); else viewList();
})();
