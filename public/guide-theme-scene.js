/* ===== 🎣 โลกใบเล็กของน้องม้วน — ฉากกลางวัน/กลางคืนที่เป็นส่วนหนึ่งของหน้าเรียนรู้ =====
   - หน้ารวมคู่มือ: แบนเนอร์ฉากใต้หัวข้อ แสดงตามธีมจริงเสมอ (สว่าง = กลางวัน, มืด = กลางคืน) มีชีวิตตลอดเวลา (เมฆ น้ำ ลม หิ่งห้อย ควัน)
   - กดปุ่มเปลี่ยนธีม → เล่นเรื่องต่อเนื่องในแบนเนอร์ (ไม่มี popup ไม่มีปุ่มปิด)
   - หน้าอื่น (อ่านคู่มือ/ของฉัน) หรือเลื่อนแบนเนอร์พ้นจอแล้ว: ฉากจิ๋วโผล่ใต้ปุ่มธีมชั่วครู่ แตะทะลุได้ ไม่บังการใช้งาน
   - prefers-reduced-motion: ไม่มีการเคลื่อนไหว เปลี่ยนฉากทันที
   - ฟัง 'gd-theme-toggle' จาก guide-page.js + ดูคลาส gd-dark ของ <html> ให้ฉากตรงกับธีมจริงเสมอ */
