/* ===== 📚 ห้องสมุดกฎหมายมหัศจรรย์ของน้องม้วน (เฉพาะหน้าคลังกฎหมาย) =====
   - แสดงในพื้นที่เดิมใต้ปุ่มกลางวัน/กลางคืน ตอนกดสลับโหมด ~7 วิ แล้วจางหาย (ไม่มี popup ใหม่ แตะทะลุได้)
   - ฉากวนซ้ำลื่นไหล: น้องม้วนอ่านหนังสือ กะพริบตา พยักหน้า พลิกหน้า · หนังสือลอยจากชั้น · เอกสารปลิว · แสงทองจากหนังสือ · ฝุ่นประกาย
   - โทนกรมท่า ครีม ทอง · กลางคืนผนังกรมท่า ตะเกียงอุ่น / กลางวันผนังครีม แสงจากหน้าต่าง
   - แยกจากฉากตกปลาของหน้าเรียนรู้ (guide-theme-scene.js) โดยสิ้นเชิง
   - prefers-reduced-motion = ไม่แสดง */
(function () {
  'use strict';
  var RM = window.matchMedia ? matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  var card = null, timer = 0, blinkT = 0;

  var CSS = '' +
    '.ls-card{position:fixed;z-index:60;right:12px;width:240px;aspect-ratio:400/165;border-radius:16px;overflow:hidden;pointer-events:none;opacity:0;transform:translateY(-8px) scale(.97);transform-origin:100% 0;' +
    'transition:opacity .5s ease,transform .6s cubic-bezier(.2,.8,.2,1);box-shadow:0 16px 36px -12px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.12)}' +
    '.ls-card.in{opacity:1;transform:none}@media (min-width:821px){.ls-card{width:300px}}' +
    '.ls-card svg{display:block;width:100%;height:100%}' +
    '.ls-cap{position:absolute;left:8px;top:7px;padding:3px 9px;border-radius:999px;font:700 11px/1.35 "IBM Plex Sans Thai",system-ui,sans-serif;white-space:nowrap;opacity:0;transition:opacity .6s ease .9s;backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}' +
    '.ls-card.in .ls-cap{opacity:1}.ls-cap.n{background:rgba(10,18,40,.62);color:#F3E6C8;box-shadow:0 0 0 1px rgba(242,196,106,.3)}.ls-cap.d{background:rgba(255,250,240,.86);color:#6B4A12;box-shadow:0 0 0 1px rgba(201,150,60,.35)}' +
    '@media (min-width:821px){.ls-cap{font-size:12px}}' +
    /* วนลูปทั้งหมด */
    '.ls-fl{transform-box:fill-box;transform-origin:50% 50%;animation:lsFl 4.8s ease-in-out infinite}.ls-fl.b{animation-duration:5.6s;animation-delay:-2s}.ls-fl.c{animation-duration:4.2s;animation-delay:-1.1s}' +
    '@keyframes lsFl{0%,100%{transform:translateY(0) rotate(-4deg)}50%{transform:translateY(-7px) rotate(4deg)}}' +
    '.ls-cov{transform-box:fill-box;transform-origin:0 50%;animation:lsCov 4.8s ease-in-out infinite}.ls-fl.b .ls-cov{animation-duration:5.6s;animation-delay:-2s}' +
    '@keyframes lsCov{0%,15%,85%,100%{transform:scaleX(1)}40%,60%{transform:scaleX(-.85)}}' +
    '.ls-doc{animation:lsDoc 9s linear infinite}.ls-doc.b{animation-duration:12s;animation-delay:-5s}' +
    '@keyframes lsDoc{0%{transform:translate(-40px,30px) rotate(-12deg);opacity:0}10%{opacity:1}50%{transform:translate(200px,6px) rotate(8deg)}90%{opacity:1}100%{transform:translate(440px,22px) rotate(-6deg);opacity:0}}' +
    '.ls-page{transform-box:fill-box;transform-origin:0 50%;animation:lsPage 3.2s cubic-bezier(.45,0,.3,1) infinite}' +
    '@keyframes lsPage{0%,35%{transform:scaleX(1);opacity:1}65%{transform:scaleX(-1);opacity:1}66%,100%{transform:scaleX(-1);opacity:0}}' +
    '.ls-glow{transform-box:fill-box;transform-origin:50% 100%;animation:lsGlow 3.2s ease-in-out infinite}@keyframes lsGlow{0%,100%{opacity:.55;transform:scaleY(.92)}50%{opacity:.9;transform:scaleY(1.06)}}' +
    '.ls-dust{animation:lsDust 4s linear infinite;opacity:0}@keyframes lsDust{0%{opacity:0;transform:translate(0,0)}20%{opacity:1}100%{opacity:0;transform:translate(var(--dx,4px),-46px)}}' +
    '.ls-tw{animation:lsTw 2.6s ease-in-out infinite}@keyframes lsTw{0%,100%{opacity:.25}50%{opacity:1}}' +
    '.ls-nod{transform-box:fill-box;transform-origin:50% 90%;animation:lsNod 3.2s ease-in-out infinite}@keyframes lsNod{0%,30%,70%,100%{transform:rotate(0)}45%{transform:rotate(-3deg) translateY(1px)}55%{transform:rotate(1.5deg)}}' +
    '.ls-beam{animation:lsBeam 6s ease-in-out infinite}@keyframes lsBeam{0%,100%{opacity:.35}50%{opacity:.6}}' +
    '.ls-flick{animation:lsFlick 2.2s ease-in-out infinite}@keyframes lsFlick{0%,100%{opacity:.85}45%{opacity:1}60%{opacity:.75}}' +
    '.ls-hero{position:relative;width:100%;max-width:760px;margin:14px auto 16px;aspect-ratio:400/128;border-radius:22px;overflow:hidden;isolation:isolate;box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 10px 30px -14px rgba(60,40,10,.35),0 0 0 1px rgba(120,90,40,.14)}' +
    'html.gd-dark .ls-hero{box-shadow:0 1px 0 rgba(255,255,255,.05) inset,0 14px 34px -14px rgba(0,0,0,.6),0 0 0 1px rgba(148,170,200,.14)}' +
    '@media (max-width:640px){.ls-hero{aspect-ratio:400/165;border-radius:18px;margin:12px auto 14px}}' +
    '.ls-hero svg{position:absolute;inset:0;display:block;width:100%;height:100%;transition:opacity .9s ease}.ls-hero svg.ls-out{opacity:0}' +
    '.ls-hero .ls-cap{font-size:13px;left:12px;top:10px;padding:5px 12px;transition:opacity .6s ease}.ls-hero .ls-cap.on{opacity:1}' +
    '.ls-paused,.ls-paused *{animation-play-state:paused!important}' +
    '@media (prefers-reduced-motion:reduce){.ls-card{display:none!important}.ls-hero *{animation:none!important;transition:none!important}}';

  function addCss() { if (document.getElementById('ls-css')) return; var s = document.createElement('style'); s.id = 'ls-css'; s.textContent = CSS; document.head.appendChild(s); }

  function shelf(x0, y, w, seed) {
    var cols = ['#2B3F66', '#7A2E35', '#2F5D4A', '#B8892E', '#3E4C78', '#8C4A2F', '#1F3350', '#5B3D6E'], out = '', x = x0, i = 0;
    while (x < x0 + w - 6) {
      var bw = 5 + ((seed * (i + 3) * 7) % 5), bh = 15 + ((seed * (i + 5) * 11) % 8), c = cols[(seed + i * 3) % cols.length];
      out += '<rect x="' + x + '" y="' + (y - bh) + '" width="' + bw + '" height="' + bh + '" rx="1" fill="' + c + '"/><rect x="' + x + '" y="' + (y - bh + 3) + '" width="' + bw + '" height="1.4" fill="#E8C978" opacity=".55"/>';
      x += bw + 1; i++;
      if (i % 7 === 5) x += 4;
    }
    return out + '<rect x="' + (x0 - 3) + '" y="' + y + '" width="' + (w + 6) + '" height="4" rx="1" fill="#6E4A2C"/><rect x="' + (x0 - 3) + '" y="' + y + '" width="' + (w + 6) + '" height="1.2" fill="#A0703F"/>';
  }
  function book(x, y, c, cls) {
    return '<g transform="translate(' + x + ' ' + y + ') scale(1.7)"><circle r="13" fill="url(#lsBookG)" opacity=".55"/><g class="ls-fl ' + (cls || '') + '"><g transform="translate(-9 -6)">' +
      '<rect x="0" y="0" width="18" height="12" rx="1.2" fill="#F6EBD3" stroke="#8a6a3a" stroke-width=".6"/><path d="M9 0v12" stroke="#C8B085" stroke-width=".6"/>' +
      '<path d="M2 3h5M2 5.5h5M11 3h5M11 5.5h5M2 8h4" stroke="#B9A57E" stroke-width=".6"/>' +
      '<g class="ls-cov"><rect x="9" y="-.4" width="9.6" height="12.8" rx="1.2" fill="' + c + '"/><rect x="11" y="4" width="5" height="1.4" fill="#E8C978"/></g></g></g></g>';
  }
  function mascot(f) { var s = (window.VCMascot && VCMascot.svg) ? VCMascot.svg(f, 58) : ''; return s.replace('<svg ', '<svg x="171" y="52" '); }

  function sceneSvg(dark) {
    var wallA = dark ? '#1A2945' : '#F6EAD3', wallB = dark ? '#0E1828' : '#EAD6B2', dust = '', i;
    for (i = 0; i < 9; i++) dust += '<circle class="ls-dust" cx="' + (186 + (i * 37) % 32) + '" cy="' + (112 - (i % 3) * 3) + '" r="' + (0.7 + (i % 3) * .35) + '" fill="#FFE29A" style="--dx:' + ((i % 2 ? 1 : -1) * (3 + i % 4)) + 'px;animation-delay:-' + (i * .45).toFixed(2) + 's"/>';
    return '<svg data-d="' + (dark ? 1 : 0) + '" viewBox="0 0 400 165" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><defs>' +
      '<linearGradient id="lsWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + wallA + '"/><stop offset="1" stop-color="' + wallB + '"/></linearGradient>' +
      '<linearGradient id="lsWin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + (dark ? '#2E3F6E' : '#FFF6DE') + '"/><stop offset="1" stop-color="' + (dark ? '#1B2850' : '#F7DFA8') + '"/></linearGradient>' +
      '<linearGradient id="lsBeamG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7A8" stop-opacity=".55"/><stop offset="1" stop-color="#FFE7A8" stop-opacity="0"/></linearGradient>' +
      '<radialGradient id="lsBookG" cx="50%" cy="100%" r="80%"><stop offset="0" stop-color="#FFE59A" stop-opacity=".95"/><stop offset=".5" stop-color="#FFC84D" stop-opacity=".35"/><stop offset="1" stop-color="#FFC84D" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="lsLampG"><stop offset="0" stop-color="#FFD27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFD27A" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="lsDesk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A5A33"/><stop offset="1" stop-color="#5E3B20"/></linearGradient>' +
      '<linearGradient id="lsFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + (dark ? '#2A2030' : '#C9A877') + '"/><stop offset="1" stop-color="' + (dark ? '#1A1522' : '#A88A5E') + '"/></linearGradient>' +
      '</defs>' +
      '<rect width="400" height="165" fill="url(#lsWall)"/>' +
      // หน้าต่างโค้ง + ลำแสง
      '<g transform="translate(200 0)"><path d="M-26 92V30a26 26 0 0 1 52 0v62z" fill="url(#lsWin)" stroke="#6E4A2C" stroke-width="3"/><path d="M0 4v88M-26 50h52" stroke="#6E4A2C" stroke-width="2"/>' +
      (dark ? '<circle cx="12" cy="22" r="4.5" fill="#FFF3C9"/><circle cx="-12" cy="36" r=".8" fill="#fff"/><circle cx="-6" cy="18" r=".7" fill="#fff"/><circle cx="16" cy="40" r=".7" fill="#fff"/>' : '') +
      '<path class="ls-beam" d="M-24 92L-60 165H60L24 92z" fill="url(#lsBeamG)" opacity="' + (dark ? .18 : .4) + '"/></g>' +
      // ตราชั่ง (ตกแต่งด้านหลัง)
      '<g transform="translate(200 108)" opacity="' + (dark ? .5 : .45) + '" fill="none" stroke="#C9963C" stroke-width="1.6" stroke-linecap="round"><path d="M0 -70v40M-22 -62h44"/><path d="M-22 -62l-8 16h16zM22 -62l-8 16h16z" fill="#C9963C" fill-opacity=".25"/><path d="M-8 -30h16"/></g>' +
      // ชั้นหนังสือซ้าย/ขวา
      '<g><rect x="6" y="10" width="140" height="112" rx="3" fill="#4A3020"/><rect x="10" y="14" width="132" height="104" fill="' + (dark ? '#22180F' : '#3A2716') + '"/>' + shelf(14, 46, 124, 3) + shelf(14, 80, 124, 5) + shelf(14, 114, 124, 7) + '</g>' +
      '<g><rect x="254" y="10" width="140" height="112" rx="3" fill="#4A3020"/><rect x="258" y="14" width="132" height="104" fill="' + (dark ? '#22180F' : '#3A2716') + '"/>' + shelf(262, 46, 124, 4) + shelf(262, 80, 124, 6) + shelf(262, 114, 124, 2) + '</g>' +
      '<rect y="122" width="400" height="43" fill="url(#lsFloor)"/>' +
      // หนังสือลอยจากชั้น
      book(66, 34, '#7A2E35') + book(336, 60, '#2B3F66', 'b') + book(128, 88, '#2F5D4A', 'c') +
      // เอกสารปลิว
      '<g class="ls-doc"><g transform="translate(0 40)"><rect width="13" height="16" rx="1" fill="#FFFDF6" stroke="#C8B085" stroke-width=".6"/><path d="M3 4h7M3 7h7M3 10h5" stroke="#B9A57E" stroke-width=".7"/></g></g>' +
      '<g class="ls-doc b"><g transform="translate(0 64)"><rect width="11" height="14" rx="1" fill="#FFF8E6" stroke="#C8B085" stroke-width=".6"/><path d="M2.5 3.5h6M2.5 6h6M2.5 8.5h4" stroke="#B9A57E" stroke-width=".7"/></g></g>' +
      // น้องม้วน (สลับกะพริบตา) + พยักหน้า
      '<g class="ls-nod"><g class="ls-m ls-m-a">' + mascot('open+hmm+none+breathe') + '</g><g class="ls-m ls-m-b" style="display:none">' + mascot('open+smile+none+breathe') + '</g></g>' +
      // โต๊ะ + ตะเกียง + หนังสือเล่มใหญ่เปิด
      '<g><rect x="96" y="116" width="208" height="12" rx="3" fill="url(#lsDesk)"/><rect x="96" y="116" width="208" height="2.4" rx="1" fill="#B07A45"/><rect x="104" y="128" width="8" height="30" fill="#5E3B20"/><rect x="288" y="128" width="8" height="30" fill="#5E3B20"/>' +
      '<rect x="100" y="128" width="200" height="14" fill="#6E4A2C"/><rect x="190" y="131" width="20" height="3" rx="1.5" fill="#C9963C"/></g>' +
      '<g transform="translate(268 116)"><circle cx="0" cy="-20" r="22" fill="url(#lsLampG)" class="ls-flick" opacity="' + (dark ? 1 : .55) + '"/><rect x="-1.2" y="-18" width="2.4" height="18" fill="#5b3b22"/><path d="M-9 -18h18l-5-10h-8z" fill="#2F5D4A"/><rect x="-6" y="-1.5" width="12" height="2" rx="1" fill="#5b3b22"/></g>' +
      '<g transform="translate(116 110)"><rect x="0" y="0" width="16" height="6" rx="1" fill="#7A2E35"/><rect x="2" y="-5" width="14" height="5" rx="1" fill="#2B3F66"/><rect x="1" y="-9" width="12" height="4" rx="1" fill="#B8892E"/></g>' +
      '<path class="ls-glow" d="M168 112Q200 50 232 112z" fill="url(#lsBookG)"/>' +
      '<g transform="translate(200 113)"><path d="M-34 0q16-6 34 0q18-6 34 0v6q-18-5-34 0q-16-5-34 0z" fill="#7A4A1E"/>' +
      '<path d="M-32 -1q15-6 32 0v5q-16-5-32 0z" fill="#FFF8E6"/><path d="M0 -1q17-6 32 0v5q-16-5-32 0z" fill="#FFF3DA"/>' +
      '<path d="M-27 -2.4q10-3 22 .2M-27 .2q10-3 22 .2M5 -2.6q10-3 22 .4M5 0q10-3 22 .2" stroke="#C3A97A" stroke-width=".6" fill="none"/>' +
      '<g class="ls-page"><path d="M0 -1q16-6 31 0v5q-15-5-31 0z" fill="#FFFDF4" stroke="#D9C49A" stroke-width=".5"/></g></g>' +
      '<g>' + dust + '</g>' +
      '<g fill="#FFE29A"><path class="ls-tw" d="M178 74l1.2-3 1.2 3 3 1.2-3 1.2-1.2 3-1.2-3-3-1.2z"/><path class="ls-tw" d="M226 66l1-2.4 1 2.4 2.4 1-2.4 1-1 2.4-1-2.4-2.4-1z" style="animation-delay:-1s"/><path class="ls-tw" d="M240 88l.8-2 .8 2 2 .8-2 .8-.8 2-.8-2-2-.8z" style="animation-delay:-1.8s"/></g>' +
      '</svg>';
  }

  function close() {
    var c = card; if (!c) return; card = null; clearTimeout(timer); clearInterval(blinkT);
    c.classList.remove('in'); setTimeout(function () { c.remove(); }, 600);
  }
  function play(dark) {
    if (RM.matches) return;
    addCss();
    if (card) { card.remove(); card = null; clearTimeout(timer); clearInterval(blinkT); }
    var btn = [].find.call(document.querySelectorAll('.gd-theme'), function (b) { return b.offsetParent; }), top = 120, right = 12;
    if (btn) { var r = btn.getBoundingClientRect(); top = Math.max(8, r.bottom + 8); if (innerWidth > 820) right = Math.max(12, innerWidth - r.right); }
    var c = card = document.createElement('div');
    c.className = 'ls-card'; c.setAttribute('aria-hidden', 'true'); c.style.top = top + 'px'; c.style.right = right + 'px';
    c.innerHTML = sceneSvg(dark) + '<div class="ls-cap ' + (dark ? 'n' : 'd') + '">' + (dark ? 'อ่านกฎหมายยามค่ำคืน 🌙' : 'เปิดคลังรับเช้าวันใหม่ ☀️') + '</div>';
    document.body.appendChild(c);
    requestAnimationFrame(function () { c.classList.add('in'); });
    // กะพริบตา: สลับหน้าเป็นยิ้มตาปิดแว่บ ๆ
    blinkT = setInterval(function () {
      var a = c.querySelector('.ls-m-a'), b = c.querySelector('.ls-m-b'); if (!a) return;
      a.style.display = 'none'; b.style.display = ''; setTimeout(function () { a.style.display = ''; b.style.display = 'none'; }, 180);
    }, 2300);
    timer = setTimeout(close, 7000);
  }
  // ---------- แบนเนอร์ในหน้าแรกของคลัง (ใต้กล่องค้นหา) ----------
  var hero = null, heroBlink = 0, capT = 0;
  var isDark = function () { return document.documentElement.classList.contains('gd-dark'); };
  var io = ('IntersectionObserver' in window) ? new IntersectionObserver(function (es) { es.forEach(function (e) { e.target.classList.toggle('ls-paused', !e.isIntersecting); }); }) : null;
  function heroBlinker() {
    clearInterval(heroBlink);
    heroBlink = setInterval(function () {
      if (!hero || !hero.isConnected || hero.classList.contains('ls-paused')) return;
      var sv = hero.querySelector(':scope > svg:not(.ls-out)'); if (!sv) return;
      var a = sv.querySelector('.ls-m-a'), b = sv.querySelector('.ls-m-b'); if (!a) return;
      a.style.display = 'none'; b.style.display = ''; setTimeout(function () { a.style.display = ''; b.style.display = 'none'; }, 180);
    }, 2600);
  }
  function mountHero() {
    var h3 = document.querySelector('#main .lb-hero3');
    if (!h3) { hero = null; return; }
    if (hero && hero.isConnected && hero.previousElementSibling === h3) return;
    addCss();
    hero = document.createElement('div'); hero.className = 'ls-hero';
    hero.setAttribute('role', 'img'); hero.setAttribute('aria-label', 'ฉากน้องม้วนอ่านหนังสือในห้องสมุดกฎหมาย');
    hero.innerHTML = sceneSvg(isDark()) + '<div class="ls-cap" aria-live="polite"></div>';
    h3.after(hero); if (io) io.observe(hero); heroBlinker();
  }
  function heroSwap(dark) {
    var old = hero.querySelector(':scope > svg:not(.ls-out)'); var tmp = document.createElement('div'); tmp.innerHTML = sceneSvg(dark);
    var nw = tmp.firstChild; nw.classList.add('ls-out'); hero.insertBefore(nw, hero.querySelector('.ls-cap'));
    requestAnimationFrame(function () { requestAnimationFrame(function () { nw.classList.remove('ls-out'); if (old) { old.classList.add('ls-out'); setTimeout(function () { old.remove(); }, 950); } }); });
    var cap = hero.querySelector('.ls-cap'); cap.className = 'ls-cap ' + (dark ? 'n' : 'd') + ' on'; cap.textContent = dark ? 'อ่านกฎหมายยามค่ำคืน 🌙' : 'เปิดคลังรับเช้าวันใหม่ ☀️';
    clearTimeout(capT); capT = setTimeout(function () { cap.classList.remove('on'); }, 3600);
  }
  function onToggle(e) {
    var dark = !!(e.detail && e.detail.dark);
    mountHero();
    if (hero) {
      var r = hero.getBoundingClientRect();
      if (RM.matches || (r.bottom > 80 && r.top < innerHeight - 40)) { heroSwap(dark); return; }
      heroSwap(dark);
    }
    play(dark);
  }
  function init() {
    mountHero();
    var main = document.getElementById('main');
    if (main && 'MutationObserver' in window) new MutationObserver(function () { mountHero(); }).observe(main, { childList: true, subtree: true });
    new MutationObserver(function () { if (hero && hero.isConnected) { var all = hero.querySelectorAll(':scope > svg'), sv = all[all.length - 1], d = isDark(); if (sv && (sv.getAttribute('data-d') === '1') !== d) heroSwap(d); } }).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
    document.addEventListener('visibilitychange', function () { if (hero) hero.classList.toggle('ls-paused', document.hidden); });
  }
  document.addEventListener('gd-theme-toggle', onToggle);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(init, 0); }); else setTimeout(init, 0);
  window.VCLibScene = { play: play, close: close };
})();
