/* ===== 🎣 ฉากเปลี่ยนธีมของน้องม้วน (เล่นเฉพาะตอนกดปุ่มเปลี่ยนโหมดเท่านั้น) =====
   กลางคืน: พระอาทิตย์ตก → ดาวขึ้น → น้องม้วนตกปลาไม่ได้ ร้องไห้
   กลางวัน: ฟ้าสาง → พระอาทิตย์ขึ้น → ทุ่นจม → ตกปลาได้ ดีใจ
   - ธีมเปลี่ยนทันที (guide-page.js) ฉากนี้เป็นการ์ดลอยมุมจอ ไม่บังการใช้งาน แตะเพื่อปิดได้
   - prefers-reduced-motion = ไม่เล่นฉาก
   - ฟังเหตุการณ์ 'gd-theme-toggle' { detail: { dark } } ที่ปุ่มธีมส่งออกมา */
(function () {
  'use strict';
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)');
  var cur = null;

  var CSS = '' +
    '.ts-card{position:fixed;z-index:9000;right:20px;bottom:20px;width:380px;aspect-ratio:400/250;border-radius:22px;overflow:hidden;cursor:pointer;' +
    'box-shadow:0 22px 50px -12px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.10);background:#0b1220;transform-origin:100% 100%;' +
    'opacity:0;transform:translateY(16px) scale(.96);transition:opacity .45s ease,transform .55s cubic-bezier(.2,.8,.2,1)}' +
    '.ts-card.in{opacity:1;transform:none}.ts-card.out{opacity:0;transform:translateY(12px) scale(.97);transition-duration:.5s}' +
    '.ts-card svg.ts-sc{display:block;width:100%;height:100%}' +
    '.ts-cap{position:absolute;left:50%;top:12px;transform:translate(-50%,-6px);max-width:86%;padding:6px 14px;border-radius:999px;font:700 14px/1.35 "IBM Plex Sans Thai",system-ui,sans-serif;' +
    'white-space:nowrap;opacity:0;transition:opacity .5s ease,transform .5s ease;pointer-events:none;box-shadow:0 6px 18px rgba(0,0,0,.25)}' +
    '.ts-cap.on{opacity:1;transform:translate(-50%,0)}.ts-cap.n{background:rgba(14,22,44,.82);color:#E8EEF8;border:1px solid rgba(255,255,255,.14)}' +
    '.ts-cap.d{background:rgba(255,250,240,.92);color:#7a3e05;border:1px solid rgba(242,160,74,.45)}' +
    '.ts-x{position:absolute;right:8px;bottom:8px;width:30px;height:30px;border-radius:50%;border:0;background:rgba(0,0,0,.32);color:#fff;font-size:16px;line-height:30px;cursor:pointer}' +
    '.ts-x:focus-visible{outline:2px solid #F2A04A;outline-offset:2px}' +
    '@media (max-width:640px){.ts-card{right:12px;left:12px;width:auto;top:calc(env(safe-area-inset-top,0px) + 120px);bottom:auto;max-height:42vh;transform-origin:50% 0}.ts-cap{font-size:13px;top:10px}}' +
    '@media (min-width:641px) and (max-width:1100px){.ts-card{width:340px}}' +
    /* การเคลื่อนไหวต่อเนื่อง (ลม น้ำ ดาว ทุ่น) */
    '.ts-sway{transform-box:fill-box;transform-origin:50% 100%;animation:tsSway 3.6s ease-in-out infinite}' +
    '.ts-sway.b{animation-duration:4.4s;animation-delay:-1.3s}.ts-sway.c{animation-duration:3.1s;animation-delay:-.6s}' +
    '@keyframes tsSway{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.8deg)}}' +
    '.ts-wave{animation:tsWave 4s linear infinite}.ts-wave.b{animation-duration:6s;animation-direction:reverse}' +
    '@keyframes tsWave{from{transform:translateX(0)}to{transform:translateX(-40px)}}' +
    '.ts-tw{animation:tsTw 2.4s ease-in-out infinite}@keyframes tsTw{0%,100%{opacity:.25}50%{opacity:1}}' +
    '.ts-bob{transform-box:fill-box;transform-origin:50% 50%;animation:tsBob 1.8s ease-in-out infinite}@keyframes tsBob{0%,100%{transform:translateY(0)}50%{transform:translateY(2px)}}' +
    '.ts-ring{transform-box:fill-box;transform-origin:50% 50%;animation:tsRing 2.2s ease-out infinite}@keyframes tsRing{from{transform:scale(.4);opacity:.7}to{transform:scale(1.8);opacity:0}}' +
    '.ts-fly{transform-box:fill-box;transform-origin:50% 50%;animation:tsFlap .45s ease-in-out infinite alternate}@keyframes tsFlap{from{transform:scaleY(1)}to{transform:scaleY(.45)}}' +
    '.ts-ff{animation:tsFf 3s ease-in-out infinite}@keyframes tsFf{0%,100%{opacity:0;transform:translate(0,0)}50%{opacity:1;transform:translate(4px,-6px)}}' +
    '@media (prefers-reduced-motion:reduce){.ts-card{display:none!important}}';

  function css() { if (document.getElementById('ts-css')) return; var s = document.createElement('style'); s.id = 'ts-css'; s.textContent = CSS; document.head.appendChild(s); }

  // น้องม้วน (หน้าตาเดียวกับทั้งเว็บ) วางในฉากเป็น <svg> ซ้อน
  function mz(combo, cls) {
    var s = (window.VCMascot && VCMascot.svg) ? VCMascot.svg(combo, 84) : '';
    return '<g class="' + cls + '">' + s.replace('<svg ', '<svg x="70" y="112" ') + '</g>';
  }
  var R = function (a, b) { return a + Math.random() * (b - a); };

  function sceneSvg() {
    var stars = '', i;
    for (i = 0; i < 26; i++) stars += '<circle class="ts-tw" cx="' + R(8, 392).toFixed(1) + '" cy="' + R(6, 100).toFixed(1) + '" r="' + R(.6, 1.6).toFixed(2) + '" fill="#fff" style="animation-delay:-' + R(0, 2.4).toFixed(2) + 's"/>';
    var trees = '', x, cols = ['#2f6b4a', '#3b7d55', '#285e41'];
    for (i = 0, x = 120; x < 410; i++, x += R(16, 26)) {
      var h = R(26, 44), c = cols[i % 3], cl = ['', 'b', 'c'][i % 3];
      trees += '<g class="ts-sway ' + cl + '"><rect x="' + (x - 1.6).toFixed(1) + '" y="' + (150 - 6).toFixed(1) + '" width="3.2" height="8" fill="#5b3b22"/>' +
        '<path d="M' + x.toFixed(1) + ' ' + (150 - h).toFixed(1) + 'l' + (h * .34).toFixed(1) + ' ' + (h * .82).toFixed(1) + 'h-' + (h * .68).toFixed(1) + 'z" fill="' + c + '"/></g>';
    }
    return '<svg class="ts-sc" viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true">' +
      '<defs>' +
      '<linearGradient id="tsDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ED8F5"/><stop offset=".7" stop-color="#FFF1D6"/><stop offset="1" stop-color="#FFE3B8"/></linearGradient>' +
      '<linearGradient id="tsSet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4B3F7A"/><stop offset=".55" stop-color="#E9826B"/><stop offset="1" stop-color="#FFC47A"/></linearGradient>' +
      '<linearGradient id="tsNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1330"/><stop offset=".6" stop-color="#1B2456"/><stop offset="1" stop-color="#2E2A5E"/></linearGradient>' +
      '<linearGradient id="tsDawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A3F86"/><stop offset=".55" stop-color="#B98AB8"/><stop offset="1" stop-color="#FFC08A"/></linearGradient>' +
      '<radialGradient id="tsSunG"><stop offset="0" stop-color="#FFE9A8"/><stop offset=".55" stop-color="#FFC24D"/><stop offset="1" stop-color="#FFB43A" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="tsGlow"><stop offset="0" stop-color="#FFD27A" stop-opacity=".95"/><stop offset="1" stop-color="#FFD27A" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="tsLake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FB9DE"/><stop offset="1" stop-color="#3C86B8"/></linearGradient>' +
      '<clipPath id="tsLakeC"><path d="M176 250C166 214 170 192 200 182q50-14 110-10t110 6v72z"/></clipPath>' +
      '</defs>' +
      // ท้องฟ้า 4 ชั้น ไขว้จาง
      '<rect width="400" height="250" fill="url(#tsDay)"/>' +
      '<rect class="ts-k-set" width="400" height="250" fill="url(#tsSet)" opacity="0"/>' +
      '<rect class="ts-k-dawn" width="400" height="250" fill="url(#tsDawn)" opacity="0"/>' +
      '<rect class="ts-k-night" width="400" height="250" fill="url(#tsNight)" opacity="0"/>' +
      '<g class="ts-stars" opacity="0">' + stars + '</g>' +
      '<g class="ts-sun"><circle cx="318" cy="70" r="44" fill="url(#tsSunG)"/><circle cx="318" cy="70" r="15" fill="#FFD45E"/></g>' +
      '<g class="ts-moon" opacity="0"><circle cx="70" cy="46" r="26" fill="url(#tsGlow)" opacity=".35"/><path d="M78 32a15 15 0 1 0 6 26a12 12 0 1 1-6-26z" fill="#FFF3C9"/></g>' +
      '<g class="ts-birds" opacity="0"><g class="ts-bird"><path class="ts-fly" d="M0 0q4-4 8 0q4-4 8 0" fill="none" stroke="#3a3f55" stroke-width="1.6" stroke-linecap="round"/></g>' +
      '<g class="ts-bird b"><path class="ts-fly" d="M0 0q3-3 6 0q3-3 6 0" fill="none" stroke="#3a3f55" stroke-width="1.4" stroke-linecap="round" style="animation-delay:-.2s"/></g></g>' +
      // ภูเขาไกล + ป่า (parallax ช้า/เร็วต่างกัน)
      '<g class="ts-far"><path d="M-10 150l60-48 40 26 50-42 60 46 54-36 70 40 90-30v60H-10z" fill="#8EB0C9"/><path d="M-10 156l70-30 60 22 70-26 80 26 70-18 80 22v40H-10z" fill="#6E98B4"/></g>' +
      '<g class="ts-forest">' + trees + '</g>' +
      // บ้านหลังเล็ก (พื้นหลังซ้าย ไม่บังน้องม้วน)
      '<g class="ts-house" transform="translate(16 108)"><rect x="4" y="22" width="44" height="30" rx="2" fill="#E9D3B0" stroke="#5b3b22" stroke-width="1.6"/>' +
      '<path d="M0 24l26-20 26 20z" fill="#B65C3A" stroke="#5b3b22" stroke-width="1.6" stroke-linejoin="round"/><rect x="36" y="4" width="6" height="12" fill="#8A4A2E"/>' +
      '<rect x="20" y="34" width="10" height="18" rx="1" fill="#7A4A2A"/><rect class="ts-win" x="8" y="30" width="9" height="8" rx="1" fill="#9FC7E0"/><rect class="ts-win" x="34" y="30" width="9" height="8" rx="1" fill="#9FC7E0"/></g>' +
      // พื้นริมฝั่ง + ทะเลสาบ
      '<path d="M-10 158q90-14 180 2t250 0v100H-10z" fill="#8CC66B"/><path d="M-10 168q80-10 170 6v80H-10z" fill="#76B35A"/>' +
      '<path d="M176 250C166 214 170 192 200 182q50-14 110-10t110 6v72z" fill="url(#tsLake)"/>' +
      '<g clip-path="url(#tsLakeC)"><ellipse class="ts-refl" cx="318" cy="196" rx="26" ry="4" fill="#FFE7A0" opacity=".55"/>' +
      '<g class="ts-wave"><path d="M140 192q10-3 20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0" fill="none" stroke="#fff" stroke-width="1.2" opacity=".45"/></g>' +
      '<g class="ts-wave b"><path d="M140 210q10-3 20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0" fill="none" stroke="#fff" stroke-width="1" opacity=".3"/></g>' +
      '<g class="ts-wave"><path d="M140 228q10-3 20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0" fill="none" stroke="#fff" stroke-width="1" opacity=".22"/></g>' +
      '<g class="ts-glints" opacity="0"><path class="ts-tw" d="M260 200l2-4 2 4-2 4z" fill="#fff"/><path class="ts-tw" d="M300 214l2-4 2 4-2 4z" fill="#fff" style="animation-delay:-.8s"/><path class="ts-tw" d="M338 204l2-4 2 4-2 4z" fill="#fff" style="animation-delay:-1.6s"/></g></g>' +
      '<g fill="#5E9E48"><path d="M172 190l3-12 2 12z"/><path d="M178 194l4-15 2 15z"/><path d="M164 186l2-10 2 10z"/></g>' +
      // ตะเกียงข้างตัว (ติดตอนกลางคืน)
      '<g transform="translate(44 168)"><rect x="-1" y="-14" width="2" height="16" fill="#5b3b22"/><rect x="-5" y="-22" width="10" height="10" rx="2" fill="#3a2a12"/><rect class="ts-lamp" x="-3.4" y="-20.4" width="6.8" height="6.8" rx="1" fill="#6b5a3a"/></g>' +
      // คันเบ็ด + สาย + ทุ่น
      '<g class="ts-rod-g"><g class="ts-rod" style="transform-box:view-box;transform-origin:140px 172px"><path d="M140 172L250 110" stroke="#7A4A2A" stroke-width="3" stroke-linecap="round"/>' +
      '<circle cx="146" cy="169" r="3.4" fill="#3a2a12"/><path class="ts-line" d="M250 110Q258 150 264 194" fill="none" stroke="#f5f5f5" stroke-width=".9" opacity=".85"/></g>' +
      '<g class="ts-bobber"><circle class="ts-ring" cx="264" cy="196" r="6" fill="none" stroke="#fff" stroke-width="1"/>' +
      '<g class="ts-bob"><path d="M259 194a5 5 0 0 1 10 0z" fill="#E5484D"/><path d="M259 194a5 5 0 0 0 10 0z" fill="#fff"/></g></g></g>' +
      // น้องม้วน 3 อารมณ์ (ไขว้จาง)
      mz('open+hmm+none+breathe', 'ts-m ts-m1') + mz('chin+sad+none+breathe', 'ts-m ts-m2" opacity="0') + mz('cover+cry+none+breathe', 'ts-m ts-m3" opacity="0') +
      mz('open+smile+none+breathe', 'ts-m ts-m4" opacity="0') + mz('palm+shock+none+breathe', 'ts-m ts-m5" opacity="0') + mz('cheer+star+none+hop', 'ts-m ts-m6" opacity="0') +
      // ปลา + ประกาย
      '<g class="ts-fish" opacity="0"><g transform="translate(-14 -8)"><path d="M2 8q10-10 22 0q-10 10-22 0z" fill="#F7A73B" stroke="#8a4a10" stroke-width="1.2"/><path d="M24 8l7-6v12z" fill="#F28C28" stroke="#8a4a10" stroke-width="1.2"/><circle cx="8" cy="6.5" r="1.4" fill="#3a2a12"/></g></g>' +
      '<g class="ts-spark" opacity="0" fill="#FFE28A"><path d="M0-7l1.8 5.2L7 0l-5.2 1.8L0 7l-1.8-5.2L-7 0l5.2-1.8z" transform="translate(240 96)"/><path d="M0-5l1.3 3.7L5 0l-3.7 1.3L0 5l-1.3-3.7L-5 0l3.7-1.3z" transform="translate(268 112)"/><path d="M0-4l1 3L4 0l-3 1L0 4l-1-3L-4 0l3-1z" transform="translate(222 120)"/></g>' +
      // แสงกลางคืนทับฉาก + แสงอุ่น (หน้าต่าง ตะเกียง หิ่งห้อย)
      '<rect class="ts-tint" width="400" height="250" fill="#0B1640" opacity="0" style="mix-blend-mode:multiply"/>' +
      '<g class="ts-warm" opacity="0"><circle cx="28" cy="142" r="16" fill="url(#tsGlow)"/><circle cx="54" cy="142" r="16" fill="url(#tsGlow)"/><circle cx="44" cy="151" r="18" fill="url(#tsGlow)"/>' +
      '<rect x="24" y="138" width="9" height="8" rx="1" fill="#FFD27A"/><rect x="50" y="138" width="9" height="8" rx="1" fill="#FFD27A"/><rect x="40.6" y="147.6" width="6.8" height="6.8" rx="1" fill="#FFD27A"/>' +
      '<ellipse cx="70" cy="196" rx="12" ry="3" fill="#FFF3C9" opacity=".0"/>' +
      '<circle class="ts-ff" cx="110" cy="150" r="1.4" fill="#FFF0A0"/><circle class="ts-ff" cx="196" cy="160" r="1.2" fill="#FFF0A0" style="animation-delay:-1s"/><circle class="ts-ff" cx="90" cy="176" r="1.3" fill="#FFF0A0" style="animation-delay:-2s"/>' +
      '<circle cx="112" cy="168" r="40" fill="url(#tsGlow)" opacity=".38"/></g>' +
      '</svg>';
  }

  function A(el, kf, o) { return el ? el.animate(kf, Object.assign({ fill: 'forwards', easing: 'ease-in-out' }, o)) : null; }

  function play(dark) {
    if (RM && RM.matches) return;
    if (cur) close(true);
    css();
    var card = document.createElement('div');
    card.className = 'ts-card'; card.setAttribute('role', 'status'); card.setAttribute('aria-live', 'polite');
    card.innerHTML = sceneSvg() + '<div class="ts-cap ' + (dark ? 'n' : 'd') + '"></div><button type="button" class="ts-x" aria-label="ปิดฉาก">×</button>';
    document.body.appendChild(card);
    var q = function (s) { return card.querySelector(s); }, qa = function (s) { return card.querySelectorAll(s); };
    var state = { card: card, anims: [], timers: [] };
    cur = state;
    var push = function (a) { if (a) state.anims.push(a); return a; };
    var at = function (ms, fn) { state.timers.push(setTimeout(fn, ms)); };
    var swapM = function (from, to, d) { push(A(q(from), [{ opacity: 1 }, { opacity: 0 }], { duration: d || 380 })); push(A(q(to), [{ opacity: 0 }, { opacity: 1 }], { duration: d || 380 })); };
    var cap = function (t) { var c = q('.ts-cap'); c.textContent = t; c.classList.add('on'); };

    card.addEventListener('click', function () { close(); });
    requestAnimationFrame(function () { card.classList.add('in'); });

    // parallax เล็กน้อย
    push(A(q('.ts-far'), [{ transform: 'translateX(0)' }, { transform: 'translateX(-6px)' }], { duration: 6000, easing: 'linear' }));
    push(A(q('.ts-forest'), [{ transform: 'translateX(0)' }, { transform: 'translateX(-12px)' }], { duration: 6000, easing: 'linear' }));
    if (window.matchMedia && matchMedia('(hover:hover)').matches) {
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect(), dx = (e.clientX - r.left) / r.width - .5;
        q('.ts-far').style.translate = (dx * -6) + 'px 0'; q('.ts-forest').style.translate = (dx * -12) + 'px 0';
      });
    }

    if (dark) {
      // 0–1.6s พระอาทิตย์ตก
      push(A(q('.ts-k-set'), [{ opacity: 0 }, { opacity: 1 }], { duration: 1400 }));
      push(A(q('.ts-sun'), [{ transform: 'translateY(0)' }, { transform: 'translateY(96px)' }], { duration: 2000, easing: 'cubic-bezier(.45,0,.55,1)' }));
      push(A(q('.ts-refl'), [{ opacity: .55 }, { opacity: 0 }], { duration: 1800 }));
      push(A(q('.ts-tint'), [{ opacity: 0 }, { opacity: .58 }], { duration: 2600, delay: 600 }));
      // 1.4–3s เข้าสู่กลางคืน
      push(A(q('.ts-k-night'), [{ opacity: 0 }, { opacity: 1 }], { duration: 1600, delay: 1300 }));
      push(A(q('.ts-moon'), [{ opacity: 0, transform: 'translateY(18px)' }, { opacity: 1, transform: 'translateY(0)' }], { duration: 1400, delay: 1700, easing: 'ease-out' }));
      push(A(q('.ts-stars'), [{ opacity: 0 }, { opacity: 1 }], { duration: 1400, delay: 2000 }));
      push(A(q('.ts-warm'), [{ opacity: 0 }, { opacity: 1 }], { duration: 900, delay: 2100 }));
      // น้องม้วน รอ… รอ… แล้วเศร้า
      at(3000, function () { swapM('.ts-m1', '.ts-m2'); });
      at(3400, function () { cap('คืนนี้ก็ยังไม่ได้ปลาอีกแล้ว…'); });
      at(4300, function () { swapM('.ts-m2', '.ts-m3', 500); });
      at(6800, function () { close(); });
    } else {
      // เริ่มจากฉากกลางคืน (ต่อเรื่องจากคืนก่อน)
      ['.ts-k-night', '.ts-stars', '.ts-warm', '.ts-moon'].forEach(function (s) { q(s).setAttribute('opacity', '1'); });
      q('.ts-tint').setAttribute('opacity', '.58'); q('.ts-refl').setAttribute('opacity', '0');
      q('.ts-sun').style.transform = 'translateY(96px)'; q('.ts-m1').setAttribute('opacity', '0'); q('.ts-m3').setAttribute('opacity', '1');
      // 0–1.4s ฟ้าสาง (ม่วงอมส้ม) พระจันทร์จาง
      push(A(q('.ts-k-dawn'), [{ opacity: 0 }, { opacity: 1 }, { opacity: 1 }, { opacity: 0 }], { duration: 2600 }));
      push(A(q('.ts-k-night'), [{ opacity: 1 }, { opacity: 0 }], { duration: 1200 }));
      push(A(q('.ts-stars'), [{ opacity: 1 }, { opacity: 0 }], { duration: 1000 }));
      push(A(q('.ts-moon'), [{ opacity: 1 }, { opacity: 0, transform: 'translateY(-10px)' }], { duration: 1200 }));
      push(A(q('.ts-warm'), [{ opacity: 1 }, { opacity: 0 }], { duration: 1200, delay: 600 }));
      push(A(q('.ts-tint'), [{ opacity: .58 }, { opacity: 0 }], { duration: 2000, delay: 300 }));
      // พระอาทิตย์ขึ้น แสงทองบนน้ำ
      push(A(q('.ts-sun'), [{ transform: 'translateY(96px)' }, { transform: 'translateY(0)' }], { duration: 2200, delay: 500, easing: 'cubic-bezier(.2,.7,.3,1)' }));
      push(A(q('.ts-refl'), [{ opacity: 0 }, { opacity: .6 }], { duration: 1400, delay: 1400 }));
      push(A(q('.ts-glints'), [{ opacity: 0 }, { opacity: 1 }], { duration: 900, delay: 1600 }));
      // นกบินผ่าน
      push(A(q('.ts-birds'), [{ opacity: 0 }, { opacity: 1, offset: .15 }, { opacity: 1, offset: .85 }, { opacity: 0 }], { duration: 3600, delay: 1500, easing: 'linear' }));
      push(A(q('.ts-bird'), [{ transform: 'translate(-20px,60px)' }, { transform: 'translate(420px,30px)' }], { duration: 3600, delay: 1500, easing: 'linear' }));
      push(A(q('.ts-bird.b'), [{ transform: 'translate(-50px,74px)' }, { transform: 'translate(400px,46px)' }], { duration: 3800, delay: 1600, easing: 'linear' }));
      // มีความหวัง → ทุ่นจม คันโค้ง → ได้ปลา!
      at(900, function () { swapM('.ts-m3', '.ts-m4', 500); });
      at(2500, function () {
        swapM('.ts-m4', '.ts-m5', 260);
        push(A(q('.ts-bobber'), [{ transform: 'translateY(0)' }, { transform: 'translateY(6px)' }, { transform: 'translateY(2px)' }, { transform: 'translateY(8px)' }], { duration: 700 }));
        push(A(q('.ts-rod'), [{ transform: 'rotate(0)' }, { transform: 'rotate(7deg)' }, { transform: 'rotate(4deg)' }, { transform: 'rotate(9deg)' }], { duration: 700 }));
      });
      at(3300, function () {
        push(A(q('.ts-rod'), [{ transform: 'rotate(9deg)' }, { transform: 'rotate(-16deg)' }, { transform: 'rotate(-8deg)' }], { duration: 600, easing: 'cubic-bezier(.2,.8,.3,1)' }));
        push(A(q('.ts-bobber'), [{ opacity: 1 }, { opacity: 0 }], { duration: 200 }));
        push(A(q('.ts-line'), [{ opacity: .85 }, { opacity: 0 }], { duration: 200 }));
        push(A(q('.ts-fish'), [
          { opacity: 1, transform: 'translate(264px,198px) rotate(30deg)' },
          { opacity: 1, transform: 'translate(256px,84px) rotate(-30deg)', offset: .55 },
          { opacity: 1, transform: 'translate(236px,116px) rotate(-80deg)' }], { duration: 900, easing: 'cubic-bezier(.3,.6,.4,1)' }));
        push(A(q('.ts-spark'), [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1)' }, { opacity: 0, transform: 'scale(1.2)' }], { duration: 1100, delay: 350 }));
        swapM('.ts-m5', '.ts-m6', 260);
      });
      at(3700, function () { cap('เย้! วันนี้ตกปลาได้แล้ว!'); });
      at(6800, function () { close(); });
    }
  }

  function close(now) {
    var s = cur; if (!s) return; cur = null;
    s.timers.forEach(clearTimeout);
    var done = function () { s.anims.forEach(function (a) { try { a.cancel(); } catch (e) {} }); s.card.remove(); };
    if (now) return done();
    s.card.classList.remove('in'); s.card.classList.add('out'); setTimeout(done, 520);
  }

  document.addEventListener('gd-theme-toggle', function (e) { play(!!(e.detail && e.detail.dark)); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  window.VCThemeScene = { play: play, close: close };
})();
