/* Vellum Check · ธีมหน้าปก "ปีใหม่" (v1) — ใช้ช่วง 1 ธ.ค. – 7 ม.ค.
   - สายไฟประดับห้อยเป็นโค้งด้านบน หลอดไฟกะพริบสลับกัน
   - กล่องของขวัญผูกโบว์ทอง 2 กล่องบนโต๊ะ (ขยับตามกล้องเหมือนของชิ้นอื่น)
   - ประกายดาวทองระยิบรอบขอบจอ · หัวข้อสีทองแชมเปญมีแสงวิ่ง
   ไม่แตะข้อความหัวข้อ/โลโก้ — เปลี่ยนเฉพาะสีตัวอักษรหัวข้อ */
(function () {
  var css = `
  :host([data-th=newyear]) .ttl small{color:#ffe7b0;text-shadow:0 0 12px rgba(255,200,90,.55)}
  :host([data-th=newyear]) .ttl span{background-image:linear-gradient(100deg,rgba(255,255,255,0) 40%,rgba(255,255,255,.95) 50%,rgba(255,255,255,0) 60%),linear-gradient(180deg,#fffaf0 10%,#ffe9b0 42%,#f2c35a 70%,#c98a2a 100%);
      background-size:250% 100%,100% 100%;background-repeat:no-repeat;animation:nysh 5s ease-in-out infinite}
  :host([data-th=newyear]) .ttl .l2{animation-delay:.25s}
  @keyframes nysh{0%,55%{background-position:160% 0,0 0}100%{background-position:-60% 0,0 0}}
  :host([data-th=newyear]) .ttl{filter:blur(var(--tb,0px)) drop-shadow(0 0 18px rgba(255,190,80,.35)) drop-shadow(0 6px 22px rgba(0,0,0,.75))}
  @media (prefers-reduced-motion:reduce){:host([data-th=newyear]) .ttl span{animation:none}}
  /* อยู่เหนือเงามืดหลังหัวข้อ (scrim) แต่ยังใต้ตัวหัวข้อ */
  :host([data-th=newyear]) .thm{z-index:20}
  /* สายไฟประดับ */
  .ny-lt{position:absolute;left:-2%;right:-2%;top:calc(var(--art-head,56px) - 10px);height:min(30vh,250px)}
  .ny-lt svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
  .ny-b{position:absolute;width:13px;height:18px;margin:-1px 0 0 -6.5px;border-radius:50% 50% 46% 46%;background:var(--c);
      box-shadow:0 0 10px 3px var(--c),0 0 30px 10px color-mix(in srgb,var(--c) 40%,transparent);animation:nyb 2.4s ease-in-out var(--w,0s) infinite}
  .ny-b::before{content:"";position:absolute;left:3px;top:-5px;width:5px;height:6px;border-radius:1px;background:#6b5a3a}
  @keyframes nyb{0%,100%{opacity:1}50%{opacity:.35;box-shadow:0 0 4px 1px var(--c)}}
  /* ประกายดาวทอง */
  .ny-s{position:absolute;width:var(--s,14px);height:var(--s,14px);background:radial-gradient(circle,#fffbe8 0 22%,#ffd36a 45%,rgba(255,211,106,.4) 70%);
      clip-path:polygon(50% 0,60% 40%,100% 50%,60% 60%,50% 100%,40% 60%,0 50%,40% 40%);opacity:0;animation:nys var(--d,3.2s) ease-in-out var(--w,0s) infinite}
  @keyframes nys{0%,100%{opacity:0;transform:scale(.3) rotate(0)}50%{opacity:1;transform:scale(1) rotate(45deg)}}
  @media (max-width:767px){.ny-lt{height:92px}.ny-b{width:11px;height:15px;margin-left:-5.5px}}
  /* เปิดมา: ไฟประดับติดไล่จากซ้ายไปขวา */
  .ny-b{animation:nyon .4s ease-out calc(var(--i,0) * 70ms + .35s) both,nyb 2.4s ease-in-out var(--w,0s) infinite}
  @keyframes nyon{from{filter:brightness(.18) saturate(.2)}to{filter:none}}
  /* พลุหลังหัวข้อ: จรวดพุ่งขึ้น → แตกเป็นประกาย (แต่ละลูกวนทุก 6 วิ) */
  .ny-fw{position:absolute;width:0;height:0}
  .ny-fw b{position:absolute;left:-1.5px;top:0;width:3px;height:26px;border-radius:2px;background:linear-gradient(transparent,var(--c));opacity:0;animation:nyrk 6s ease-out var(--d) infinite}
  .ny-fw i{position:absolute;left:-3px;top:-3px;width:6px;height:6px;border-radius:50%;background:var(--c);box-shadow:0 0 8px 2px var(--c);opacity:0;animation:nyfp 6s cubic-bezier(.15,.7,.3,1) var(--d) infinite}
  .ny-fw u{position:absolute;left:-30px;top:-30px;width:60px;height:60px;border-radius:50%;background:radial-gradient(circle,rgba(255,250,230,.9),transparent 65%);opacity:0;animation:nyfc 6s ease-out var(--d) infinite}
  @keyframes nyrk{0%{opacity:0;transform:translateY(150px)}1%{opacity:1}9%{opacity:1;transform:translateY(0)}10%,100%{opacity:0;transform:translateY(0)}}
  @keyframes nyfp{0%,9.5%{opacity:0;transform:rotate(var(--a)) translateX(0)}10%{opacity:1}28%{opacity:.85}40%{opacity:0;transform:rotate(var(--a)) translateX(var(--r)) translateY(14px)}100%{opacity:0;transform:rotate(var(--a)) translateX(var(--r))}}
  @keyframes nyfc{0%,9.5%{opacity:0;transform:scale(.3)}11%{opacity:1;transform:scale(1)}20%,100%{opacity:0;transform:scale(1.6)}}
  /* แตะ → ประกายทองแตกกระจาย */
  .ny-tp{width:0;height:0}
  .ny-tp i{position:absolute;width:14px;height:14px;margin:-7px;background:radial-gradient(circle,#fffbe8 0 22%,#ffd36a 45%,rgba(255,211,106,.3) 70%);
      clip-path:polygon(50% 0,60% 40%,100% 50%,60% 60%,50% 100%,40% 60%,0 50%,40% 40%);animation:nytp 1s ease-out forwards}
  @keyframes nytp{0%{opacity:1;transform:translate(0,0) scale(.4) rotate(0)}100%{opacity:0;transform:translate(var(--x),var(--y)) scale(1.1) rotate(160deg)}}
  @media (prefers-reduced-motion:reduce){.ny-fw{display:none}}
  /* แสงอุ่นทองจาง ๆ ด้านบน */
  .ny-glow{position:absolute;inset:0;background:radial-gradient(90% 40% at 50% 0%,rgba(255,200,110,.16),transparent 70%)}

  /* v2 หลอดไฟแก้วมีขั้ว แสงสะท้อน · ลูกปาทอง/สายรุ้ง/ป้าย ปีใหม่ บนโต๊ะ · ของขวัญมีมิติ */
  .ny-b{box-shadow:0 0 8px 2px var(--c),0 0 22px 6px color-mix(in srgb,var(--c) 35%,transparent) !important;background:radial-gradient(circle at 35% 30%,#fff 0 12%,var(--c) 45%,color-mix(in srgb,var(--c) 70%,#000) 100%) !important}
  .ny-b::before{left:2.5px;top:-6px;width:6px;height:7px;border-radius:1.5px 1.5px 0 0;background:linear-gradient(90deg,#4a3a20,#c9a65a 50%,#4a3a20) !important}
  .ny-b::after{content:"";position:absolute;left:3px;top:3px;width:3px;height:5px;border-radius:50%;background:rgba(255,255,255,.85)}
  .ny-cf{pointer-events:none}
  @media (max-width:767px){.ny-card{transform:translate(-6px,78px) scale(1.12)}}
  .ny-card{display:block;width:100%;height:auto;overflow:visible;filter:drop-shadow(0 0 14px rgba(255,200,90,.28))}
  .ny-cf svg{width:100%;height:100%;overflow:visible}
  /* old */.ny-yr-x{display:grid;place-items:center;width:100%;aspect-ratio:1.5;border-radius:8px;background:linear-gradient(160deg,#1c1a2e,#0e0c18);box-shadow:inset 0 0 0 2px #d9b14e,inset 0 0 0 5px #0e0c18,inset 0 0 0 6px rgba(217,177,78,.5)}
  .ny-yr b{font:800 clamp(18px,7vmin,44px)/1 Prompt,sans-serif;letter-spacing:.04em;background:linear-gradient(180deg,#fff6d8,#f2c35a 55%,#b9852e);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 6px rgba(255,200,90,.5))}
  .ny-yr small{display:block;margin-top:2px;font:600 clamp(8px,2.4vmin,13px)/1 Prompt,sans-serif;letter-spacing:.3em;color:#f3dcae;text-align:center}
  `;
  /* สายไฟ 2 เส้น: โค้งห้อยแบบโซ่ (คำนวณตำแหน่งหลอดเป็น % ตามเส้นโค้ง) */
  var C = ['#ffd36a', '#ff6b6b', '#fff3cf', '#7fe0b0', '#ffb347'];
  function strand(y0, sag, n, off) {
    var bulbs = '', i, x, y;
    for (i = 1; i < n; i++) { x = i / n; y = y0 + sag * 4 * x * (1 - x); bulbs += '<i class="ny-b" style="--i:' + Math.round(x * 16) + ';left:' + (x * 100).toFixed(1) + '%;top:' + y.toFixed(1) + '%;--c:' + C[(i + off) % C.length] + ';--w:-' + ((i * .37 + off) % 2.4).toFixed(2) + 's"></i>'; }
    return { path: 'M0 ' + y0 + ' Q50 ' + (y0 + sag * 2) + ' 100 ' + y0, bulbs: bulbs };
  }
  var a = strand(6, 30, 13, 0), b = strand(0, 52, 10, 2);
  var lights = '<div class="ny-lt"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="' + a.path + '" stroke="#3a2c18" stroke-width=".5" fill="none" vector-effect="non-scaling-stroke" style="stroke-width:1.6px"/><path d="' + b.path + '" stroke="#3a2c18" fill="none" vector-effect="non-scaling-stroke" style="stroke-width:1.6px"/></svg>' + a.bulbs + b.bulbs + '</div>';
  var stars = '';
  [[6, 34, 22, 3.4, 0], [93, 30, 18, 2.8, 1.1], [12, 62, 16, 3, 2], [88, 56, 24, 3.8, .6], [5, 84, 18, 3.1, 1.7], [95, 76, 16, 2.6, 2.4], [24, 46, 14, 3.6, 1.3], [76, 42, 15, 3.2, .3], [62, 86, 14, 3, 2.1]].forEach(function (s) {
    stars += '<i class="ny-s" style="left:' + s[0] + '%;top:' + s[1] + '%;--s:' + s[2] + 'px;--d:' + s[3] + 's;--w:-' + s[4] + 's"></i>';
  });
  function burst(x, y, c, d, r, n) { var h = '<div class="ny-fw" style="left:' + x + '%;top:' + y + '%;--c:' + c + ';--d:' + d + 's"><b></b><u></u>', i;
    for (i = 0; i < n; i++) h += '<i style="--a:' + (i * 360 / n).toFixed(0) + 'deg;--r:' + (r * (.75 + (i % 3) * .14)).toFixed(0) + 'px"></i>';
    return h + '</div>'; }
  var R0 = Math.min(1.6, Math.max(.8, (window.innerWidth || 400) / 700));
  var fw = burst(16, 24, '#ffd36a', .5, 100 * R0, 18) + burst(84, 20, '#ff8a7a', 1.3, 90 * R0, 16) + burst(70, 36, '#fff3cf', 2.3, 76 * R0, 14) + burst(28, 38, '#7fe0b0', 3.4, 80 * R0, 16);
  var stage = '<div class="ny-glow"></div>' + fw + lights + stars;
  function tap(x, y, lay) { var d = document.createElement('div'), h = '', i; d.className = 'thm-fx ny-tp'; d.style.left = x + 'px'; d.style.top = y + 'px';
    for (i = 0; i < 10; i++) { var a = i / 10 * 6.283, r = 40 + Math.random() * 40; h += '<i style="--x:' + (Math.cos(a) * r).toFixed(0) + 'px;--y:' + (Math.sin(a) * r).toFixed(0) + 'px"></i>'; }
    d.innerHTML = h; lay.appendChild(d); setTimeout(function () { d.remove(); }, 1100); }

  /* กล่องของขวัญมองจากด้านบน */
  function gift(base, dark, rib, rib2) {
    return '<svg viewBox="0 0 120 120"><defs><radialGradient id="gS' + base.slice(1) + '" cx=".3" cy=".25" r="1"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient></defs><rect x="6" y="6" width="108" height="108" rx="6" fill="' + base + '"/><rect x="6" y="6" width="108" height="108" rx="6" fill="url(#gS' + base.slice(1) + ')"/><rect x="6" y="6" width="108" height="108" rx="6" fill="none" stroke="' + dark + '" stroke-width="3"/>' +
      '<path d="M6 6h108v10H6z" fill="#fff" opacity=".12"/><rect x="51" y="6" width="18" height="108" fill="' + rib + '"/><rect x="6" y="51" width="108" height="18" fill="' + rib + '"/>' +
      '<rect x="56" y="6" width="3" height="108" fill="' + rib2 + '" opacity=".6"/><rect x="6" y="56" width="108" height="3" fill="' + rib2 + '" opacity=".6"/>' +
      '<path d="M60 60C44 36 22 40 30 54c5 9 20 8 30 6z" fill="' + rib + '" stroke="' + rib2 + '" stroke-width="1.5"/><path d="M60 60C76 36 98 40 90 54c-5 9-20 8-30 6z" fill="' + rib + '" stroke="' + rib2 + '" stroke-width="1.5"/>' +
      '<path d="M60 60l-14 26 8-2 4 8zM60 60l14 26-8-2-4 8z" fill="' + rib + '" stroke="' + rib2 + '" stroke-width="1.2"/><circle cx="60" cy="60" r="8" fill="' + rib + '" stroke="' + rib2 + '" stroke-width="1.5"/></svg>';
  }
  var cam = '<div class="L obj" data-k="1.2" data-x="-.47" data-y=".22" data-w="19vmin" data-r="-14" style="z-index:12">' + gift('#b3242f', '#7a1219', '#f2c35a', '#a8761f') + '</div>' +
            '<div class="L obj" data-k="1.3" data-x=".47" data-y="-.2" data-w="17vmin" data-r="12" style="z-index:12">' + gift('#14513f', '#0b3328', '#f2c35a', '#a8761f') + '</div>';

  var NY = (function(){ var d=new Date(); return d.getMonth()>=10 ? d.getFullYear()+1 : d.getFullYear(); })();
  var cam2 = '<div class="L obj ny-cf" data-k="1.05" data-x="0" data-y=".02" data-w="90vmin" style="z-index:6"><svg viewBox="0 0 200 200"><rect x="20" y="30" width="8" height="4" rx="1" fill="#f2c35a" transform="rotate(20 20 30)"/><rect x="60" y="12" width="6" height="6" rx="1" fill="#ff6b6b" transform="rotate(45 60 12)"/><rect x="110" y="40" width="9" height="4" rx="1" fill="#7fe0b0" transform="rotate(-30 110 40)"/><rect x="160" y="20" width="7" height="4" rx="1" fill="#fff3cf" transform="rotate(60 160 20)"/><rect x="40" y="90" width="8" height="4" rx="1" fill="#f2c35a" transform="rotate(-50 40 90)"/><rect x="90" y="110" width="5" height="5" rx="1" fill="#ffb347" transform="rotate(15 90 110)"/><rect x="140" y="80" width="9" height="4" rx="1" fill="#ff6b6b" transform="rotate(75 140 80)"/><rect x="180" y="130" width="6" height="4" rx="1" fill="#f2c35a" transform="rotate(-20 180 130)"/><rect x="30" y="160" width="8" height="4" rx="1" fill="#7fe0b0" transform="rotate(35 30 160)"/><rect x="80" y="170" width="6" height="6" rx="1" fill="#f2c35a" transform="rotate(10 80 170)"/><rect x="130" y="150" width="8" height="4" rx="1" fill="#fff3cf" transform="rotate(-65 130 150)"/><rect x="170" y="180" width="7" height="4" rx="1" fill="#ff6b6b" transform="rotate(40 170 180)"/><circle cx="50" cy="60" r="2.5" fill="#f2c35a"/><circle cx="120" cy="20" r="2" fill="#f2c35a"/><circle cx="150" cy="110" r="2.6" fill="#f2c35a"/><circle cx="70" cy="140" r="2" fill="#f2c35a"/><circle cx="190" cy="70" r="2.2" fill="#f2c35a"/><circle cx="15" cy="120" r="2" fill="#f2c35a"/></svg></div>' +
  '<div class="L obj ny-cf" data-k="1.15" data-x="-.28" data-y=".38" data-w="46vmin" data-r="-18" style="z-index:7"><svg viewBox="0 0 220 60"><path d="M5 30c20-24 30 24 50 0s30 24 50 0 30 24 50 0 30 24 55 0" fill="none" stroke="#f2c35a" stroke-width="5" stroke-linecap="round"/><path d="M5 30c20-24 30 24 50 0s30 24 50 0 30 24 50 0 30 24 55 0" fill="none" stroke="#fff6d8" stroke-width="1.5" stroke-linecap="round" opacity=".7" transform="translate(-1 -1.5)"/></svg></div>' +
  '<div class="L obj ny-cf" data-k="1.2" data-x=".3" data-y="-.32" data-w="40vmin" data-r="24" style="z-index:7"><svg viewBox="0 0 220 60"><path d="M5 30c20-24 30 24 50 0s30 24 50 0 30 24 50 0 30 24 55 0" fill="none" stroke="#ff6b6b" stroke-width="5" stroke-linecap="round"/><path d="M5 30c20-24 30 24 50 0s30 24 50 0 30 24 50 0 30 24 55 0" fill="none" stroke="#ffd0d0" stroke-width="1.5" stroke-linecap="round" opacity=".7" transform="translate(-1 -1.5)"/></svg></div>' +
  '<div class="L obj" data-k="1.25" data-x=".27" data-y="-.13" data-w="24vmin" data-r="7" style="z-index:12"><svg class="ny-card" viewBox="0 0 200 140"><defs><linearGradient id="nyG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d8"/><stop offset=".45" stop-color="#f6d27a"/><stop offset=".7" stop-color="#d9a441"/><stop offset="1" stop-color="#9c6b1f"/></linearGradient><linearGradient id="nyB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f2547"/><stop offset="1" stop-color="#0b0e22"/></linearGradient><linearGradient id="nyR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8353f"/><stop offset="1" stop-color="#8e1219"/></linearGradient><radialGradient id="nyGl" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#ffd77a" stop-opacity=".35"/><stop offset="1" stop-color="#ffd77a" stop-opacity="0"/></radialGradient></defs><rect x="2" y="2" width="196" height="136" rx="10" fill="url(#nyB)"/><rect x="2" y="2" width="196" height="136" rx="10" fill="url(#nyGl)"/><rect x="8" y="8" width="184" height="124" rx="6" fill="none" stroke="url(#nyG)" stroke-width="2"/><rect x="12" y="12" width="176" height="116" rx="4" fill="none" stroke="#d9a441" stroke-width=".7" opacity=".7"/><g fill="none" stroke="#e8c06a" stroke-width=".9" opacity=".85"><path d="M12 30a18 18 0 0 1 18-18M12 38a26 26 0 0 1 26-26M12 46a34 34 0 0 1 34-34"/><path d="M188 30a18 18 0 0 0-18-18M188 38a26 26 0 0 0-26-26M188 46a34 34 0 0 0-34-34"/><path d="M12 110a18 18 0 0 0 18 18M188 110a18 18 0 0 1-18 18"/></g><g fill="#ffe9a8"><path d="M100 16l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M40 52l1.2 3 3 1.2-3 1.2-1.2 3-1.2-3-3-1.2 3-1.2z" opacity=".8"/><path d="M160 50l1.2 3 3 1.2-3 1.2-1.2 3-1.2-3-3-1.2 3-1.2z" opacity=".8"/></g><text x="100" y="78" text-anchor="middle" font-family="Georgia,Times New Roman,serif" font-size="44" font-weight="700" fill="#3a2408" opacity=".6" transform="translate(1.5 2)">' + NY + '</text><text x="100" y="78" text-anchor="middle" font-family="Georgia,Times New Roman,serif" font-size="44" font-weight="700" fill="url(#nyG)">' + NY + '</text><path d="M14 92h10l-4 8 4 8H14zM186 92h-10l4 8-4 8h10z" fill="#7a0e14"/><path d="M24 90h152v20H24z" fill="url(#nyR)"/><path d="M24 90h152" stroke="#ff8a8f" stroke-width=".8" opacity=".7"/><text x="100" y="104.5" text-anchor="middle" font-family="Prompt,sans-serif" font-size="10" font-weight="700" letter-spacing="3" fill="#fff3d6">HAPPY NEW YEAR</text><g fill="#f2c35a"><circle cx="30" cy="120" r="1.6"/><circle cx="170" cy="120" r="1.6"/><circle cx="100" cy="121" r="1.3"/></g></svg></div>';

  /* เพลงธีมปีใหม่ "Midnight Sparkle" — กล่องดนตรี/ระฆังแก้ว คีย์ C major จังหวะสบายๆ + เขย่ากระดิ่งเบาๆ + ระฆังประกายตอนผลตรวจ (สร้างด้วยโค้ดทั้งหมด ไม่มีไฟล์เพลง ไม่มีลิขสิทธิ์) */
  var music = (function () {
    function hz(m) { return 440 * Math.pow(2, (m - 69) / 12); }
    var NO = [[48, 55, 64, 67], [45, 52, 60, 64], [41, 48, 57, 60], [43, 50, 59, 62]];   /* C · Am · F · G */
    var BR = [[41, 48, 57, 64], [43, 50, 59, 65], [40, 47, 55, 64], [48, 55, 64, 72]];   /* Fmaj7 · G7 · Em · C */
    var ML = [76, 79, 77, 76, 74, 72, 74, 79, 81, 79, 77, 76, 74, 76, 72, 72];
    var MB = [81, 79, 83, 81, 79, 76, 84, 79, 81, 77, 79, 74, 76, 79, 84, 84];
    var DK = [84, 88, 91, 96];
    function bell(A, bus, f, t, dur, g) {
      t = Math.max(t, A.currentTime || 0);
      [[1, 1], [2.76, .32], [5.4, .1], [2, .18]].forEach(function (h, i) {
        var o = A.createOscillator(), e = A.createGain(); o.type = 'sine'; o.frequency.value = f * h[0];
        var d = dur / (1 + i * .9); e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(g * h[1], t + .004); e.gain.exponentialRampToValueAtTime(.0003, t + d);
        o.connect(e); e.connect(bus); o.start(t); o.stop(t + d + .05);
      });
    }
    function pad(A, bus, f, t, dur, g) {
      t = Math.max(t, A.currentTime || 0);
      var e = A.createGain(), lp = A.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = Math.min(3000, f * 5);
      e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(g, t + .02); e.gain.exponentialRampToValueAtTime(g * .4, t + .4); e.gain.exponentialRampToValueAtTime(.0004, t + dur);
      lp.connect(e); e.connect(bus);
      [[1, 1, 'triangle'], [2, .25, 'sine']].forEach(function (h) { var o = A.createOscillator(), gg = A.createGain(); o.type = h[2]; o.frequency.value = f * h[0]; gg.gain.value = h[1]; o.connect(gg); gg.connect(lp); o.start(t); o.stop(t + dur + .05); });
    }
    function shk(A, M, t, g) {
      var s = A.createBufferSource(), hp = A.createBiquadFilter(), e = A.createGain(); s.buffer = M.ny.nb;
      hp.type = 'highpass'; hp.frequency.value = 7000; e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(g, t + .008); e.gain.exponentialRampToValueAtTime(.0003, t + .09);
      s.connect(hp); hp.connect(e); e.connect(M.out); s.start(t, Math.random()); s.stop(t + .1);
    }
    function sparkle(A, M, t) { for (var i = 0; i < 9; i++) bell(A, M.res, hz(72 + [0, 4, 7, 12, 16, 19, 24, 28, 31][i]), t + i * .07, 2.2, .05); }
    return {
      title: 'Midnight Sparkle',
      build: function (A, M) {
        var b = A.createBuffer(1, A.sampleRate * 2, A.sampleRate), d = b.getChannelData(0); for (var i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
        M.ny = { nb: b, step: 0, next: 0, bellT: 0, beatT: 0, lp: -1 };
      },
      sched: function (A, M, u) {
        var N = M.ny; if (!N) return;
        var now = u.now != null ? u.now : A.currentTime, x = M.mix;
        if (!N.next || N.next < now - .5) N.next = now + .05;
        while (N.next < now + .25) {
          var t = N.next, br = x.r > x.w, k = N.step % 8, bar = Math.floor(N.step / 8), ch = (br ? BR : NO)[bar % 4];
          var bus = br ? M.res : M.warm, lvl = br ? x.r : x.w;
          if (lvl > .02) {
            if (k === 0) { pad(A, bus, hz(ch[0]), t, 2.4, .11); pad(A, bus, hz(ch[1]), t + .01, 2.2, .06); }
            if (k === 2 || k === 6) pad(A, bus, hz(ch[2]), t, 1.2, .05);
            if (k === 4) pad(A, bus, hz(ch[3]), t, 1.2, .05);
            if (k === 0 || k === 4) { var mel = (br ? MB : ML)[(bar % 8) * 2 + (k === 4 ? 1 : 0)]; bell(A, bus, hz(mel), t + .01, 1.8, k === 0 ? .1 : .08); }
            if (k === 7 && bar % 2) bell(A, bus, hz((br ? MB : ML)[(bar % 8) * 2 + 1] + 12), t, .9, .03);
            if (k % 2) shk(A, M, t, .018 * lvl);
          }
          N.step++; N.next += br ? .27 : .3;
        }
        if (x.d > .05 && now > N.bellT) { N.bellT = now + 1.6 + Math.random() * 1.6; bell(A, M.dark, hz(DK[Math.floor(Math.random() * DK.length)]), now + .05, 3.5, .05); }
        if (x.t > .05 && now > N.beatT) { var bpm = 62 + x.t * 30; u.kick(M.ten, now + .02, .3); N.beatT = now + 60 / bpm; }
      },
      mix: function (A, M, p, now) {
        var N = M.ny; if (!N) return; var t = now != null ? now : A.currentTime;
        if (N.lp >= 0 && N.lp < .86 && p >= .86 && p < .95) sparkle(A, M, t + .02);
        N.lp = p;
      }
    };
  })();
  (window.VCHT = window.VCHT || {}).newyear = { css: css, stage: stage, cam: cam + cam2, tap: tap, music: music };
  if (window.__vchApply) window.__vchApply();
})();