(function () {
  'use strict';
  var RM = window.matchMedia ? matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  var isDark = function () { return document.documentElement.classList.contains('gd-dark'); };
  var hero = null, mini = null, story = null;

  var CSS = '' +
    '.ts-hero{position:relative;width:min(100%,760px);margin:14px auto 18px;aspect-ratio:400/128;border-radius:22px;overflow:hidden;isolation:isolate;' +
    'box-shadow:0 1px 0 rgba(255,255,255,.5) inset,0 10px 30px -14px rgba(60,40,10,.35),0 0 0 1px rgba(120,90,40,.12)}' +
    'html.gd-dark .ts-hero{box-shadow:0 1px 0 rgba(255,255,255,.05) inset,0 14px 34px -14px rgba(0,0,0,.6),0 0 0 1px rgba(148,170,200,.14)}' +
    '@media (max-width:640px){.ts-hero{aspect-ratio:400/165;border-radius:18px;margin:10px auto 14px}}' +
    '.ts-hero svg,.ts-mini svg{display:block;width:100%;height:100%}' +
    '.ts-cap{position:absolute;left:14px;top:12px;padding:5px 12px;border-radius:999px;font:700 13.5px/1.35 "IBM Plex Sans Thai",system-ui,sans-serif;opacity:0;transform:translateY(-4px);' +
    'transition:opacity .6s ease,transform .6s ease;pointer-events:none;white-space:nowrap;backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}' +
    '.ts-cap.on{opacity:1;transform:none}.ts-cap.n{background:rgba(10,18,40,.62);color:#EAF0FA;box-shadow:0 0 0 1px rgba(255,255,255,.12)}.ts-cap.d{background:rgba(255,252,244,.84);color:#7a3e05;box-shadow:0 0 0 1px rgba(242,160,74,.35)}' +
    '@media (max-width:640px){.ts-cap{font-size:12.5px;left:10px;top:9px}}' +
    '.ts-mini{position:fixed;z-index:60;right:12px;width:220px;aspect-ratio:400/165;border-radius:16px;overflow:hidden;pointer-events:none;opacity:0;transform:translateY(-8px) scale(.97);transform-origin:100% 0;' +
    'transition:opacity .5s ease,transform .6s cubic-bezier(.2,.8,.2,1);box-shadow:0 14px 34px -12px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.12)}' +
    '.ts-mini.in{opacity:1;transform:none}.ts-mini .ts-cap{font-size:11px;left:8px;top:7px;padding:3px 9px}' +
    '.ts-sway{transform-box:fill-box;transform-origin:50% 100%;animation:tsSway 4.2s ease-in-out infinite}.ts-sway.b{animation-duration:5s;animation-delay:-1.4s}.ts-sway.c{animation-duration:3.6s;animation-delay:-.7s}' +
    '@keyframes tsSway{0%,100%{transform:rotate(-1.4deg)}50%{transform:rotate(1.6deg)}}' +
    '.ts-wv{animation:tsWv 5s linear infinite}.ts-wv.b{animation-duration:7.5s;animation-direction:reverse}@keyframes tsWv{to{transform:translateX(-40px)}}' +
    '.ts-cloud{animation:tsCl 60s linear infinite}.ts-cloud.b{animation-duration:85s;animation-delay:-30s}@keyframes tsCl{from{transform:translateX(-90px)}to{transform:translateX(470px)}}' +
    '.ts-tw{animation:tsTw 2.6s ease-in-out infinite}@keyframes tsTw{0%,100%{opacity:.2}50%{opacity:1}}' +
    '.ts-bob{transform-box:fill-box;transform-origin:50% 50%;animation:tsBob 2s ease-in-out infinite}@keyframes tsBob{0%,100%{transform:translateY(0)}50%{transform:translateY(1.4px)}}' +
    '.ts-ring{transform-box:fill-box;transform-origin:50% 50%;animation:tsRing 2.6s ease-out infinite}@keyframes tsRing{from{transform:scale(.4);opacity:.6}to{transform:scale(2);opacity:0}}' +
    '.ts-rodw{transform-box:view-box;transform-origin:166px 86px;animation:tsRodW 3.4s ease-in-out infinite}@keyframes tsRodW{0%,100%{transform:rotate(0)}50%{transform:rotate(1.4deg)}}' +
    '.ts-smoke circle{transform-box:fill-box;transform-origin:50% 50%;animation:tsSm 4s ease-out infinite;opacity:0}.ts-smoke circle:nth-child(2){animation-delay:-1.3s}.ts-smoke circle:nth-child(3){animation-delay:-2.6s}' +
    '@keyframes tsSm{0%{opacity:0;transform:translate(0,0) scale(.6)}20%{opacity:.55}100%{opacity:0;transform:translate(6px,-16px) scale(1.6)}}' +
    '.ts-ff{animation:tsFf 3.4s ease-in-out infinite}@keyframes tsFf{0%,100%{opacity:0;transform:translate(0,0)}50%{opacity:1;transform:translate(5px,-6px)}}' +
    '.ts-shim{transform-box:fill-box;transform-origin:50% 50%;animation:tsSh 3s ease-in-out infinite}@keyframes tsSh{0%,100%{opacity:.35;transform:scaleX(.8)}50%{opacity:.85;transform:scaleX(1.1)}}' +
    '.ts-squash{transform-box:fill-box;transform-origin:50% 100%;animation:tsSq .38s ease-out}@keyframes tsSq{0%{transform:scale(1)}40%{transform:scale(1.06,.93)}100%{transform:scale(1)}}' +
    '.ts-paused,.ts-paused *{animation-play-state:paused!important}' +
    '@media (prefers-reduced-motion:reduce){.ts-hero *,.ts-mini *{animation:none!important;transition:none!important}}';

  function addCss() { if (document.getElementById('ts-css')) return; var s = document.createElement('style'); s.id = 'ts-css'; s.textContent = CSS; document.head.appendChild(s); }

  // น้องม้วน (VCMascot ชุดเดียวกับทั้งเว็บ) — ทึบเสมอ สลับสีหน้าแบบทันทีพร้อมเด้งเล็กน้อย ไม่ไขว้จาง
  var FACES = { hmm: 'open+hmm+none+breathe', sad: 'chin+sad+none+breathe', cry: 'cover+cry+none+breathe', smile: 'open+smile+none+breathe', shock: 'palm+shock+none+breathe', yay: 'cheer+star+none+hop' };
  function mascotLayers() {
    var out = '';
    for (var k in FACES) {
      var s = (window.VCMascot && VCMascot.svg) ? VCMascot.svg(FACES[k], 54) : '';
      out += '<g class="ts-mf" data-f="' + k + '" style="display:none">' + s.replace('<svg ', '<svg x="116" y="49" ') + '</g>';
    }
    return out;
  }
  var rnd = function (a, b) { return a + Math.random() * (b - a); };

  function sceneSvg() {
    var stars = '', i, trees = '', x;
    for (i = 0; i < 30; i++) stars += '<circle class="ts-tw" cx="' + rnd(4, 396).toFixed(1) + '" cy="' + rnd(4, 62).toFixed(1) + '" r="' + rnd(.5, 1.3).toFixed(2) + '" fill="#fff" style="animation-delay:-' + rnd(0, 2.6).toFixed(2) + 's"/>';
    var tone = [['#2F6E4C', '#245A3D'], ['#3D8159', '#2E6A48'], ['#2A6446', '#1F5038']];
    for (i = 0, x = 196; x < 410; i++, x += rnd(12, 19)) {
      var h = rnd(17, 30), t = tone[i % 3], by = 100 + rnd(-2, 2), cl = ['', 'b', 'c'][i % 3];
      trees += i % 4 === 2
        ? '<g class="ts-sway ' + cl + '"><rect x="' + (x - 1).toFixed(1) + '" y="' + (by - 5).toFixed(1) + '" width="2" height="6" fill="#5b3b22"/><circle cx="' + x.toFixed(1) + '" cy="' + (by - h * .45).toFixed(1) + '" r="' + (h * .36).toFixed(1) + '" fill="' + t[0] + '"/><circle cx="' + (x + h * .12).toFixed(1) + '" cy="' + (by - h * .4).toFixed(1) + '" r="' + (h * .24).toFixed(1) + '" fill="' + t[1] + '"/></g>'
        : '<g class="ts-sway ' + cl + '"><rect x="' + (x - 1).toFixed(1) + '" y="' + (by - 4).toFixed(1) + '" width="2" height="5" fill="#5b3b22"/><path d="M' + x.toFixed(1) + ' ' + (by - h).toFixed(1) + 'l' + (h * .3).toFixed(1) + ' ' + (h * .86).toFixed(1) + 'h-' + (h * .6).toFixed(1) + 'z" fill="' + t[0] + '"/><path d="M' + x.toFixed(1) + ' ' + (by - h).toFixed(1) + 'l' + (h * .3).toFixed(1) + ' ' + (h * .86).toFixed(1) + 'h-' + (h * .3).toFixed(1) + 'z" fill="' + t[1] + '"/></g>';
    }
    var wave = function (y, o, w, c) { return '<g class="ts-wv' + (c || '') + '"><path d="M140 ' + y + 'q10-2 20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0" fill="none" stroke="#fff" stroke-width="' + w + '" opacity="' + o + '"/></g>'; };
    return '<svg viewBox="0 0 400 165" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">' +
      '<defs>' +
      '<linearGradient id="tsDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FCDEE"/><stop offset=".62" stop-color="#DDF0F6"/><stop offset="1" stop-color="#FFF0D4"/></linearGradient>' +
      '<linearGradient id="tsSet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3E3A78"/><stop offset=".5" stop-color="#D9787A"/><stop offset="1" stop-color="#FFC27A"/></linearGradient>' +
      '<linearGradient id="tsNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#081028"/><stop offset=".6" stop-color="#16214E"/><stop offset="1" stop-color="#2A2A5C"/></linearGradient>' +
      '<linearGradient id="tsDawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34407F"/><stop offset=".55" stop-color="#B98AB8"/><stop offset="1" stop-color="#FFC48C"/></linearGradient>' +
      '<radialGradient id="tsSunG"><stop offset="0" stop-color="#FFF4C2"/><stop offset=".45" stop-color="#FFD166" stop-opacity=".9"/><stop offset="1" stop-color="#FFB43A" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="tsGlow"><stop offset="0" stop-color="#FFD27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFD27A" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="tsMoonG"><stop offset="0" stop-color="#E8F0FF" stop-opacity=".55"/><stop offset="1" stop-color="#E8F0FF" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="tsMtA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9DB8D2"/><stop offset="1" stop-color="#7E9EBC"/></linearGradient>' +
      '<linearGradient id="tsMtB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FA3BE"/><stop offset="1" stop-color="#5F86A6"/></linearGradient>' +
      '<linearGradient id="tsLake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7CC3E3"/><stop offset="1" stop-color="#3D84B6"/></linearGradient>' +
      '<linearGradient id="tsLakeN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F3B6E"/><stop offset="1" stop-color="#0E1F45"/></linearGradient>' +
      '<linearGradient id="tsGrass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ACF73"/><stop offset="1" stop-color="#6FAE55"/></linearGradient>' +
      '<clipPath id="tsLakeC"><path d="M150 165C142 138 150 116 182 108q60-8 120-5t110 3v59z"/></clipPath>' +
      '</defs>' +
      '<rect width="400" height="165" fill="url(#tsDay)"/><rect class="ts-k-set" width="400" height="165" fill="url(#tsSet)" opacity="0"/>' +
      '<rect class="ts-k-dawn" width="400" height="165" fill="url(#tsDawn)" opacity="0"/><rect class="ts-k-night" width="400" height="165" fill="url(#tsNight)" opacity="0"/>' +
      '<g class="ts-stars" opacity="0">' + stars + '</g>' +
      '<g class="ts-moon" opacity="0"><circle cx="214" cy="30" r="26" fill="url(#tsMoonG)"/><path d="M220 18a12 12 0 1 0 5 21a9.5 9.5 0 1 1-5-21z" fill="#FFF4CF"/><circle cx="212" cy="28" r="1.4" fill="#EADFB4"/><circle cx="216" cy="36" r="1" fill="#EADFB4"/></g>' +
      '<g class="ts-sun"><circle cx="322" cy="42" r="34" fill="url(#tsSunG)"/><circle cx="322" cy="42" r="11" fill="#FFD45E"/><circle cx="319" cy="39" r="4" fill="#FFF0A8" opacity=".7"/></g>' +
      '<g class="ts-clouds"><g class="ts-cloud"><path d="M20 30a7 7 0 0 1 12-5a9 9 0 0 1 16 2a6 6 0 0 1 2 11H22a6 6 0 0 1-2-8z" fill="#fff" opacity=".9"/></g>' +
      '<g class="ts-cloud b"><path d="M0 52a6 6 0 0 1 10-4a8 8 0 0 1 14 2a5 5 0 0 1 1 9H2a5 5 0 0 1-2-7z" fill="#fff" opacity=".75"/></g></g>' +
      '<g class="ts-birds" opacity="0"><path class="ts-bird" d="M0 0q3-3 6 0q3-3 6 0" fill="none" stroke="#3a3f55" stroke-width="1.3" stroke-linecap="round"/><path class="ts-bird b" d="M0 0q2.4-2.4 5 0q2.4-2.4 5 0" fill="none" stroke="#3a3f55" stroke-width="1.1" stroke-linecap="round"/></g>' +
      '<g class="ts-far"><path d="M-10 96l50-34 34 18 46-32 52 34 46-24 60 30 72-22 60 20v40H-10z" fill="url(#tsMtA)"/><path d="M-10 100l60-22 52 16 60-20 70 20 62-14 70 18 46-8v40H-10z" fill="url(#tsMtB)"/></g>' +
      '<g class="ts-mid"><path d="M150 104q70-10 260-4v20H150z" fill="#5E9A63"/>' + trees + '</g>' +
      '<g class="ts-house" transform="translate(18 66)"><ellipse cx="27" cy="40" rx="30" ry="4" fill="#000" opacity=".12"/><rect x="5" y="16" width="44" height="24" rx="2" fill="#F1DDBA" stroke="#6b4426" stroke-width="1.3"/>' +
      '<path d="M1 18L27 0l26 18z" fill="#C2643E" stroke="#6b4426" stroke-width="1.3" stroke-linejoin="round"/><path d="M8 14L27 1.5 46 14" fill="none" stroke="#E08A5E" stroke-width="1.2" opacity=".7"/>' +
      '<rect x="37" y="2" width="6" height="10" fill="#8A4A2E" stroke="#6b4426" stroke-width="1"/><g class="ts-smoke" fill="#fff"><circle cx="40" cy="-1" r="2.4"/><circle cx="40" cy="-1" r="2.4"/><circle cx="40" cy="-1" r="2.4"/></g>' +
      '<rect x="21" y="25" width="10" height="15" rx="1" fill="#7A4A2A"/><rect x="9" y="23" width="8" height="7" rx="1" fill="#A9CFE4" stroke="#6b4426" stroke-width=".8"/><rect x="36" y="23" width="8" height="7" rx="1" fill="#A9CFE4" stroke="#6b4426" stroke-width=".8"/></g>' +
      '<path d="M-10 102q90-10 170 4t250-2v63H-10z" fill="url(#tsGrass)"/><path d="M-10 122q70-8 160 6v40H-10z" fill="#6AA650"/>' +
      '<path d="M150 165C142 138 150 116 182 108q60-8 120-5t110 3v59z" fill="url(#tsLake)"/>' +
      '<path class="ts-lake-n" d="M150 165C142 138 150 116 182 108q60-8 120-5t110 3v59z" fill="url(#tsLakeN)" opacity="0"/>' +
      '<g clip-path="url(#tsLakeC)"><g class="ts-sunref"><ellipse class="ts-shim" cx="322" cy="118" rx="22" ry="2.6" fill="#FFE9A6" opacity=".6"/><ellipse class="ts-shim" cx="322" cy="128" rx="14" ry="2" fill="#FFE9A6" opacity=".5" style="animation-delay:-1s"/></g>' +
      '<g class="ts-moonref" opacity="0"><ellipse class="ts-shim" cx="214" cy="116" rx="16" ry="2" fill="#E8F0FF" opacity=".6"/><ellipse class="ts-shim" cx="214" cy="125" rx="11" ry="1.6" fill="#E8F0FF" opacity=".5" style="animation-delay:-.8s"/><ellipse class="ts-shim" cx="214" cy="134" rx="7" ry="1.3" fill="#E8F0FF" opacity=".45" style="animation-delay:-1.6s"/></g>' +
      wave(118, .45, 1.1) + wave(132, .3, .9, ' b') + wave(148, .22, .9) +
      '<g class="ts-glint"><path class="ts-tw" d="M258 124l1.6-3 1.6 3-1.6 3z" fill="#fff"/><path class="ts-tw" d="M352 138l1.6-3 1.6 3-1.6 3z" fill="#fff" style="animation-delay:-1s"/><path class="ts-tw" d="M296 150l1.6-3 1.6 3-1.6 3z" fill="#fff" style="animation-delay:-1.8s"/></g>' +
      '<g class="ts-fishsw" opacity="0"><path d="M0 0q8-6 16 0q-8 6-16 0z M16 0l5-4v8z" fill="#1E4D73" opacity=".55"/></g>' +
      '<g fill="#5CA06E" opacity=".9"><ellipse cx="214" cy="150" rx="7" ry="2.2"/><ellipse cx="370" cy="142" rx="6" ry="2"/></g></g>' +
      '<g fill="#4E8F45"><path class="ts-sway" d="M178 112l2-12 1.6 12z"/><path class="ts-sway b" d="M183 114l2.6-15 1.6 15z"/><path class="ts-sway c" d="M172 110l1.6-9 1.4 9z"/></g>' +
      '<g><circle cx="22" cy="140" r="2.2" fill="#FFB4C2"/><circle cx="34" cy="148" r="1.8" fill="#FFE08A"/><circle cx="58" cy="138" r="2" fill="#FFFFFF"/><circle cx="96" cy="150" r="2" fill="#FFB4C2"/></g>' +
      '<g transform="translate(104 116)"><rect x="-.8" y="-12" width="1.6" height="13" fill="#5b3b22"/><rect x="-4" y="-19" width="8" height="8" rx="1.6" fill="#3a2a12"/><rect x="-2.6" y="-17.6" width="5.2" height="5.2" rx="1" fill="#7a6a4a"/></g>' +
      '<g><path d="M128 112h56v4h-56z" fill="#9A6A42"/><path d="M128 112h56v1.4h-56z" fill="#C4925F"/><path d="M134 116v12M150 116v14M166 116v14M180 116v12" stroke="#6E4A2C" stroke-width="2.2" stroke-linecap="round"/><path d="M140 112v4M156 112v4M172 112v4" stroke="#7E5534" stroke-width=".8"/></g>' +
      // แสงกลางคืนทับทิวทัศน์ (ไม่ทับน้องม้วน)
      '<rect class="ts-tint" width="400" height="165" fill="#0A1538" opacity="0" style="mix-blend-mode:multiply"/>' +
      '<g class="ts-warm" opacity="0"><circle cx="31" cy="92" r="12" fill="url(#tsGlow)"/><circle cx="58" cy="92" r="12" fill="url(#tsGlow)"/><circle cx="104" cy="100" r="16" fill="url(#tsGlow)"/>' +
      '<rect x="27" y="89" width="8" height="7" rx="1" fill="#FFD27A"/><rect x="54" y="89" width="8" height="7" rx="1" fill="#FFD27A"/><rect x="101.4" y="98.4" width="5.2" height="5.2" rx="1" fill="#FFE0A0"/>' +
      '<circle cx="142" cy="90" r="30" fill="url(#tsGlow)" opacity=".28"/>' +
      '<circle class="ts-ff" cx="88" cy="96" r="1.2" fill="#FFF3A6"/><circle class="ts-ff" cx="206" cy="98" r="1.1" fill="#FFF3A6" style="animation-delay:-1.2s"/><circle class="ts-ff" cx="60" cy="128" r="1.2" fill="#FFF3A6" style="animation-delay:-2.2s"/><circle class="ts-ff" cx="240" cy="92" r="1" fill="#FFF3A6" style="animation-delay:-.6s"/></g>' +
      '<g class="ts-rodw"><g class="ts-rod" style="transform-box:view-box;transform-origin:166px 86px"><path d="M162 88L236 46" stroke="#7A4A2A" stroke-width="2.4" stroke-linecap="round"/><circle cx="166" cy="86" r="2.6" fill="#3a2a12"/>' +
      '<path class="ts-line" d="M236 46Q244 86 248 122" fill="none" stroke="#F4F4F4" stroke-width=".8" opacity=".9"/>' +
      '<g class="ts-fishon" opacity="0"><g transform="translate(236 46)"><path d="M0 0v10" stroke="#F4F4F4" stroke-width=".8"/><g transform="translate(0 18) rotate(-90)"><path d="M-8 0q8-7 16 0q-8 7-16 0z" fill="#F7A73B" stroke="#8a4a10" stroke-width="1"/><path d="M8 0l6-5v10z" fill="#F28C28" stroke="#8a4a10" stroke-width="1"/><circle cx="-3.4" cy="-1" r="1.1" fill="#3a2a12"/></g></g></g></g></g>' +
      '<g class="ts-bobber"><circle class="ts-ring" cx="248" cy="124" r="4" fill="none" stroke="#fff" stroke-width=".8"/><g class="ts-bob"><path d="M244.4 123a3.6 3.6 0 0 1 7.2 0z" fill="#E5484D"/><path d="M244.4 123a3.6 3.6 0 0 0 7.2 0z" fill="#fff"/></g></g>' +
      '<g class="ts-mz"><ellipse cx="143" cy="111" rx="16" ry="2.4" fill="#000" opacity=".16"/>' + mascotLayers() + '</g>' +
      '<g class="ts-fish" opacity="0"><path d="M-8 0q8-7 16 0q-8 7-16 0z" fill="#F7A73B" stroke="#8a4a10" stroke-width="1"/><path d="M8 0l6-5v10z" fill="#F28C28" stroke="#8a4a10" stroke-width="1"/><circle cx="-3.4" cy="-1" r="1.1" fill="#3a2a12"/></g>' +
      '<g class="ts-spark" opacity="0" fill="#FFE28A"><path d="M0-5l1.3 3.7L5 0l-3.7 1.3L0 5l-1.3-3.7L-5 0l3.7-1.3z" transform="translate(232 70)"/><path d="M0-4l1 3L4 0l-3 1L0 4l-1-3L-4 0l3-1z" transform="translate(256 86)"/><path d="M0-3l.8 2.2L3 0l-2.2.8L0 3l-.8-2.2L-3 0l2.2-.8z" transform="translate(214 88)"/></g>' +
      '</svg>';
  }

  function face(root, f, bounce) {
    root.querySelectorAll('.ts-mf').forEach(function (g) { g.style.display = g.getAttribute('data-f') === f ? '' : 'none'; });
    if (bounce && !RM.matches) { var m = root.querySelector('.ts-mz'); m.classList.remove('ts-squash'); requestAnimationFrame(function () { m.classList.add('ts-squash'); }); }
  }
  function setStatic(root, dark) {
    var o = function (s, v) { var e = root.querySelector(s); if (e) e.setAttribute('opacity', v); };
    o('.ts-k-set', 0); o('.ts-k-dawn', 0); o('.ts-k-night', dark ? 1 : 0); o('.ts-stars', dark ? 1 : 0); o('.ts-moon', dark ? 1 : 0); o('.ts-moonref', dark ? 1 : 0);
    o('.ts-warm', dark ? 1 : 0); o('.ts-tint', dark ? .55 : 0); o('.ts-lake-n', dark ? 1 : 0); o('.ts-sunref', dark ? 0 : 1); o('.ts-glint', dark ? 0 : 1); o('.ts-clouds', dark ? .18 : 1);
    o('.ts-fishon', 0); o('.ts-fish', 0); o('.ts-spark', 0); o('.ts-birds', 0); o('.ts-fishsw', 0); o('.ts-bobber', 1); o('.ts-line', .9); o('.ts-sun', dark ? 0 : 1);
    root.querySelector('.ts-sun').style.transform = ''; root.querySelector('.ts-rod').style.transform = '';
    root.querySelector('.ts-mz').style.filter = dark ? 'brightness(.88) saturate(.94)' : '';
    face(root, dark ? 'sad' : 'smile');
  }

  function playStory(host, dark, cap, after) {
    if (story) stopStory();
    var root = host, q = function (s) { return root.querySelector(s); };
    var st = { anims: [], timers: [], host: host }; story = st;
    var A = function (s, kf, o) { var e = q(s); if (!e) return; var a = e.animate(kf, Object.assign({ fill: 'forwards', easing: 'ease-in-out' }, o)); st.anims.push(a); return a; };
    var at = function (ms, fn) { st.timers.push(setTimeout(fn, ms)); };
    var say = function (t) { if (!cap) return; cap.textContent = t; cap.className = 'ts-cap ' + (dark ? 'n' : 'd') + ' on'; at(3600, function () { cap.classList.remove('on'); }); };
    setStatic(root, !dark);
    if (cap) cap.classList.remove('on');
    var O = function (a, b) { return [{ opacity: a }, { opacity: b }]; };
    if (dark) {
      A('.ts-k-set', O(0, 1), { duration: 1300 });
      A('.ts-sun', [{ transform: 'translateY(0)', opacity: 1 }, { transform: 'translateY(70px)', opacity: .9 }], { duration: 2000, easing: 'cubic-bezier(.45,0,.55,1)' });
      A('.ts-sunref', O(1, 0), { duration: 1500 }); A('.ts-glint', O(1, 0), { duration: 900 }); A('.ts-clouds', O(1, .18), { duration: 2200 });
      A('.ts-tint', O(0, .55), { duration: 2400, delay: 500 }); A('.ts-lake-n', O(0, 1), { duration: 2200, delay: 700 });
      A('.ts-mz', [{ filter: 'brightness(1) saturate(1)' }, { filter: 'brightness(.88) saturate(.94)' }], { duration: 2200, delay: 700 });
      A('.ts-k-night', O(0, 1), { duration: 1500, delay: 1300 });
      A('.ts-moon', [{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'translateY(0)' }], { duration: 1500, delay: 1700, easing: 'ease-out' });
      A('.ts-stars', O(0, 1), { duration: 1500, delay: 2000 }); A('.ts-moonref', O(0, 1), { duration: 1200, delay: 2300 });
      A('.ts-warm', O(0, 1), { duration: 900, delay: 2100 });
      at(1200, function () { face(root, 'hmm', true); });
      at(3500, function () { face(root, 'sad', true); say('คืนนี้ก็ยังไม่ได้ปลาอีกแล้ว…'); });
      at(4700, function () { face(root, 'cry', true); });
      at(7000, function () { face(root, 'sad', true); });
      at(7400, function () { stopStory(); if (after) after(); });
    } else {
      face(root, 'cry');
      A('.ts-k-night', O(1, 0), { duration: 1300 }); A('.ts-k-dawn', [{ opacity: 0 }, { opacity: 1 }, { opacity: 1 }, { opacity: 0 }], { duration: 2600 });
      A('.ts-stars', O(1, 0), { duration: 1000 }); A('.ts-moon', [{ opacity: 1 }, { opacity: 0, transform: 'translateY(-8px)' }], { duration: 1200 }); A('.ts-moonref', O(1, 0), { duration: 900 });
      A('.ts-warm', O(1, 0), { duration: 1200, delay: 500 }); A('.ts-tint', O(.55, 0), { duration: 2000, delay: 300 }); A('.ts-lake-n', O(1, 0), { duration: 2000, delay: 300 });
      A('.ts-mz', [{ filter: 'brightness(.88) saturate(.94)' }, { filter: 'brightness(1) saturate(1)' }], { duration: 2000, delay: 300 });
      A('.ts-sun', [{ transform: 'translateY(70px)', opacity: .9 }, { transform: 'translateY(0)', opacity: 1 }], { duration: 2200, delay: 400, easing: 'cubic-bezier(.2,.7,.3,1)' });
      A('.ts-clouds', O(.18, 1), { duration: 2000, delay: 800 }); A('.ts-sunref', O(0, 1), { duration: 1400, delay: 1400 }); A('.ts-glint', O(0, 1), { duration: 900, delay: 1700 });
      A('.ts-birds', [{ opacity: 0 }, { opacity: 1, offset: .15 }, { opacity: 1, offset: .85 }, { opacity: 0 }], { duration: 3800, delay: 1300, easing: 'linear' });
      A('.ts-bird', [{ transform: 'translate(-20px,46px)' }, { transform: 'translate(420px,22px)' }], { duration: 3800, delay: 1300, easing: 'linear' });
      A('.ts-bird.b', [{ transform: 'translate(-44px,56px)' }, { transform: 'translate(404px,34px)' }], { duration: 4000, delay: 1400, easing: 'linear' });
      at(1000, function () { face(root, 'smile', true); });
      A('.ts-fishsw', [{ opacity: 0, transform: 'translate(340px,140px) scaleX(-1)' }, { opacity: 1, transform: 'translate(310px,138px) scaleX(-1)', offset: .25 }, { opacity: 1, transform: 'translate(256px,130px) scaleX(-1)' }], { duration: 1600, delay: 1200 });
      at(2800, function () {
        face(root, 'shock', true);
        A('.ts-fishsw', O(1, 0), { duration: 200 });
        A('.ts-bobber', [{ transform: 'translateY(0)' }, { transform: 'translateY(4px)' }, { transform: 'translateY(1px)' }, { transform: 'translateY(6px)' }], { duration: 650 });
        A('.ts-rod', [{ transform: 'rotate(0)' }, { transform: 'rotate(6deg)' }, { transform: 'rotate(3deg)' }, { transform: 'rotate(8deg)' }], { duration: 650 });
      });
      at(3500, function () {
        A('.ts-rod', [{ transform: 'rotate(8deg)' }, { transform: 'rotate(-14deg)' }, { transform: 'rotate(-6deg)' }], { duration: 600, easing: 'cubic-bezier(.2,.8,.3,1)' });
        A('.ts-bobber', O(1, 0), { duration: 160 }); A('.ts-line', O(.9, 0), { duration: 160 });
        A('.ts-fish', [{ opacity: 1, transform: 'translate(248px,126px) rotate(30deg)' }, { opacity: 1, transform: 'translate(250px,48px) rotate(-30deg)', offset: .55 }, { opacity: 0, transform: 'translate(234px,64px) rotate(-90deg)' }], { duration: 800, easing: 'cubic-bezier(.3,.6,.4,1)' });
        A('.ts-spark', [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1)' }, { opacity: 0, transform: 'scale(1.15)' }], { duration: 1100, delay: 300 });
        A('.ts-fishon', O(0, 1), { duration: 200, delay: 700 });
        face(root, 'yay', true);
      });
      at(3800, function () { say('เย้! ในที่สุดก็ได้ปลาแล้ว!'); });
      at(7400, function () { stopStory(true); if (after) after(); });
    }
  }
  function stopStory(dayWin) {
    var s = story; if (!s) return; story = null;
    s.timers.forEach(clearTimeout); s.anims.forEach(function (a) { try { a.cancel(); } catch (e) {} });
    if (s.host && s.host.isConnected) {
      setStatic(s.host, isDark());
      if (dayWin && !isDark()) { s.host.querySelector('.ts-fishon').setAttribute('opacity', 1); s.host.querySelector('.ts-bobber').setAttribute('opacity', 0); s.host.querySelector('.ts-line').setAttribute('opacity', 0); face(s.host, 'yay'); }
    }
  }

  var io = ('IntersectionObserver' in window) ? new IntersectionObserver(function (es) { es.forEach(function (e) { e.target.classList.toggle('ts-paused', !e.isIntersecting); }); }) : null;
  function mountHero() {
    var sub = document.querySelector('.gd-main.is-list:not(.is-mine) > .gd-lsub');
    if (!sub) { hero = null; return; }
    if (hero && hero.isConnected && hero.previousElementSibling === sub) return;
    addCss();
    hero = document.createElement('div'); hero.className = 'ts-hero';
    hero.setAttribute('role', 'img'); hero.setAttribute('aria-label', 'ฉากน้องม้วนตกปลาริมทะเลสาบ เปลี่ยนตามโหมดสว่างและโหมดมืด');
    hero.innerHTML = sceneSvg() + '<div class="ts-cap" aria-live="polite"></div>';
    sub.after(hero); setStatic(hero, isDark());
    if (io) io.observe(hero);
  }

  function playMini(dark) {
    addCss();
    if (mini) mini.remove();
    var btn = document.querySelector('.gd-theme'), top = 120;
    if (btn) { var r = btn.getBoundingClientRect(); top = Math.max(8, r.bottom + 8); }
    var m = mini = document.createElement('div'); m.className = 'ts-mini'; m.setAttribute('aria-hidden', 'true'); m.style.top = top + 'px';
    m.innerHTML = sceneSvg() + '<div class="ts-cap"></div>';
    document.body.appendChild(m);
    requestAnimationFrame(function () { m.classList.add('in'); });
    playStory(m, dark, m.querySelector('.ts-cap'), function () { m.classList.remove('in'); setTimeout(function () { m.remove(); if (mini === m) mini = null; }, 600); });
  }

  function onToggle(e) {
    var dark = !!(e.detail && e.detail.dark);
    mountHero();
    if (RM.matches) { if (hero) setStatic(hero, dark); return; }
    var r = hero && hero.getBoundingClientRect();
    if (r && r.bottom > 80 && r.top < innerHeight - 40) playStory(hero, dark, hero.querySelector('.ts-cap'));
    else { if (hero) setStatic(hero, dark); playMini(dark); }
  }
  function init() {
    mountHero();
    var main = document.getElementById('main');
    if (main && 'MutationObserver' in window) new MutationObserver(function () { mountHero(); }).observe(main, { childList: true });
    new MutationObserver(function () { if (!story && hero && hero.isConnected) setStatic(hero, isDark()); }).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
    document.addEventListener('visibilitychange', function () { if (hero) hero.classList.toggle('ts-paused', document.hidden); });
  }
  document.addEventListener('gd-theme-toggle', onToggle);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(init, 0); }); else setTimeout(init, 0);
  window.VCThemeScene = { mount: mountHero };
})();
