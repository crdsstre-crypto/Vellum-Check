/* hero-scene.js — หน้าปกแบบเล่าเรื่องตามการเลื่อน (โต๊ะทำงาน → ส่อง UV → ตราประทับ → การ์ดผลตรวจ)
   - สร้างจาก hero-proto.html (ต้นแบบ) · อยู่ใน Shadow DOM จึงไม่ชนกับ art.css / style.css
   - เลื่อนภายในกล่องของตัวเอง (หน้าแรกของเว็บไม่เลื่อน) · ซ่อนส่วนหัวเดิม main > .hero ด้วย html.vch-on
   - ข้อมูลในสัญญาตัวอย่างเป็นข้อมูลสมมติทั้งหมด
   - ปิด: ลบ <script src="hero-scene.js"> ออกจาก index.html ส่วนหัวเดิมจะกลับมาเอง */
(function () {
  'use strict';
  if (window.__vcHeroScene) return; window.__vcHeroScene = 1;
  var CSS = ":host{display:block;position:relative;height:100vh;height:100svh;overflow-x:hidden;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;\n  background:#0a0806;color:#ececef;font-family:Prompt,system-ui,sans-serif;-webkit-font-smoothing:antialiased;scrollbar-width:none}\n:host::-webkit-scrollbar{display:none}\n\n  :host{--paper:#f5efe0;--ink:#2a251b;--hi:#ff4d5e;--md:#ffb020;--uv:#b06bff}\n  *{box-sizing:border-box}\n  .hx{position:relative;height:760vh}\n  .stage{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden;perspective:1000px}\n  .L{position:absolute;left:50%;top:50%;will-change:transform,opacity}\n  /* ---------- โต๊ะไม้ ---------- */\n  .desk{width:160%;height:160%;margin:0;transform-origin:50% 50%;\n        background:\n          radial-gradient(60% 50% at 30% 30%,rgba(255,196,120,.18),transparent 70%),\n          repeating-linear-gradient(90deg,rgba(0,0,0,.0) 0 118px,rgba(0,0,0,.28) 118px 121px),\n          repeating-linear-gradient(90deg,rgba(255,255,255,.025) 0 7px,rgba(0,0,0,.035) 7px 13px,rgba(255,255,255,.02) 13px 29px),\n          linear-gradient(180deg,#5b3a22,#4a2e1a 60%,#3b2414)}\n  .desk::after{content:\"\";position:absolute;inset:0;opacity:.5;background:radial-gradient(ellipse at 50% 50%,transparent 30%,rgba(0,0,0,.65) 85%)}\n  /* แสงโคมไฟ */\n  .pool{width:150vmax;height:150vmax;margin:-75vmax 0 0 -75vmax;border-radius:50%;\n        background:radial-gradient(circle at 50% 50%,rgba(255,214,150,.42),rgba(255,180,90,.16) 28%,transparent 55%);mix-blend-mode:screen;pointer-events:none}\n  .cam{position:absolute;inset:0;perspective:1000px;will-change:transform;transform:translate(calc(var(--cx,0px) + var(--shx,0px)),calc(var(--cy,0px) + var(--shy,0px))) rotate(var(--cr,0deg)) scale(1.03)}\n  .grain{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:multiply;opacity:.5}\n  .obj{filter:drop-shadow(16px 22px 14px rgba(0,0,0,.5))}\n  .pool{opacity:var(--po,1)}\n  .bulb{opacity:var(--bo,1)}\n  .note{width:100%;aspect-ratio:1;padding:10%;font:500 clamp(10px,3.4vmin,18px)/1.35 Sriracha,Prompt;color:#5a4410;\n        background:linear-gradient(160deg,#fff0a0,#ffd95a 70%,#f4c94a);box-shadow:inset 0 -10px 14px rgba(0,0,0,.08)}\n  .note::before{content:\"\";position:absolute;left:30%;top:-7%;width:40%;height:14%;background:rgba(255,255,255,.45);transform:rotate(-4deg)}\n  .steam path{stroke-dasharray:20 60;animation:stm 3.2s linear infinite;filter:blur(2px)}\n  .steam path+path{animation-delay:-1.6s}\n  @keyframes stm{0%{stroke-dashoffset:80;opacity:0}30%{opacity:.9}100%{stroke-dashoffset:0;opacity:0}}\n  .flash{position:absolute;inset:0;z-index:9;pointer-events:none;background:radial-gradient(circle at 50% 50%,rgba(200,140,255,.75),rgba(120,60,255,.25) 40%,transparent 70%);opacity:var(--fl,0);mix-blend-mode:screen}\n  .snd{position:absolute;left:12px;bottom:calc(12px + var(--vh-nav,0px) + env(safe-area-inset-bottom));z-index:50;display:flex;align-items:center;gap:6px;padding:8px 12px;border-radius:99px;border:1px solid rgba(255,255,255,.18);background:rgba(0,0,0,.5);color:#ddd;font:600 12px/1 Prompt;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);cursor:pointer}\n  .snd.on{border-color:#f5d27a;color:#f5d27a}\n  .obj svg{display:block;width:100%;height:100%;overflow:visible}\n  /* ---------- หัวข้อ ---------- */\n  .ttl{position:absolute;left:0;right:0;top:calc(var(--art-head,56px) + 4vh);margin:0;text-align:center;font-weight:800;line-height:1;z-index:20;pointer-events:none;\n       transform:translateY(var(--ty,0)) scale(var(--ts,1));opacity:var(--o1,1);filter:blur(var(--tb,0px)) drop-shadow(0 6px 24px rgba(0,0,0,.7))}\n  .ttl small{display:block;margin-bottom:10px;font:600 12px/1 Prompt;letter-spacing:.42em;color:#f3dcae}\n  .ttl span{display:block;background:linear-gradient(180deg,#fffaf0 15%,#f6dfa6 50%,#d9a54a 100%);-webkit-background-clip:text;background-clip:text;color:transparent}\n  .ttl .l1{font-size:clamp(50px,15vw,130px)}.ttl .l2{font-size:clamp(62px,19vw,170px)}\n  .hint{position:absolute;left:0;right:0;bottom:calc(4vh + var(--vh-nav,0px) + env(safe-area-inset-bottom));z-index:20;display:flex;flex-direction:column;align-items:center;gap:8px;font:500 13px/1 Prompt;color:#f3dcae;opacity:var(--o1,1);text-shadow:0 2px 10px #000}\n  .sc{display:inline-block;width:22px;height:34px;border:2px solid rgba(255,255,255,.55);border-radius:12px;position:relative}\n  .sc::after{content:\"\";position:absolute;left:50%;top:6px;width:4px;height:7px;margin-left:-2px;border-radius:2px;background:#fff;animation:sc 1.6s infinite}\n  @keyframes sc{60%{transform:translateY(10px);opacity:0}100%{opacity:0}}\n  /* ---------- ความมืด + UV ---------- */\n  .dark{position:absolute;inset:0;z-index:8;background:#05030a;opacity:var(--dk,0);pointer-events:none}\n  .vig{position:absolute;inset:0;z-index:19;pointer-events:none;background:radial-gradient(ellipse at 50% 50%,transparent 45%,rgba(0,0,0,.6))}\n  canvas.dust{position:absolute;inset:0;z-index:18;pointer-events:none}\n  /* ---------- สัญญา ---------- */\n  .cw{z-index:10;width:min(86vw,470px);transform-style:preserve-3d}\n  .paper{position:absolute;inset:0;border-radius:6px;background:var(--paper);\n         box-shadow:0 2px 0 #e2d8c1,0 40px 80px -20px rgba(0,0,0,.8);opacity:var(--pa,1)}\n  .rows .ink{filter:brightness(calc(1 - var(--pd,0)))}\n  .paper{filter:brightness(calc(1 - var(--pd,0)))}\n  .pp-clip{position:absolute;left:22px;top:-14px;width:18px;height:44px;border:3px solid #b9bcc2;border-bottom-color:#8d9097;border-radius:9px;transform:rotate(-8deg);box-shadow:1px 2px 2px rgba(0,0,0,.3);z-index:3}\n.pp-clip::after{content:\"\";position:absolute;left:2px;top:6px;width:7px;height:24px;border:2.5px solid #d4d7dc;border-top:0;border-radius:0 0 5px 5px}\n.pp-cv{position:absolute;inset:0;padding:30px 24px;display:flex;flex-direction:column;gap:11px;font-family:Sarabun,Prompt,sans-serif}\n.pp-cv{opacity:var(--o1,1)}.pp-cv em{opacity:calc(var(--o1,1) * .78)}\n.pp-cv small{font-size:11px;letter-spacing:.14em;color:#a08a62;text-align:center}\n.pp-cv b{font-size:clamp(15px,4.4vw,22px);color:#2b2216;text-align:center;padding-bottom:10px;margin-bottom:4px;border-bottom:1px solid #d9c9a6}\n.pp-ln{display:block;height:6px;border-radius:3px;background:#d8caa9}\n.pp-ln.s{width:72%}.pp-ln.m{width:55%;background:linear-gradient(90deg,#f6d77a,#f2c94c);opacity:.85}\n.pp-cv em{position:absolute;right:20px;bottom:22px;padding:6px 12px;border:2px solid #c41414;border-radius:6px;color:#c41414;font:800 14px/1 Prompt,sans-serif;font-style:normal;letter-spacing:.06em;transform:rotate(-10deg);opacity:.78;box-shadow:inset 0 0 0 2px rgba(196,20,20,.25)}\n.paper{background-image:radial-gradient(circle at 88% 92%,rgba(160,110,40,.10),transparent 30%),radial-gradient(circle at 8% 6%,rgba(255,255,255,.5),transparent 40%) !important}\n.obj.near{filter:drop-shadow(16px 22px 14px rgba(0,0,0,.5)) blur(1.4px)}.pool{background:radial-gradient(circle at 50% 50%,rgba(255,222,160,.46),rgba(255,184,96,.18) 26%,rgba(255,160,70,.05) 42%,transparent 55%) !important}.leafsh{opacity:.38 !important}.vig{background:radial-gradient(ellipse 75% 65% at 50% 46%,transparent 40%,rgba(10,5,2,.55) 78%,rgba(5,2,0,.85)) !important}.cw{filter:drop-shadow(0 0 30px rgba(255,210,140,.22))}.note{box-shadow:inset 0 -10px 14px rgba(0,0,0,.08),0 0 0 1px rgba(180,140,30,.25) !important}.ttl span{filter:drop-shadow(0 2px 0 rgba(120,70,20,.55)) drop-shadow(0 0 18px rgba(255,190,100,.35))}.obj.hlp{filter:drop-shadow(14px 18px 10px rgba(0,0,0,.5)) drop-shadow(0 0 8px rgba(255,226,60,.35))}.paper::before{content:\"\";position:absolute;inset:0;border-radius:inherit;background:repeating-linear-gradient(0deg,transparent 0 27px,rgba(42,37,27,.035) 27px 28px)}\n  .paper::after{content:\"\";position:absolute;inset:0;border-radius:inherit;background:rgba(40,10,80,.55);opacity:var(--pu,0)}\n  .rows{position:relative;padding:20px 18px 16px;transform-style:preserve-3d}\n  .row{position:relative;height:34px;display:flex;align-items:center;transform-style:preserve-3d;will-change:transform,opacity}\n  .row .ink{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;gap:8px;white-space:nowrap;overflow:hidden;font:400 13.5px/1 Sarabun,Prompt;color:var(--ink);opacity:var(--io,1)}\n  .row.h .ink{font:700 19px/1 Prompt}\n  .row.sig .ink{justify-content:space-between;font:400 11px/1 Prompt;color:#8a7f6a}.row.sig .ink i{flex:1;margin:0 8px;border-bottom:1px dotted #b8ad95}\n  .row .ink b{font-weight:600}\n  .row.rk .ink .mk{position:absolute;left:-4px;right:-4px;top:58%;height:38%;border-radius:3px;background:var(--c);opacity:calc(var(--rm,0) * .32)}\n  /* หมึกล่องหน */\n  .row.hid .ink{color:transparent}\n  .row.hid .uvt{position:absolute;inset:0;display:flex;align-items:center;white-space:nowrap;font:700 13.5px/1 Sarabun,Prompt;color:#ff6fa8;\n       text-shadow:0 0 6px rgba(255,80,160,.9),0 0 16px rgba(190,90,255,.7);opacity:calc(var(--io,1) * var(--lit,0))}\n  .uvl{position:absolute;inset:0;z-index:5;pointer-events:none;border-radius:6px;opacity:var(--uo,0);\n       -webkit-mask:radial-gradient(circle 80px at var(--bx,50%) var(--by,50%),#000 55%,transparent 100%);mask:radial-gradient(circle 80px at var(--bx,50%) var(--by,50%),#000 55%,transparent 100%)}\n  .uvl .rows{padding:20px 18px 16px}\n  .uvl .row .t{position:absolute;inset:0;display:flex;align-items:center;white-space:nowrap;font:700 13.5px/1 Sarabun,Prompt;color:#ff7ab2;text-shadow:0 0 6px rgba(255,80,160,.95),0 0 18px rgba(190,90,255,.8)}\n  .uvl .row .t.dim{color:rgba(225,210,255,.55);text-shadow:none;font-weight:400}\n  .uvl .row.h .t{font:700 19px/1 Prompt}\n  .beam{position:absolute;z-index:6;width:240px;height:240px;margin:-120px 0 0 -120px;border-radius:50%;pointer-events:none;opacity:var(--uo,0);\n        background:radial-gradient(circle,rgba(176,107,255,.38),rgba(120,60,255,.14) 40%,transparent 70%);mix-blend-mode:screen;left:var(--bx,50%);top:var(--by,50%)}\n  .torch{position:absolute;z-index:7;left:var(--bx,50%);top:var(--by,50%);width:120px;height:26px;margin:46px 0 0 30px;transform:rotate(-35deg);transform-origin:0 50%;opacity:var(--uo,0);pointer-events:none}\n  /* หน้าการ์ดผลตรวจ */\n  .row .card{position:absolute;left:-6px;right:-6px;top:-8px;bottom:-8px;display:flex;align-items:center;gap:10px;padding:0 12px 0 16px;border-radius:14px;background:#17181d;border:1px solid rgba(255,255,255,.08);\n       box-shadow:0 14px 30px -14px rgba(0,0,0,.9),0 0 30px -8px var(--c);opacity:var(--co,0);overflow:hidden}\n  .row .card::before{content:\"\";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--c)}\n  .row .card i{flex:none;width:9px;height:9px;border-radius:50%;background:var(--c);box-shadow:0 0 10px var(--c)}\n  .row .card b{flex:1;min-width:0;font:700 14px/1.2 Prompt;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n  .row .card em{flex:none;padding:3px 8px;border-radius:99px;background:color-mix(in srgb,var(--c) 22%,transparent);color:var(--c);font:700 10.5px/1.3 Prompt;font-style:normal}\n  .row .card em.u{background:rgba(176,107,255,.2);color:#d6b4ff}\n  /* ---------- UV v2 ---------- */\n  .beam,.torch{display:none}\n  .uvl{-webkit-mask:radial-gradient(ellipse 96px 62px at var(--bx,50%) var(--by,50%),#000 50%,transparent 100%);mask:radial-gradient(ellipse 96px 62px at var(--bx,50%) var(--by,50%),#000 50%,transparent 100%)}\n  .uvs{position:absolute;left:0;top:0;z-index:7;overflow:visible;pointer-events:none;opacity:var(--uo,0)}\n  .uvs .scr{mix-blend-mode:screen}\n  .row.hid .uvt{opacity:var(--io,1)}\n  .uvt .ch{display:inline-block;white-space:pre;opacity:0;will-change:opacity,filter}\n  .uvtag{position:absolute;right:-6px;top:-13px;z-index:3;padding:3px 8px;border-radius:99px;background:#ff3d8b;color:#fff;font:700 10px/1 Prompt;white-space:nowrap;\n         box-shadow:0 0 14px rgba(255,61,139,.85);opacity:calc(var(--tg,0) * var(--io,1));transform:translateY(calc((1 - var(--tg,0)) * 8px)) scale(calc(.6 + .4 * var(--tg,0)));pointer-events:none}\n  .uvring{position:absolute;left:-8px;right:-8px;top:2px;bottom:2px;z-index:2;border:1.5px solid #ff6fb0;border-radius:10px;pointer-events:none;\n          box-shadow:0 0 12px rgba(255,80,170,.6),inset 0 0 10px rgba(255,80,170,.25);opacity:calc(var(--rg,0) * var(--io,1));clip-path:inset(0 calc((1 - var(--rg,0)) * 100%) 0 0 round 10px)}\n  .uvc{position:absolute;left:50%;z-index:22;top:calc(var(--art-head,56px) + 2.5vh + 44px);transform:translateX(-50%);display:flex;align-items:center;gap:8px;padding:6px 12px 6px 8px;border-radius:99px;\n       background:rgba(20,8,36,.7);border:1px solid rgba(214,180,255,.35);color:#e9d8ff;font:600 12.5px/1 Prompt;opacity:var(--co2,0);pointer-events:none;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}\n  .uvc i{display:flex;gap:4px}.uvc i b{width:8px;height:8px;border-radius:50%;background:rgba(214,180,255,.25);transition:background .25s,box-shadow .25s}\n  .uvc i b.on{background:#ff6fb0;box-shadow:0 0 8px #ff6fb0}\n  .uvc span b{color:#fff}\n  /* v8: ลำแสงโคมไฟ */\n  .shaft{position:absolute;inset:0;z-index:14;pointer-events:none;opacity:var(--sh,0);mix-blend-mode:screen}\n  /* v8: ลายเซ็น */\n  .row.sig .ink .sg{position:relative}\n  .row.sig .ink .sg svg{position:absolute;left:4%;bottom:-2px;width:92%;height:24px;overflow:visible}\n  .row.sig .ink .sg path{fill:none;stroke:#1f3a8a;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}\n  .row.sig .ink .gap{flex:none;width:14px}\n  .row.sig .ink .wt{position:absolute;left:0;right:0;bottom:3px;text-align:center;font:600 9.5px/1 Prompt;color:#c08a1e;opacity:var(--wt,0);animation:vcblink 1.4s ease-in-out infinite}\n  @keyframes vcblink{50%{opacity:calc(var(--wt,0) * .35)}}\n  .row.sig .ink i.me{position:relative;border-bottom-color:#d9a54a}\n  /* v8: การ์ดพลิก */\n  .row .card{transform:perspective(700px) translateY(var(--lift,0px)) translateX(calc((1 - var(--cp,1)) * 40px)) scale(calc((.86 + .14 * var(--cp,1)) * var(--lsc,1))) rotateX(var(--frot,0deg));cursor:pointer}\n  .row .card .fr{display:flex;align-items:center;gap:10px;flex:1;min-width:0}\n  .row .card .bkf{display:none;flex:1;min-width:0;flex-direction:column;justify-content:center;gap:3px}\n  .row .card .bkf small{font:700 9.5px/1 Prompt;letter-spacing:.12em;color:#3be0c0}\n  .row .card .bkf span{font:600 12px/1.3 Prompt;color:#eafff9;white-space:normal}\n  .row .card.bk-on .fr{display:none}.row .card.bk-on .bkf{display:flex}\n  .row .card.bk-on{background:linear-gradient(135deg,rgba(12,52,48,.82),rgba(14,24,28,.75))}\n  .flh{display:block;margin:0 0 10px;text-align:center;font:500 12.5px/1 Prompt;color:#bfe9df;opacity:.9}\n  .flh b{display:inline-block;animation:vctap 1.6s ease-in-out infinite}\n  @keyframes vctap{50%{transform:translateY(-3px)}}\n  /* v7: ไฟฉายเปิด */\n  .uvs{opacity:var(--to,0)}\n  #uled{opacity:var(--led,0)}\n  #ucone,#uspot{opacity:var(--bk,0)}\n  /* v7: กระดาษม้วน + ฉีก */\n  .curl{position:absolute;right:0;bottom:0;z-index:4;width:var(--cs,0px);height:var(--cs,0px);pointer-events:none;opacity:var(--pa,1);\n        background:linear-gradient(315deg,transparent 49%,#d8ccb0 50%,#efe5cf 62%,#fffaf0 78%,#e2d6bb 100%);border-radius:0 0 6px 0;\n        box-shadow:-10px -10px 18px -6px rgba(0,0,0,.45);filter:brightness(calc(1 - var(--pd,0)))}\n  .curl::before{content:\"\";position:absolute;inset:0;background:linear-gradient(315deg,#0b0710 0 49%,transparent 50%)}\n  .row .strip{position:absolute;left:-18px;right:-18px;top:-1px;bottom:-1px;z-index:-1;background:var(--paper);opacity:var(--sb,0);\n              box-shadow:0 18px 30px -12px rgba(0,0,0,.7);filter:brightness(calc(1 - var(--pd,0)))}\n  .row .strip::after{content:\"\";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 40px,rgba(120,100,70,.05) 40px 41px)}\n  .scraps{position:absolute;left:50%;top:50%;z-index:9;pointer-events:none}\n  .scraps i{position:absolute;width:var(--w);height:var(--h);margin:calc(var(--h) / -2) 0 0 calc(var(--w) / -2);background:#efe6d2;box-shadow:0 4px 8px rgba(0,0,0,.4);opacity:var(--sco,0);\n            clip-path:polygon(0 10%,40% 0,100% 20%,85% 100%,20% 90%);filter:brightness(calc(1 - var(--pd,0)))}\n  /* v7: การ์ดกระจกเรืองแสง */\n  @property --ang{syntax:'<angle>';inherits:false;initial-value:0deg}\n  @keyframes vcspin{to{--ang:360deg}}\n  .row .card{background:linear-gradient(135deg,rgba(40,38,52,.72),rgba(18,18,24,.62));-webkit-backdrop-filter:blur(10px) saturate(1.3);backdrop-filter:blur(10px) saturate(1.3);\n             border:1px solid rgba(255,255,255,.14);pointer-events:auto;cursor:default;transition:box-shadow .25s;\n             transform:translateY(var(--lift,0px)) translateX(calc((1 - var(--cp,1)) * 40px)) scale(calc((.86 + .14 * var(--cp,1)) * var(--lsc,1)))}\n  .row .card::after{content:\"\";position:absolute;inset:0;border-radius:inherit;padding:1.5px;pointer-events:none;\n             background:conic-gradient(from var(--ang),transparent 0 55%,var(--c) 75%,#fff 80%,var(--c) 85%,transparent 100%);\n             -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);\n             animation:vcspin 3.6s linear infinite;opacity:.9}\n  .row:nth-child(odd) .card::after{animation-duration:4.4s;animation-direction:reverse}\n  .row .card b{text-shadow:0 1px 0 rgba(0,0,0,.5)}\n  .row .card .gl{position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:linear-gradient(115deg,rgba(255,255,255,.14),transparent 38%);}\n  .row .card:hover,.row .card:active{--lift:-4px;--lsc:1.02;box-shadow:0 22px 40px -14px rgba(0,0,0,.95),0 0 40px -6px var(--c)}\n  /* v7: รุ่งเช้า + ปุ่มเงาวิ่ง */\n  .dawn{position:absolute;inset:0;z-index:18;pointer-events:none;opacity:var(--dw,0);mix-blend-mode:screen;\n        background:radial-gradient(120% 70% at 15% -10%,rgba(255,196,120,.45),rgba(255,150,80,.12) 45%,transparent 70%),linear-gradient(180deg,rgba(255,200,140,.08),transparent 40%)}\n  .end a.go{position:relative;overflow:hidden}\n  .end a.go::after{content:\"\";position:absolute;top:-20%;bottom:-20%;left:-40%;width:30%;transform:skewX(-20deg);\n        background:linear-gradient(90deg,transparent,rgba(255,255,255,.65),transparent);animation:vcsheen 2.8s ease-in-out infinite}\n  @keyframes vcsheen{0%,55%{left:-40%}100%{left:130%}}\n  .end a.go{animation:vcpulse 2.8s ease-in-out infinite}\n  @keyframes vcpulse{0%,100%{box-shadow:0 14px 34px -12px rgba(34,195,230,.85)}50%{box-shadow:0 14px 44px -8px rgba(34,195,230,1),0 0 0 4px rgba(59,224,192,.15)}}\n  /* v9: ปุ่มเสียง — แผ่นเสียง + คลื่นเสียง + กระจกฝ้าขอบทอง */\n  .snd{gap:9px;padding:5px 14px 5px 5px;border:1px solid rgba(246,223,166,.38);color:#f6dfa6;font:600 12.5px/1 Prompt;\n       background:linear-gradient(135deg,rgba(255,240,200,.16),rgba(255,255,255,.04) 60%);-webkit-backdrop-filter:blur(12px) saturate(1.4);backdrop-filter:blur(12px) saturate(1.4);\n       box-shadow:inset 0 1px 0 rgba(255,255,255,.22),inset 0 -1px 0 rgba(0,0,0,.25),0 10px 26px -10px rgba(0,0,0,.8);transition:border-color .3s,box-shadow .3s,padding .3s}\n  .snd.on{border-color:rgba(246,214,140,.85);padding-right:12px;box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 10px 26px -10px rgba(0,0,0,.8),0 0 22px -4px rgba(246,196,100,.7)}\n  .snd::before,.snd::after{content:\"\";position:absolute;inset:-1px;border-radius:inherit;border:1.5px solid rgba(246,210,140,.7);opacity:0;pointer-events:none}\n  .snd.on::before{animation:sndr 2.6s ease-out infinite}.snd.on::after{animation:sndr 2.6s 1.3s ease-out infinite}\n  @keyframes sndr{0%{opacity:.75;transform:scale(1)}100%{opacity:0;transform:scale(1.45,1.9)}}\n  .snd .vw{position:relative;flex:none;width:32px;height:32px}\n  .snd .vin{position:absolute;inset:0;border-radius:50%;animation:vspin 2.4s linear infinite;animation-play-state:paused;\n       background:radial-gradient(circle,transparent 30%,rgba(255,255,255,.05) 31% 32%,transparent 33% 45%,rgba(255,255,255,.06) 46% 47%,transparent 48% 60%,rgba(255,255,255,.05) 61% 62%,transparent 63%),\n                  conic-gradient(from 30deg,#151515,#2b2b2b 12%,#111 25%,#151515 50%,#2b2b2b 62%,#111 75%,#151515);\n       box-shadow:0 0 0 1.5px rgba(246,223,166,.55),0 3px 8px rgba(0,0,0,.6)}\n  .snd .vin i{position:absolute;left:50%;top:50%;width:13px;height:13px;margin:-6.5px;border-radius:50%;display:grid;place-items:center;\n       background:radial-gradient(circle at 35% 30%,#ffe9a8,#d9a54a 60%,#9a6d22)}\n  .snd .vin i svg{width:9px;height:9px}\n  .snd .vin i::after{content:\"\";position:absolute;width:2px;height:2px;border-radius:50%;background:#1a1206}\n  .snd.on .vin{animation-play-state:running}\n  .snd .arm{position:absolute;right:-5px;top:-4px;width:3px;height:21px;border-radius:2px;transform-origin:50% 2px;transform:rotate(-8deg);transition:transform .6s cubic-bezier(.3,1.4,.5,1);\n       background:linear-gradient(90deg,#fff1c4,#c8933a);box-shadow:1px 1px 2px rgba(0,0,0,.6)}\n  .snd .arm::before{content:\"\";position:absolute;left:-2px;top:-2px;width:7px;height:7px;border-radius:50%;background:#e8c27a;box-shadow:0 1px 2px rgba(0,0,0,.5)}\n  .snd .arm::after{content:\"\";position:absolute;left:-1px;bottom:-3px;width:5px;height:6px;border-radius:1px;background:#3a2a10}\n  .snd.on .arm{transform:rotate(26deg)}\n  .snd .eq{display:flex;align-items:flex-end;gap:2.5px;height:16px}\n  .snd .eq i{width:3px;height:100%;border-radius:2px;background:linear-gradient(#fff6d6,#d9a54a);transform-origin:50% 100%;transform:scaleY(.16);transition:transform .08s linear;opacity:.85}\n  .snd .tx{max-width:40px;overflow:hidden;white-space:nowrap;transition:max-width .35s,opacity .3s}\n  .snd.on .tx{max-width:0;opacity:0}\n  .stip{position:absolute;left:12px;bottom:calc(108px + var(--vh-nav,0px) + env(safe-area-inset-bottom));z-index:51;padding:9px 13px;border-radius:14px;\n        background:linear-gradient(135deg,rgb(40,30,14),rgb(24,18,10));border:1px solid rgba(246,214,140,.55);color:#fbe9bd;font:600 12.5px/1 Prompt;white-space:nowrap;\n        -webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);box-shadow:0 10px 26px -8px rgba(0,0,0,.8),0 0 18px -6px rgba(246,196,100,.6);\n        opacity:0;transform:translateY(8px) scale(.94);transform-origin:20px 100%;transition:opacity .35s,transform .45s cubic-bezier(.3,1.5,.5,1);pointer-events:none}\n  .stip::after{content:\"\";position:absolute;z-index:-1;left:18px;bottom:-6px;width:10px;height:10px;transform:rotate(45deg);background:rgb(36,27,13);border-right:1px solid rgba(246,214,140,.55);border-bottom:1px solid rgba(246,214,140,.55)}\n  .stip.show{opacity:1;transform:none}\n  @keyframes vspin{to{transform:rotate(360deg)}}\n  /* ข้อ 1: เขียนตัวเอง */\n  .row .ink{clip-path:inset(-6px calc(100% - var(--wx,4000px)) -6px -6px)}\n  .row .ink .tx{display:inline-flex;align-items:center;gap:8px}\n  .nib{position:absolute;z-index:8;left:0;top:0;width:58px;height:14px;margin:-12px 0 0 -2px;transform-origin:2px 12px;pointer-events:none;opacity:var(--no,0);\n       transform:translate(var(--nx,0px),var(--ny,0px)) rotate(-38deg) translateY(var(--nw,0px));filter:drop-shadow(3px 6px 4px rgba(0,0,0,.45))}\n  /* ข้อ 3: ตราประทับ */\n  .stamp{position:absolute;z-index:9;left:50%;top:46%;width:min(66%,300px);padding:12px 10px 10px;border:5px solid #e8263d;border-radius:14px;text-align:center;color:#ff3348;pointer-events:none;\n         font:800 clamp(22px,7vw,34px)/1.05 Prompt;letter-spacing:.02em;background:rgba(232,38,61,.06);\n         box-shadow:0 0 0 3px rgba(232,38,61,.25) inset,0 0 26px rgba(255,40,70,.55);text-shadow:0 0 14px rgba(255,40,70,.8);\n         opacity:var(--so,0);transform:translate(-50%,-50%) rotate(-11deg) scale(var(--ss,1));\n         -webkit-mask:radial-gradient(circle at 30% 40%,#000 60%,rgba(0,0,0,.75) 61%,#000 70%);mask:radial-gradient(circle at 30% 40%,#000 60%,rgba(0,0,0,.75) 61%,#000 70%)}\n  .stamp small{display:block;margin-top:6px;font:700 10.5px/1 Prompt;letter-spacing:.3em;opacity:.85}\n  .splat{position:absolute;z-index:8;left:50%;top:46%;width:2px;height:2px;pointer-events:none;opacity:var(--sp,0)}\n  .splat i{position:absolute;border-radius:50%;background:#e8263d;box-shadow:0 0 10px rgba(255,40,70,.7);transform:translate(calc(var(--dx) * var(--sr,0)),calc(var(--dy) * var(--sr,0)))}\n  .shock{position:absolute;z-index:8;left:50%;top:46%;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;border:3px solid rgba(255,70,90,.8);pointer-events:none;\n         opacity:var(--ko,0);transform:scale(var(--ks,1))}\n  /* ข้อ 4: การ์ดเด้ง + ตัวนับ */\n  .row .card{transform:translateX(calc((1 - var(--cp,1)) * 40px)) scale(calc(.86 + .14 * var(--cp,1)))}\n  .rh .money{display:inline-flex;align-items:center;gap:6px;margin-top:10px;padding:6px 12px;border-radius:99px;background:rgba(255,77,94,.12);border:1px solid rgba(255,77,94,.35);color:#ffb3bb;font:600 12.5px/1 Prompt}\n  .rh .money b{color:#fff;font-weight:800}\n  .rh h2 em .n{display:inline-block;min-width:.6em;transform:scale(var(--nb,1))}\n  /* ข้อ 6: ข้าม / ดูอีกรอบ */\n  .skip{position:absolute;right:12px;bottom:calc(12px + var(--vh-nav,0px) + env(safe-area-inset-bottom));z-index:50;padding:8px 14px;border-radius:99px;border:1px solid rgba(255,255,255,.22);background:rgba(0,0,0,.55);color:#f3dcae;\n        font:600 12px/1 Prompt;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);cursor:pointer;transition:opacity .3s,transform .3s}\n  .skip.off{opacity:0;transform:translateY(10px);pointer-events:none}\n  .end .again{display:flex;align-items:center;justify-content:center;gap:6px;margin:10px auto 0;padding:8px 14px;border:0;background:none;color:#9a9aa3;font:500 13px/1 Prompt;cursor:pointer}\n  .end .again:hover{color:#f3dcae}\n  :host(.playing) .skip{opacity:0;pointer-events:none}\n  /* ---------- ข้อความนำ + ผลสรุป ---------- */\n  .cap{position:absolute;left:0;right:0;z-index:21;pointer-events:none;text-align:center}\n  .cap p{position:absolute;left:0;right:0;margin:0 auto;max-width:360px;padding:0 20px;font:600 15px/1.5 Prompt;color:#fff;text-shadow:0 2px 12px #000;opacity:0;transform:translateY(10px);transition:opacity .4s,transform .4s}\n  .cap p.on{opacity:1;transform:none}.cap p b{color:#f6dfa6}.cap p .u{color:#d6b4ff}\n  .cap.top{top:calc(var(--art-head,56px) + 2.5vh)}.cap.bot{bottom:calc(5vh + env(safe-area-inset-bottom))}\n  .cap.bot p{bottom:0}\n  .rh{position:absolute;left:0;right:0;z-index:21;text-align:center;opacity:var(--ro,0);transform:translateY(calc((1 - var(--ro,0)) * 16px));pointer-events:none}\n  .rh small{display:block;font:600 11.5px/1 Prompt;letter-spacing:.3em;color:#9a9aa3}\n  .rh h2{margin:8px 0 0;font:800 26px/1.2 Prompt}.rh h2 em{font-style:normal;color:#ff7a86}\n  .rh p{margin:6px 0 0;font:400 13px/1.5 Prompt;color:#c9b8ff}\n  .end{position:absolute;left:50%;z-index:21;width:min(90vw,470px);transform:translate(-50%,calc((1 - var(--eo,0)) * 30px));opacity:var(--eo,0);pointer-events:var(--ep,none)}\n  .end a.go{display:flex;align-items:center;justify-content:center;gap:8px;padding:16px;border-radius:16px;background:linear-gradient(135deg,#3be0c0,#22c3e6);color:#04201c;font:800 16px/1 Prompt;text-decoration:none;box-shadow:0 14px 34px -12px rgba(34,195,230,.85)}\n  .end a.paste{display:block;margin-top:8px;padding:14px 16px;border-radius:16px;border:1.5px dashed rgba(255,255,255,.25);color:#a1a1aa;font:400 14px/1 Prompt;text-decoration:none}\n  .prog{position:absolute;right:10px;top:50%;z-index:50;width:3px;height:120px;margin-top:-60px;border-radius:2px;background:rgba(255,255,255,.12)}\n  .prog i{position:absolute;left:0;right:0;top:0;height:calc(var(--pp,0) * 100%);border-radius:2px;background:linear-gradient(#f6dfa6,#b06bff,#ff4d5e)}\n\n  .prog{top:calc(50% + 20px)}\n  :host(.vh-tight) .end a.paste,:host(.vh-tight) .end .note2{display:none}\n  :host(.vh-tight) .end .again{margin-top:6px}\n  .skip{left:50%;right:auto;transform:translateX(-50%)}.skip.off{transform:translate(-50%,10px)}\n  .end .more{display:flex;justify-content:center;gap:14px;margin-top:4px;font:500 12.5px/1 Prompt}\n  .end .more a{color:#bfb6a3;text-decoration:none;border-bottom:1px dashed rgba(191,182,163,.4);padding-bottom:2px}\n  .end .note2{margin:10px 0 0;text-align:center;font:400 11px/1.5 Prompt;color:#7d7a74}\n  @media (max-height:700px){.end .again{margin-top:4px}.flh{margin-bottom:6px}}\n\n  /* v7: ไอน้ำกาแฟ (เบลอ+ขยับ) แยกเลเยอร์ ไม่ให้ลากทั้งฉากวาดใหม่ */\n  .steam{will-change:transform}\n  /* v17: แว่นขยายแทนไฟฉาย UV — ข้อที่เขียนตัวเล็ก (ไม่ใช่หมึกล่องหน) */\n  .row.hid .ink{color:#8f846f;font-size:6.6px;letter-spacing:.01em;opacity:calc(var(--io,1) * (1 - var(--lit,0)))}\n  .row.hid .uvt{color:#9e2219;font:700 13px/1 Sarabun,Prompt;text-shadow:none}\n  .uvt .ch{background:linear-gradient(transparent 56%,rgba(255,204,80,.62) 56% 94%,transparent 94%)}\n  .uvring{border-color:#c9851c;box-shadow:0 0 0 3px rgba(240,180,60,.16)}\n  .uvtag{background:#b06d14;box-shadow:0 4px 12px rgba(120,60,0,.45)}\n  .row .card em.u{background:rgba(242,195,90,.2);color:#ffd88a}\n  .uvc{background:rgba(36,22,8,.74);border-color:rgba(242,195,90,.42);color:#ffe9c0}\n  .uvc i b{background:rgba(242,195,90,.25)}.uvc i b.on{background:#f2c35a;box-shadow:0 0 8px #f2c35a}\n  .cap p .u{color:#ffd27a}\n  .uvl{background:var(--paper);-webkit-mask:radial-gradient(circle var(--lr,46px) at var(--bx,50%) var(--by,50%),#000 96%,transparent 100%);mask:radial-gradient(circle var(--lr,46px) at var(--bx,50%) var(--by,50%),#000 96%,transparent 100%)}\n  .uvl::before{content:\"\";position:absolute;inset:0;background:repeating-linear-gradient(0deg,transparent 0 27px,rgba(42,37,27,.035) 27px 28px)}\n  .uvl .rows{transform-origin:var(--bx,50%) var(--by,50%);transform:scale(2.3)}\n  .uvl .row .t,.uvl .row .t.dim{color:var(--ink);text-shadow:none;font:400 13.5px/1 Sarabun,Prompt}\n  .uvl .row.h .t{font:700 19px/1 Prompt}\n  .uvl .row.fp .t{font-size:6.6px;font-weight:600;color:#3a3020;letter-spacing:.01em}\n  .uvl .row.sig .t{font:400 11px/1 Prompt;color:#8a7f6a}\n  #ucone,#uspot,#udust,#uled{display:none}\n  /* v19: ปุ่มเปลี่ยนฉาก + แผงเลือกฉาก + ม่านเปลี่ยนฉาก */\n  .scn{position:absolute;right:12px;top:calc(var(--art-head,56px) + 12px);z-index:52;display:flex;align-items:center;gap:7px;height:44px;padding:0 14px 0 6px;border-radius:99px;cursor:pointer;\n       border:1px solid rgba(246,223,166,.4);color:#f6dfa6;font:600 13px/1 Prompt;background:linear-gradient(135deg,rgba(255,240,200,.16),rgba(255,255,255,.04) 60%);\n       -webkit-backdrop-filter:blur(12px) saturate(1.4);backdrop-filter:blur(12px) saturate(1.4);box-shadow:inset 0 1px 0 rgba(255,255,255,.2),0 10px 26px -10px rgba(0,0,0,.8);transition:opacity .3s,transform .3s}\n  .scn i{display:grid;place-items:center;width:32px;height:32px;border-radius:50%;font-style:normal;font-size:17px;background:rgba(0,0,0,.35);box-shadow:inset 0 0 0 1.5px rgba(246,223,166,.5)}\n  .scn:hover{transform:translateY(-1px)}.scn:focus-visible{outline:2px solid #f6dfa6;outline-offset:3px}\n  .scn.off{opacity:0;pointer-events:none;transform:translateY(-6px)}\n  @media (max-width:420px){.scn{padding:0 6px}.scn span{display:none}}\n  :host([data-th=noir]) .scn{border-radius:4px;border-color:#888;color:#eee;background:rgba(15,15,15,.75);font-family:'IBM Plex Mono',Prompt;letter-spacing:.04em}\n  :host([data-th=noir]) .scn i{border-radius:3px;background:#1d1d1d;box-shadow:inset 0 0 0 1.5px #c41414}\n  :host([data-th=paper]) .scn{border:0;border-radius:10px;color:#173f3d;background:#fff0d8;box-shadow:3px 4px 0 #ef7d5e,6px 8px 0 #f3c14d,0 14px 20px -8px rgba(0,0,0,.45)}\n  :host([data-th=paper]) .scn i{background:#f3c14d;box-shadow:none;border-radius:8px}\n  :host([data-th=night]) .scn{border-color:rgba(190,210,255,.45);color:#dfe8ff}:host([data-th=night]) .scn i{box-shadow:inset 0 0 0 1.5px rgba(190,210,255,.6)}\n  :host([data-th=morning]) .scn{color:#fff3dc;border-color:rgba(255,230,190,.6)}\n  :host([data-th=newyear]) .scn{border-color:rgba(255,211,106,.7);box-shadow:inset 0 1px 0 rgba(255,255,255,.2),0 0 18px -4px rgba(255,200,90,.6),0 10px 26px -10px rgba(0,0,0,.8)}\n  .scp{position:absolute;inset:0;z-index:70;display:flex;align-items:flex-end;justify-content:center;background:rgba(0,0,0,.5);opacity:0;visibility:hidden;transition:opacity .25s,visibility .25s}\n  .scp.on{opacity:1;visibility:visible}\n  .scp-in{width:100%;max-width:760px;padding:18px 0 calc(84px + env(safe-area-inset-bottom));border-radius:22px 22px 0 0;background:linear-gradient(180deg,#2a1d12,#1a120a);border:1px solid rgba(246,223,166,.25);border-bottom:0;\n          box-shadow:0 -20px 50px rgba(0,0,0,.6);transform:translateY(30px);transition:transform .3s cubic-bezier(.3,1.3,.5,1)}\n  .scp.on .scp-in{transform:none}\n  .scp-h{display:flex;align-items:center;justify-content:space-between;padding:0 20px 12px}\n  .scp-h b{font:700 17px/1.2 Prompt;color:#f6dfa6}.scp-h small{display:block;margin-top:3px;font:400 12.5px/1.3 Prompt;color:#bfae8e}\n  .scp-x{width:40px;height:40px;border-radius:50%;border:1px solid rgba(246,223,166,.35);background:rgba(0,0,0,.3);color:#f6dfa6;font:600 18px/1 Prompt;cursor:pointer}\n  .scp-l{display:flex;gap:12px;overflow-x:auto;padding:8px 20px 6px;scroll-padding-inline:20px;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none}\n  .scp-l::-webkit-scrollbar{display:none}\n  .sc-c{flex:none;width:132px;scroll-snap-align:start;padding:0;border:0;background:none;cursor:pointer;text-align:left;color:#f3e6cc}\n  .sc-c .tb{position:relative;display:block;width:132px;height:96px;border-radius:12px;overflow:hidden;box-shadow:0 0 0 1.5px rgba(246,223,166,.25),0 10px 20px -10px rgba(0,0,0,.8);transition:transform .2s,box-shadow .2s}\n  .sc-c:hover .tb,.sc-c:focus-visible .tb{transform:translateY(-3px)}\n  .sc-c:focus{outline:none}.sc-c:focus-visible .tb{box-shadow:0 0 0 2.5px #fff3d6,0 10px 24px -8px rgba(0,0,0,.8)}\n  .sc-c.cur .tb{box-shadow:0 0 0 2.5px #f6c76a,0 10px 24px -8px rgba(246,190,90,.6)}\n  .sc-c .tb::after{content:\"✓\";position:absolute;right:6px;top:6px;width:22px;height:22px;border-radius:50%;display:none;place-items:center;background:#f6c76a;color:#2a1a08;font:800 13px/1 Prompt}\n  .sc-c.cur .tb::after{display:grid}\n  .sc-c b{display:block;margin-top:8px;font:700 13.5px/1.2 Prompt}.sc-c small{display:block;margin-top:2px;font:400 11.5px/1.3 Prompt;color:#bfae8e}\n  @media (min-width:768px){.scp{align-items:center}.scp-in{padding-bottom:20px;border-radius:22px;border-bottom:1px solid rgba(246,223,166,.25)}.scp-l{flex-wrap:wrap;overflow:visible;justify-content:center}.sc-c,.sc-c .tb{width:160px}.sc-c .tb{height:112px}}\n  /* v20: กลุ่มฉาก (โฟลเดอร์) */\n  .t-grp{background:linear-gradient(160deg,#3a2716,#21160c)}\n  .t-grp span{position:absolute;width:62%;height:62%;border-radius:8px;overflow:hidden;box-shadow:0 0 0 1.5px rgba(246,223,166,.35),0 6px 12px rgba(0,0,0,.6)}\n  .t-grp span:nth-child(1){left:6%;top:24%;transform:rotate(-9deg)}.t-grp span:nth-child(2){left:20%;top:14%;transform:rotate(-2deg)}.t-grp span:nth-child(3){left:34%;top:20%;transform:rotate(7deg)}\n  .sc-c .cnt{position:absolute;left:6px;bottom:6px;padding:3px 7px;border-radius:99px;background:rgba(0,0,0,.65);color:#f6dfa6;font:700 10.5px/1 Prompt;z-index:2}\n  .sc-c .now{display:block;margin-top:3px;font:600 11px/1.2 Prompt;color:#f6c76a}\n  .scp-bk{display:none;width:40px;height:40px;margin-right:10px;border-radius:50%;border:1px solid rgba(246,223,166,.35);background:rgba(0,0,0,.3);color:#f6dfa6;font:600 20px/1 Prompt;cursor:pointer}\n  .scp.sub .scp-bk{display:grid;place-items:center}\n  .scp-h > div{display:flex;align-items:center}\n  .scp-l.in{animation:scin .28s cubic-bezier(.3,1.2,.5,1)}@keyframes scin{from{opacity:0;transform:translateX(24px)}}\n  .scp-l.out{animation:scout .28s cubic-bezier(.3,1.2,.5,1)}@keyframes scout{from{opacity:0;transform:translateX(-24px)}}\n  /* ภาพย่อแต่ละฉาก (วาดด้วยโค้ด) */\n  .t-auto{background:linear-gradient(115deg,#8a5d38 0 50%,#16203a 50%)}\n  .t-auto::before{content:\"🕐\";position:absolute;inset:0;display:grid;place-items:center;font-size:34px;filter:drop-shadow(0 3px 6px rgba(0,0,0,.5))}\n  .t-classic{background:radial-gradient(60% 70% at 30% 20%,rgba(255,206,130,.55),transparent 60%),repeating-linear-gradient(90deg,transparent 0 22px,rgba(0,0,0,.2) 22px 24px),linear-gradient(#5b3a22,#3b2414)}\n  .t-classic::before{content:\"\";position:absolute;left:38%;top:26%;width:30%;height:56%;background:#f5efe0;transform:rotate(-4deg);box-shadow:4px 8px 10px rgba(0,0,0,.5)}\n  .t-night{background:linear-gradient(160deg,rgba(150,180,255,.3),transparent 60%),linear-gradient(#26314d,#141a2b)}\n  .t-night::before{content:\"\";position:absolute;left:12%;top:12%;width:76%;height:76%;background:linear-gradient(90deg,transparent 48%,#0b1020 48% 52%,transparent 52%),linear-gradient(0deg,transparent 48%,#0b1020 48% 52%,transparent 52%),repeating-linear-gradient(98deg,transparent 0 9px,rgba(200,215,255,.35) 9px 10px),rgba(170,195,255,.16)}\n  .t-night::after{content:\"💧\";position:absolute;left:62%;top:20%;font-size:14px}\n  .t-morning{background:repeating-linear-gradient(-28deg,rgba(255,240,205,0) 0 8px,rgba(255,240,205,.5) 8px 18px),radial-gradient(80% 80% at 100% 0,rgba(255,236,190,.6),transparent 70%),linear-gradient(#8a5a34,#664024)}\n  .t-noir{background:linear-gradient(160deg,#77706a,#4a4540);filter:grayscale(1)}\n  .t-noir::before{content:\"\";position:absolute;inset:0;background:\n      linear-gradient(32deg,transparent 49.4%,#c41414 49.4% 50.6%,transparent 50.6%),\n      linear-gradient(-28deg,transparent 49.4%,#c41414 49.4% 50.6%,transparent 50.6%)}\n  .t-noir{filter:none;background:linear-gradient(160deg,#77706a,#4a4540)}\n  .t-noir i{position:absolute;width:30%;height:40%;background:#ecebe6;padding:4px 4px 10px;box-shadow:2px 5px 6px rgba(0,0,0,.5)}\n  .t-noir i::before{content:\"\";display:block;width:100%;height:100%;background:#555}\n  .t-noir i::after{content:\"\";position:absolute;left:50%;top:-4px;width:8px;height:8px;margin-left:-4px;border-radius:50%;background:#d11a1a}\n  .t-noir i:nth-child(1){left:8%;top:14%;transform:rotate(-6deg)}.t-noir i:nth-child(2){left:62%;top:10%;transform:rotate(5deg)}.t-noir i:nth-child(3){left:36%;top:50%;width:28%;height:44%;background:#fff;transform:rotate(-2deg)}\n  .t-noir i:nth-child(3)::before{background:repeating-linear-gradient(180deg,#fff 0 5px,#999 5px 7px)}\n  .t-paper{background:linear-gradient(#24605c,#173f3d)}\n  .t-paper::before,.t-paper::after{content:\"\";position:absolute;left:-10%;right:-10%;height:34%;border-radius:0 0 50% 50%/0 0 100% 100%}\n  .t-paper::before{top:-6%;background:#f3c14d;box-shadow:0 8px 0 -2px #ef7d5e,0 4px 10px rgba(0,0,0,.4)}\n  .t-paper::after{bottom:-14%;border-radius:50% 50% 0 0/100% 100% 0 0;background:#ef7d5e;box-shadow:0 -7px 0 -1px #fff0d8,0 -4px 10px rgba(0,0,0,.4)}\n  .t-newyear{background:radial-gradient(70% 50% at 50% 0,rgba(255,200,110,.3),transparent 70%),linear-gradient(#4a2e1a,#2a190c)}\n  .t-newyear::before{content:\"\";position:absolute;left:0;right:0;top:14%;height:20px;background:radial-gradient(circle,#ffd36a 0 3px,transparent 4px) 0 0/18px 20px,radial-gradient(circle,#ff6b6b 0 3px,transparent 4px) 9px 6px/18px 20px;filter:drop-shadow(0 0 4px rgba(255,200,90,.9))}\n  .t-newyear::after{content:\"✨\";position:absolute;left:60%;top:46%;font-size:20px}\n  .t-random{background:conic-gradient(from 30deg,#5b3a22,#26314d,#4a4540,#24605c,#8a5a34,#5b3a22)}\n  .t-random::before{content:\"🎲\";position:absolute;inset:0;display:grid;place-items:center;font-size:34px;filter:drop-shadow(0 3px 6px rgba(0,0,0,.5))}\n  /* ม่านเปลี่ยนฉาก (เล่นก่อนโหลดหน้าใหม่) */\n  .scv{position:absolute;inset:0;z-index:90;pointer-events:none;display:none}\n  .scv.on{display:block;pointer-events:auto}\n  .scv-noir{overflow:hidden}\n  .scv-noir{background:transparent}.scv-noir i{position:absolute;left:0;right:0;height:calc(10% + 1px);background:linear-gradient(180deg,#2b2620,#1a1713 70%,#0d0b09);box-shadow:0 2px 3px rgba(0,0,0,.6);transform:scaleY(0);transform-origin:50% 0;animation:scvbl .34s cubic-bezier(.5,0,.3,1) forwards}.scv-noir b{position:absolute;right:26px;top:0;width:2px;height:62%;background:#5a5048;transform:scaleY(0);transform-origin:50% 0;animation:scvbl .5s .1s ease-out forwards}.scv-noir u{position:absolute;left:28px;right:20px;top:40%;font:400 14px/1.8 \"Courier New\",ui-monospace,monospace;color:#d8d2c4;text-decoration:none;opacity:0;animation:scvd .3s .55s forwards;white-space:pre}\n  @keyframes scvir{to{width:0;height:0}}\n  .scv-noir::after{content:none}\n  @keyframes scvb{30%{opacity:1}100%{opacity:0;transform:scale(1.8)}}\n  .scv-paper i{position:absolute;left:0;right:0;height:51%;background:#fff0d8;box-shadow:0 0 0 6px #ef7d5e,0 0 0 12px #f3c14d,0 20px 40px rgba(0,0,0,.5)}\n  .scv-paper i:first-child{top:0;transform-origin:50% 0;animation:scvpt .55s cubic-bezier(.5,0,.3,1.2) forwards}\n  .scv-paper i:last-child{bottom:0;transform-origin:50% 100%;animation:scvpb .55s .12s cubic-bezier(.5,0,.3,1.2) both}\n  @keyframes scvpt{from{transform:perspective(600px) rotateX(-95deg)}to{transform:none}}@keyframes scvpb{from{transform:perspective(600px) rotateX(95deg)}to{transform:none}}\n  .scv-night{background:repeating-linear-gradient(100deg,transparent 0 18px,rgba(190,210,255,.5) 18px 20px),#0d1426;background-size:100% 100%,100% 100%;opacity:0;animation:scvn .7s ease-in forwards}\n  @keyframes scvn{0%{opacity:.35;background-position:0 -200px,0 0}100%{opacity:1;background-position:0 200px,0 0}}\n  .scv-morning i{position:absolute;left:0;right:0;height:calc(100% / 12 + 1px);background:linear-gradient(#5a3a1e,#3a2410);transform:scaleY(0);animation:scvbl .45s cubic-bezier(.5,0,.3,1) forwards}\n  @keyframes scvbl{to{transform:scaleY(1)}}\n  .scv-newyear{background:radial-gradient(circle,#fffaf0 0 20%,rgba(255,220,140,.9) 35%,rgba(255,180,80,0) 60%);opacity:0;animation:scvf .6s ease-out forwards}\n  @keyframes scvf{0%{opacity:0;transform:scale(.2)}60%{opacity:1}100%{opacity:1;transform:scale(4)}}\n  .scv-classic{background:radial-gradient(60% 50% at 40% 30%,rgba(255,200,120,.35),#0a0604 70%);opacity:0;animation:scvc .65s steps(1) forwards}\n  @keyframes scvc{0%{opacity:0}25%{opacity:.6}35%{opacity:.1}50%{opacity:.9}60%{opacity:.4}75%,100%{opacity:1;background:#0a0604}}\n  .scv-dark{background:#0a0806;opacity:0;animation:scvd .5s ease-in forwards}@keyframes scvd{to{opacity:1}}\n  @media (prefers-reduced-motion:reduce){.scv *,.scv{animation-duration:.01s !important}}\n  /* v16: ธีมหน้าปก — เลเยอร์ของธีม (จางหายตอนกล้องดิ่งลงสัญญา) */\n  .thm{position:absolute;inset:0;z-index:15;pointer-events:none;overflow:hidden;opacity:var(--th,1);transition:opacity .5s}\n  .thm-end{position:absolute;inset:0;z-index:17;pointer-events:none;overflow:hidden;opacity:var(--dw,0)}\n  .thm-fx{position:absolute;pointer-events:none}\n  .thm.in{animation:thin .9s ease-out both}@keyframes thin{from{opacity:0}}\n  @media (prefers-reduced-motion:reduce){.thm *,.thm *::before,.thm *::after{animation:none !important}}\n";
  CSS += "\n  /* v10 (14 \u0e1e.\u0e22.): \u0e2b\u0e31\u0e27\u0e02\u0e49\u0e2d\u0e2d\u0e48\u0e32\u0e19\u0e07\u0e48\u0e32\u0e22\u0e02\u0e36\u0e49\u0e19 \u2014 (1) \u0e02\u0e2d\u0e1a\u0e08\u0e2d\u0e21\u0e37\u0e14\u0e41\u0e1a\u0e1a\u0e2b\u0e19\u0e31\u0e07 (2) \u0e40\u0e07\u0e32\u0e21\u0e37\u0e14\u0e2b\u0e25\u0e31\u0e07\u0e2b\u0e31\u0e27\u0e02\u0e49\u0e2d (3) \u0e17\u0e2d\u0e07\u0e1b\u0e31\u0e4a\u0e21\u0e19\u0e39\u0e19 (5) \u0e41\u0e2a\u0e07\u0e42\u0e04\u0e21\u0e44\u0e1f\u0e25\u0e07\u0e44\u0e1b\u0e17\u0e35\u0e48\u0e01\u0e23\u0e30\u0e14\u0e32\u0e29 */\n  .vig{background:radial-gradient(120% 90% at 50% 62%,transparent 34%,rgba(10,6,3,.5) 68%,rgba(5,3,1,.86) 100%)}\n  .scrim{position:absolute;left:0;right:0;top:0;height:min(78vh,760px);z-index:19;pointer-events:none;opacity:var(--o1,1);\n    background:radial-gradient(66% 40% at 50% 46%,rgba(16,9,4,.74),rgba(16,9,4,.4) 52%,transparent 78%),\n               linear-gradient(180deg,rgba(10,6,3,.5) 0%,rgba(14,8,4,.38) 34%,rgba(16,9,4,.2) 62%,transparent 100%)}\n  .ttl{filter:blur(var(--tb,0px)) drop-shadow(0 1px 0 #6b4518) drop-shadow(0 2px 0 #3d250b) drop-shadow(0 3px 0 #24160a) drop-shadow(0 12px 16px rgba(0,0,0,.8)) drop-shadow(0 0 34px rgba(0,0,0,.55))}\n  .ttl span{background:linear-gradient(180deg,#fffbf0 8%,#fde7b0 38%,#f0c068 62%,#c98a2e 100%);-webkit-background-clip:text;background-clip:text}\n  .ttl small{color:#f7e2b4;text-shadow:0 1px 2px rgba(0,0,0,.9),0 0 14px rgba(0,0,0,.8)}\n  .hint{text-shadow:0 1px 3px rgba(0,0,0,.9)}\n  .pool{background:radial-gradient(circle at 50% 50%,rgba(255,214,150,.34),rgba(255,180,90,.13) 28%,transparent 55%)}\n";
  CSS += "\n  /* v11: \u0e40\u0e07\u0e32\u0e43\u0e1a\u0e44\u0e21\u0e49 (\u0e15\u0e49\u0e19\u0e44\u0e21\u0e49\u0e2d\u0e22\u0e39\u0e48\u0e19\u0e2d\u0e01\u0e08\u0e2d) \u2014 \u0e40\u0e1a\u0e25\u0e2d + \u0e44\u0e2b\u0e27\u0e0a\u0e49\u0e32 \u0e46 \u0e40\u0e2b\u0e21\u0e37\u0e2d\u0e19\u0e25\u0e21\u0e1e\u0e31\u0e14 */\n  .leafsh{pointer-events:none;mix-blend-mode:multiply;opacity:.6}\n  .leafsh svg{display:block;width:100%;height:auto;opacity:.58;filter:blur(4px);transform-origin:100% 0;animation:vchLeaf 9s ease-in-out infinite alternate}\n  @keyframes vchLeaf{0%{transform:rotate(-1.6deg) translate(0,0)}100%{transform:rotate(2.2deg) translate(-6px,4px)}}\n  @media (prefers-reduced-motion:reduce){.leafsh svg{animation:none}}\n";
  CSS += "\n  /* v15 ปุ่มเสียงใหม่: บอกสถานะ เปิด/ปิดเสียง + ดนตรี+เสียงประกอบ · ♪ แทนโล่ · คลื่นเสียงนิ่งตอนปิด · วงแหวนชวนกด 3 ครั้ง · เล็กลง */ .snd{gap:8px;padding:4px 12px 4px 4px;bottom:calc(18px + var(--vh-nav,0px) + env(safe-area-inset-bottom))} .snd.on{padding-right:12px} .snd .vw{width:26px;height:26px} .snd .vin i{width:11px;height:11px;margin:-5.5px} .snd .vin i svg{width:8px;height:8px} .snd .vin i::after{display:none} .snd .arm{height:17px;right:-4px;top:-3px} .snd .eq{height:13px;gap:2px} .snd .eq i{width:2.5px} .snd .eq i:nth-child(1){transform:scaleY(.35)} .snd .eq i:nth-child(2){transform:scaleY(.7)} .snd .eq i:nth-child(3){transform:scaleY(1)} .snd .eq i:nth-child(4){transform:scaleY(.55)} .snd .eq i:nth-child(5){transform:scaleY(.3)} .snd:not(.on) .eq i{opacity:.45} .snd .lb{display:flex;flex-direction:column;gap:2px;line-height:1;text-align:left} .snd .t1{display:flex;align-items:center;gap:4px;font:700 12px/1 Prompt;color:#f6dfa6;white-space:nowrap} .snd .t2{font:500 9.5px/1 Prompt;color:rgba(246,223,166,.62);white-space:nowrap} .snd .spk{width:13px;height:13px;flex:none} .snd .spk .w{display:none} .snd.on .spk .w{display:inline} .snd.on .spk .x{display:none} .snd:not(.on):not(.seen)::before{animation:sndr 2.2s ease-out 1.2s 3} @media (prefers-reduced-motion:reduce){.snd::before,.snd::after{animation:none !important}} /* v16 ปุ่มเสียง: โลโก้ V กลางแผ่นเสียง · ชื่อเพลง Desk Lamp Lo-fi · ผู้จัดทำ Vellum Check · 😴 หยุด / 🎧 เล่น (โยกตามจังหวะ) */ .snd .vw{width:30px;height:30px} .snd .vin i{width:16px;height:16px;margin:-8px;background:radial-gradient(circle at 40% 35%,#3a2710,#1a1006 70%);box-shadow:0 0 0 1px rgba(227,189,98,.55)} .snd .vin i svg{width:11px;height:11px} .snd .t1{gap:5px;font:700 12px/1.05 Prompt;letter-spacing:.01em} .snd .em{font-size:13px;line-height:1;display:inline-block;transform-origin:50% 80%} .snd.on .em{animation:sndBob .9s ease-in-out infinite alternate} @keyframes sndBob{from{transform:rotate(-10deg) translateY(0)}to{transform:rotate(10deg) translateY(-1px)}} .snd .t2{font:500 9.5px/1.1 Prompt;letter-spacing:.02em} .snd .t2x{color:rgba(246,223,166,.5)} .snd.on .t2x{color:#9fe0b0} @media (prefers-reduced-motion:reduce){.snd.on .em{animation:none}} .snd .eq{display:none} /* v14 การ์ดผลตรวจห่างกันขึ้น */ .row .card{top:calc((34px - var(--chh,50px)) / 2);bottom:calc((34px - var(--chh,50px)) / 2)} /* v13 (18 พ.ย.) ลื่นขึ้น: ตัวอักษรหมึกล่องหนไม่ต้องแยกเลเยอร์ทีละตัว (เดิม ~150 เลเยอร์) */ .uvt .ch{will-change:auto} canvas.dust{width:100%;height:100%} .ttl,.ttx,.scrim{will-change:transform,opacity}";
  CSS += "\n  /* v12 (คอม): หัวข้ออยู่ช่วงบนเหนือกระดาษ ขนาดเล็กลง · บรรทัดรอง + ปุ่มอยู่ใต้กระดาษ */\n  .ttx{display:none}\n  @media (min-width:900px){.hx .ttl{top:calc(var(--art-head,56px) + 3vh)}.hx .ttl small{margin-bottom:12px}.hx .ttl .l1{font-size:min(92px,8.4vh);line-height:1.06}.hx .ttl .l2{font-size:min(118px,10.6vh);line-height:1.04}.hx .scrim{height:min(50vh,520px)}\n  .hx .ttx{display:flex;flex-direction:column;align-items:center;gap:14px;position:absolute;left:0;right:0;bottom:calc(64px + 5vh);z-index:20;pointer-events:none;opacity:var(--o1,1);transform:translateY(var(--ty,0px))}\n  .hx .ttx p{margin:0;font:500 clamp(15px,1.9vh,19px)/1.5 Prompt,sans-serif;color:#f1e4c4;letter-spacing:.01em;text-shadow:0 1px 2px rgba(0,0,0,.9),0 0 18px rgba(0,0,0,.75)}\n  .hx .ttx .cta{pointer-events:auto;display:inline-flex;align-items:center;gap:8px;padding:13px 26px;border-radius:999px;text-decoration:none;font:700 15px/1 Prompt,sans-serif;color:#2e1c08;background:linear-gradient(180deg,#f3dfa6,#d9b066 55%,#b8893e);box-shadow:inset 0 1px 0 rgba(255,250,230,.7),0 0 0 1px rgba(60,35,8,.5),0 8px 22px rgba(0,0,0,.5);transition:transform .2s,box-shadow .2s}\n  .hx .ttx .cta:hover{transform:translateY(-2px);box-shadow:inset 0 1px 0 rgba(255,250,230,.7),0 0 0 1px rgba(60,35,8,.5),0 12px 28px rgba(0,0,0,.55)}\n  .hx .hint{bottom:18px}}\n  @media (min-width:900px) and (max-height:780px){.hx .ttl{top:calc(var(--art-head,56px) + 1vh)}.hx .ttl small{margin-bottom:6px;font-size:10.5px}.hx .ttl .l1{font-size:7vh}.hx .ttl .l2{font-size:8.8vh}.hx .L.cw,.hx .L.obj[data-w=\"min(50vw,270px)\"]{top:calc(50% + 2.5vh)}.hx .ttx{bottom:18px;gap:8px}.hx .ttx p{font-size:14px}.hx .ttx .cta{padding:10px 22px;font-size:14px}.hx .hint{display:none}}\n";
  /* v23 ลื่นขึ้นตอนกล้องซูม: หัวข้อแยกเลเยอร์ · เงาของบนโต๊ะค่อย ๆ หายตอนกล้องดิ่ง (เงา drop-shadow ต้องวาดใหม่ทุกเฟรมเมื่อของขยาย) */
  CSS += "\n.ttl{will-change:transform,opacity;transition:filter .25s linear}\n.ttl.tq{filter:blur(var(--tb,0px)) !important}\n.L.obj{transition:filter .35s ease-out}\n.vc-dive .L.obj{filter:none !important}\n";
  var HTML = "<section class=\"hx\" id=\"hx\">\n<div class=\"stage\" id=\"st\">\n<div class=\"prog\" id=\"prog\"><i></i></div>\n<button type=\"button\" class=\"snd\" id=\"snd\" aria-pressed=\"false\" aria-label=\"เปิดเสียงประกอบ\"><span class=\"vw\"><span class=\"vin\"><i><svg viewBox=\"0 0 40 46\" aria-hidden=\"true\"><path d=\"M4 7H15V9.4L12.6 10L20.4 31L27.6 10L25 9.4V7H36V9.4L33.4 10L22 40H18.4L6.4 10L4 9.4Z\" fill=\"#e3bd62\" stroke=\"#5a3606\" stroke-width=\".8\"/><path d=\"M11 44.4Q20 41.6 29 44.4\" stroke=\"#e3bd62\" stroke-width=\"2\" fill=\"none\" stroke-linecap=\"round\"/></svg></i></span><span class=\"arm\"></span></span><span class=\"eq\" aria-hidden=\"true\"><i></i><i></i><i></i><i></i><i></i></span><span class=\"lb\"><b class=\"t1\"><span class=\"em\" aria-hidden=\"true\">😴</span><span class=\"t1x\">Desk Lamp Lo-fi</span></b><small class=\"t2\">Vellum Check<span class=\"t2x\"> · แตะเพื่อฟัง</span></small></span></button>\n<div class=\"stip\" id=\"stip\" role=\"status\">🎧 ฟังพร้อมเสียงดีกว่านะ</div>\n<button type=\"button\" class=\"scn\" id=\"scn\" aria-haspopup=\"dialog\" aria-label=\"เปลี่ยนฉากหน้าปก\"><i id=\"scni\" aria-hidden=\"true\">🎬</i><span>เปลี่ยนฉาก</span></button>\n<div class=\"scp\" id=\"scp\" role=\"dialog\" aria-modal=\"true\" aria-labelledby=\"scpt\"><div class=\"scp-in\"><div class=\"scp-h\"><div><button type=\"button\" class=\"scp-bk\" id=\"scpb\" aria-label=\"กลับ\">‹</button><span><b id=\"scpt\">เลือกฉากหน้าปก</b><small id=\"scps\">เลือกแล้วเว็บจะจำไว้ให้</small></span></div><button type=\"button\" class=\"scp-x\" id=\"scpx\" aria-label=\"ปิด\">✕</button></div><div class=\"scp-l\" id=\"scpl\"></div></div></div>\n<div class=\"scv\" id=\"scv\" aria-hidden=\"true\"></div>\n<button type=\"button\" class=\"skip off\" id=\"skip\">ข้ามไปตรวจเลย ↓</button>\n\n  <div class=\"cam\" id=\"cam\">\n  <div class=\"L desk\" data-k=\".35\"><svg class=\"grain\" aria-hidden=\"true\"><defs><pattern id=\"wg\" width=\"420\" height=\"160\" patternUnits=\"userSpaceOnUse\">\n      <path d=\"M0 20 C80 14 140 30 220 22 S360 12 420 20\" stroke=\"rgba(30,15,5,.28)\" stroke-width=\"2\" fill=\"none\"/>\n      <path d=\"M0 52 C60 46 150 62 230 54 S350 44 420 52\" stroke=\"rgba(255,220,180,.06)\" stroke-width=\"3\" fill=\"none\"/>\n      <path d=\"M0 86 C90 80 160 98 250 88 S370 78 420 86\" stroke=\"rgba(30,15,5,.22)\" stroke-width=\"1.6\" fill=\"none\"/>\n      <ellipse cx=\"300\" cy=\"120\" rx=\"26\" ry=\"7\" fill=\"none\" stroke=\"rgba(30,15,5,.3)\" stroke-width=\"2\"/><ellipse cx=\"300\" cy=\"120\" rx=\"14\" ry=\"3.5\" fill=\"none\" stroke=\"rgba(30,15,5,.25)\" stroke-width=\"1.5\"/>\n      <path d=\"M0 132 C100 126 200 112 274 118 M326 120 C360 124 400 136 420 132\" stroke=\"rgba(30,15,5,.22)\" stroke-width=\"1.6\" fill=\"none\"/></pattern></defs><rect width=\"100%\" height=\"100%\" fill=\"url(#wg)\"/></svg></div>\n  <div class=\"L pool\" id=\"pool\" data-k=\".5\" data-x=\"-.1\" data-y=\".06\"></div>\n\n  <!-- กองกระดาษใต้สัญญา -->\n  <div class=\"L obj\" data-k=\".9\" data-x=\".04\" data-y=\".03\" data-w=\"min(50vw,270px)\" data-r=\"7\" style=\"z-index:3\">\n    <svg viewBox=\"0 0 100 135\" preserveAspectRatio=\"none\"><rect width=\"100\" height=\"135\" rx=\"1.5\" fill=\"#e6dcc5\"/><path d=\"M8 14h60M8 22h80M8 30h72M8 38h80M8 46h50\" stroke=\"#cfc3a8\" stroke-width=\"1.6\"/></svg></div>\n  <div class=\"L obj\" data-k=\".95\" data-x=\"-.03\" data-y=\".02\" data-w=\"min(50vw,270px)\" data-r=\"-5\" style=\"z-index:4\">\n    <svg viewBox=\"0 0 100 135\" preserveAspectRatio=\"none\"><rect width=\"100\" height=\"135\" rx=\"1.5\" fill=\"#efe6d2\"/><path d=\"M8 14h70M8 22h80M8 30h64M8 38h80\" stroke=\"#d6cbb2\" stroke-width=\"1.6\"/></svg></div>\n\n  <!-- โคมไฟทนาย (banker's lamp) มองจากด้านบน: โป๊ะแก้วเขียว + ทองเหลือง -->\n  <div class=\"L obj near\" data-k=\"2.2\" data-x=\"-.3\" data-y=\"-.33\" data-w=\"70vmin\" style=\"z-index:12\">\n    <svg viewBox=\"0 0 240 200\"><defs>\n      <linearGradient id=\"bkG\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#05190f\"/><stop offset=\".16\" stop-color=\"#0f4a31\"/><stop offset=\".36\" stop-color=\"#23805a\"/><stop offset=\".44\" stop-color=\"#bff3d6\"/><stop offset=\".5\" stop-color=\"#3e9e74\"/><stop offset=\".74\" stop-color=\"#11482f\"/><stop offset=\"1\" stop-color=\"#041a10\"/></linearGradient>\n      <linearGradient id=\"bkB\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#6b4a16\"/><stop offset=\".35\" stop-color=\"#f6d98a\"/><stop offset=\".55\" stop-color=\"#c8962f\"/><stop offset=\"1\" stop-color=\"#5a3c10\"/></linearGradient>\n      <radialGradient id=\"bkR\" cx=\".38\" cy=\".32\"><stop offset=\"0\" stop-color=\"#ffeeb5\"/><stop offset=\".35\" stop-color=\"#d9a640\"/><stop offset=\".8\" stop-color=\"#8a5f1c\"/><stop offset=\"1\" stop-color=\"#4a3009\"/></radialGradient>\n      <radialGradient id=\"bkL\"><stop offset=\"0\" stop-color=\"#fff3cf\"/><stop offset=\".35\" stop-color=\"#ffd27a\" stop-opacity=\".7\"/><stop offset=\"1\" stop-color=\"#ffb347\" stop-opacity=\"0\"/></radialGradient>\n      <linearGradient id=\"bkS\" x1=\"0\" x2=\"1\"><stop offset=\"0\" stop-color=\"#fff\" stop-opacity=\"0\"/><stop offset=\".5\" stop-color=\"#fff\" stop-opacity=\".5\"/><stop offset=\"1\" stop-color=\"#fff\" stop-opacity=\"0\"/></linearGradient></defs>\n      <ellipse class=\"bulb\" cx=\"150\" cy=\"165\" rx=\"105\" ry=\"34\" transform=\"rotate(22 150 165)\" fill=\"url(#bkL)\"/>\n      <circle cx=\"58\" cy=\"54\" r=\"44\" fill=\"url(#bkR)\"/><circle cx=\"58\" cy=\"54\" r=\"44\" fill=\"none\" stroke=\"#3d2807\" stroke-width=\"2\"/>\n      <circle cx=\"58\" cy=\"54\" r=\"33\" fill=\"none\" stroke=\"#f3d27a\" stroke-width=\"1.6\" opacity=\".55\"/><circle cx=\"58\" cy=\"54\" r=\"27\" fill=\"none\" stroke=\"#5a3c10\" stroke-width=\"1.2\" opacity=\".6\"/>\n      <path d=\"M28 38a36 36 0 0 1 30-18\" stroke=\"#fff6d8\" stroke-width=\"4\" fill=\"none\" stroke-linecap=\"round\" opacity=\".55\"/>\n      <path d=\"M58 54 L118 104\" stroke=\"url(#bkB)\" stroke-width=\"11\" stroke-linecap=\"round\"/><circle cx=\"58\" cy=\"54\" r=\"9\" fill=\"url(#bkR)\" stroke=\"#4a3009\" stroke-width=\"1.5\"/>\n      <g transform=\"rotate(22 132 112)\">\n        <rect x=\"42\" y=\"84\" width=\"180\" height=\"58\" rx=\"9\" fill=\"url(#bkG)\"/>\n        <rect x=\"42\" y=\"84\" width=\"180\" height=\"58\" rx=\"9\" fill=\"none\" stroke=\"#031109\" stroke-width=\"1.5\"/>\n        <path d=\"M58 100h148\" stroke=\"url(#bkS)\" stroke-width=\"2\" opacity=\".6\"/><path d=\"M62 128h140\" stroke=\"#000\" stroke-width=\"2\" opacity=\".25\"/>\n        <rect x=\"42\" y=\"139\" width=\"180\" height=\"5\" rx=\"2.5\" fill=\"url(#bkB)\"/>\n        <rect x=\"34\" y=\"82\" width=\"12\" height=\"62\" rx=\"5\" fill=\"url(#bkB)\" stroke=\"#4a3009\" stroke-width=\"1\"/>\n        <rect x=\"218\" y=\"82\" width=\"12\" height=\"62\" rx=\"5\" fill=\"url(#bkB)\" stroke=\"#4a3009\" stroke-width=\"1\"/>\n        <circle cx=\"132\" cy=\"113\" r=\"6\" fill=\"url(#bkR)\" stroke=\"#4a3009\" stroke-width=\"1\"/>\n        <path d=\"M168 144 v9 M168 157 v4 M168 165 v4\" stroke=\"#d9a640\" stroke-width=\"2.4\" stroke-linecap=\"round\"/>\n        <path d=\"M164 172 h8 l-2 8 h-4z\" fill=\"url(#bkB)\" stroke=\"#4a3009\" stroke-width=\".8\"/>\n      </g></svg></div>\n  <!-- แก้วกาแฟ -->\n  <div class=\"L obj near\" data-k=\"1.6\" data-x=\".36\" data-y=\".33\" data-w=\"34vmin\" style=\"z-index:12\">\n    <svg viewBox=\"0 0 200 200\"><defs><radialGradient id=\"cf\" cx=\".45\" cy=\".42\"><stop offset=\"0\" stop-color=\"#7a4a24\"/><stop offset=\".7\" stop-color=\"#4a2a12\"/><stop offset=\"1\" stop-color=\"#2e190a\"/></radialGradient>\n      <radialGradient id=\"sc\" cx=\".4\" cy=\".35\"><stop offset=\"0\" stop-color=\"#ffffff\"/><stop offset=\"1\" stop-color=\"#d8d1c4\"/></radialGradient></defs>\n      <circle cx=\"100\" cy=\"100\" r=\"94\" fill=\"url(#sc)\"/><circle cx=\"100\" cy=\"100\" r=\"80\" fill=\"none\" stroke=\"#c9c1b3\" stroke-width=\"2\"/>\n      <rect x=\"148\" y=\"86\" width=\"50\" height=\"28\" rx=\"14\" fill=\"#f2ede4\" stroke=\"#d3cbbd\" stroke-width=\"2\"/><circle cx=\"100\" cy=\"100\" r=\"64\" fill=\"#fbf8f2\" stroke=\"#ddd5c7\" stroke-width=\"2\"/>\n      <circle cx=\"100\" cy=\"100\" r=\"54\" fill=\"url(#cf)\"/><circle cx=\"100\" cy=\"100\" r=\"54\" fill=\"none\" stroke=\"#c99a62\" stroke-width=\"4\" opacity=\".55\"/>\n      <path d=\"M84 104c-8-14 6-28 18-22 12 6 20-4 14-14\" stroke=\"#e8c28e\" stroke-width=\"5\" fill=\"none\" stroke-linecap=\"round\" opacity=\".75\"/>\n      <ellipse cx=\"80\" cy=\"80\" rx=\"12\" ry=\"6\" fill=\"#fff\" opacity=\".25\" transform=\"rotate(-35 80 80)\"/>\n      <g class=\"steam\" fill=\"none\" stroke=\"rgba(255,255,255,.55)\" stroke-width=\"7\" stroke-linecap=\"round\"><path d=\"M88 96c-10-14 10-22 0-38\"/><path d=\"M110 98c-10-16 12-24 2-44\"/></g></svg></div>\n  <!-- แว่นตา -->\n  <div class=\"L obj near\" data-k=\"1.35\" data-x=\"-.36\" data-y=\".34\" data-w=\"40vmin\" data-r=\"-18\" style=\"z-index:12\">\n    <svg viewBox=\"0 0 220 90\"><defs><linearGradient id=\"gl\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop offset=\"0\" stop-color=\"rgba(200,230,255,.38)\"/><stop offset=\".5\" stop-color=\"rgba(120,160,200,.12)\"/><stop offset=\"1\" stop-color=\"rgba(255,220,170,.28)\"/></linearGradient></defs>\n      <g fill=\"url(#gl)\" stroke=\"#161616\" stroke-width=\"7\"><ellipse cx=\"55\" cy=\"48\" rx=\"44\" ry=\"34\"/><ellipse cx=\"165\" cy=\"48\" rx=\"44\" ry=\"34\"/></g>\n      <path d=\"M99 40c6-8 16-8 22 0\" stroke=\"#161616\" stroke-width=\"7\" fill=\"none\"/><path d=\"M12 36 0 4M208 36l12-32\" stroke=\"#161616\" stroke-width=\"6\" stroke-linecap=\"round\"/>\n      <path d=\"M26 34c8-8 22-12 32-10M136 34c8-8 22-12 32-10\" stroke=\"#fff\" stroke-width=\"5\" opacity=\".6\" fill=\"none\" stroke-linecap=\"round\"/>\n      <path d=\"M70 70l14-14M180 70l14-14\" stroke=\"#fff\" stroke-width=\"3\" opacity=\".35\" stroke-linecap=\"round\"/></svg></div>\n  <!-- ปากกาหมึกซึม -->\n  <div class=\"L obj\" data-k=\"1.25\" data-x=\".43\" data-y=\"-.06\" data-w=\"52vmin\" data-r=\"-62\" style=\"z-index:12\">\n    <svg viewBox=\"0 0 260 30\"><defs><linearGradient id=\"pb\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#3a3a3a\"/><stop offset=\".35\" stop-color=\"#111\"/><stop offset=\"1\" stop-color=\"#050505\"/></linearGradient>\n      <linearGradient id=\"pg\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#ffe6a3\"/><stop offset=\".5\" stop-color=\"#d9a54a\"/><stop offset=\"1\" stop-color=\"#8a6420\"/></linearGradient></defs>\n      <rect x=\"0\" y=\"5\" width=\"150\" height=\"20\" rx=\"10\" fill=\"url(#pb)\"/><rect x=\"150\" y=\"6\" width=\"58\" height=\"18\" rx=\"8\" fill=\"url(#pb)\"/>\n      <rect x=\"146\" y=\"5\" width=\"8\" height=\"20\" fill=\"url(#pg)\"/><path d=\"M208 7 L258 15 L208 23Z\" fill=\"url(#pg)\"/><path d=\"M214 15h36\" stroke=\"#5a4210\" stroke-width=\"1.5\"/>\n      <rect x=\"20\" y=\"1\" width=\"80\" height=\"5\" rx=\"2.5\" fill=\"url(#pg)\"/><path d=\"M8 10h130\" stroke=\"#fff\" stroke-width=\"2.5\" opacity=\".28\" stroke-linecap=\"round\"/></svg></div>\n  <!-- ต้นไม้ (กลับมาตามคำขอ) -->\n  <div class=\"L obj near\" data-k=\"2.6\" data-x=\".46\" data-y=\"-.44\" data-w=\"52vmin\" style=\"z-index:13\">\n    <svg viewBox=\"0 0 200 200\"><defs><linearGradient id=\"lf\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#4f9a66\"/><stop offset=\"1\" stop-color=\"#215c3a\"/></linearGradient></defs>\n      <circle cx=\"100\" cy=\"100\" r=\"42\" fill=\"#b9643f\"/><circle cx=\"100\" cy=\"100\" r=\"35\" fill=\"#3a2a1f\"/>\n      <g id=\"lv\"><path d=\"M100 100 C78 70 82 20 100 -2 C118 20 122 70 100 100Z\" fill=\"url(#lf)\" stroke=\"#1d4a2f\" stroke-width=\"2\"/><path d=\"M100 96 V4\" stroke=\"#8fd1a3\" stroke-width=\"2\" opacity=\".6\"/>\n        <path d=\"M100 70 l-12-10M100 50 l-10-9M100 70 l12-10M100 50 l10-9M100 30 l-8-7M100 30 l8-7\" stroke=\"#8fd1a3\" stroke-width=\"1.5\" opacity=\".45\"/></g>\n      <use href=\"#lv\" transform=\"rotate(72 100 100)\"/><use href=\"#lv\" transform=\"rotate(144 100 100)\"/><use href=\"#lv\" transform=\"rotate(216 100 100)\"/><use href=\"#lv\" transform=\"rotate(288 100 100)\"/>\n      <g opacity=\".9\" transform=\"scale(.7) translate(43 43)\"><use href=\"#lv\" transform=\"rotate(36 100 100)\"/><use href=\"#lv\" transform=\"rotate(180 100 100)\"/><use href=\"#lv\" transform=\"rotate(252 100 100)\"/></g></svg></div>\n  <!-- เงาใบไม้พาดโต๊ะ (แทนต้นไม้) — ต้นไม้อยู่นอกจอ เห็นแค่เงา -->\n  <div class=\"L leafsh\" data-k=\"1.4\" data-x=\".3\" data-y=\"-.1\" data-w=\"100vmin\" style=\"z-index:14\" aria-hidden=\"true\">\n    <svg viewBox=\"0 0 300 300\"><g fill=\"#000\">\n      <path d=\"M300 0 C250 40 215 80 190 140 C175 180 168 220 160 300\" stroke=\"#000\" stroke-width=\"4\" fill=\"none\"/>\n      <path d=\"M262 34 C230 10 196 14 176 30 C204 46 236 50 262 34Z\"/>\n      <path d=\"M244 56 C246 20 270 0 296 -6 C292 24 274 48 244 56Z\"/>\n      <path d=\"M226 86 C190 70 160 80 142 100 C174 110 206 106 226 86Z\"/>\n      <path d=\"M214 104 C226 70 254 54 282 54 C270 84 246 102 214 104Z\"/>\n      <path d=\"M196 140 C160 132 130 148 116 172 C150 176 180 164 196 140Z\"/>\n      <path d=\"M190 158 C206 128 236 116 262 120 C246 148 220 162 190 158Z\"/>\n      <path d=\"M176 196 C146 196 120 216 110 240 C142 238 166 222 176 196Z\"/>\n      <path d=\"M172 214 C192 190 222 184 246 192 C226 216 200 224 172 214Z\"/>\n      <path d=\"M118 0 C70 30 50 80 62 128 C70 160 92 176 112 172 C92 150 96 120 116 102 C100 90 98 64 120 50 C108 36 110 16 130 8Z\" opacity=\".85\"/>\n    </g></svg></div>\n  <!-- โทรศัพท์ -->\n  <div class=\"L obj\" data-k=\"1.1\" data-x=\"-.44\" data-y=\".02\" data-w=\"24vmin\" data-r=\"12\" style=\"z-index:11\">\n    <svg viewBox=\"0 0 100 200\"><defs><linearGradient id=\"ps\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop offset=\"0\" stop-color=\"#18263d\"/><stop offset=\"1\" stop-color=\"#0b111c\"/></linearGradient></defs>\n      <rect x=\"2\" y=\"2\" width=\"96\" height=\"196\" rx=\"16\" fill=\"#0f0f12\" stroke=\"#3a3a42\" stroke-width=\"3\"/><rect x=\"9\" y=\"12\" width=\"82\" height=\"176\" rx=\"9\" fill=\"url(#ps)\"/>\n      <text x=\"50\" y=\"34\" text-anchor=\"middle\" font-family=\"Prompt\" font-size=\"13\" font-weight=\"600\" fill=\"#fff\" opacity=\".85\">22:41</text>\n      <rect x=\"15\" y=\"44\" width=\"70\" height=\"32\" rx=\"8\" fill=\"#06c755\"/><rect x=\"21\" y=\"52\" width=\"40\" height=\"5\" rx=\"2.5\" fill=\"#fff\"/><rect x=\"21\" y=\"61\" width=\"52\" height=\"4\" rx=\"2\" fill=\"#fff\" opacity=\".75\"/>\n      <rect x=\"15\" y=\"82\" width=\"70\" height=\"24\" rx=\"7\" fill=\"#25324a\"/><rect x=\"21\" y=\"90\" width=\"44\" height=\"4\" rx=\"2\" fill=\"#9fb3d1\"/>\n      <path d=\"M20 16 L80 40\" stroke=\"#fff\" stroke-width=\"10\" opacity=\".05\"/></svg></div>\n  <!-- ปากกาไฮไลต์ -->\n  <div class=\"L obj hlp\" data-k=\"1.3\" data-x=\"-.1\" data-y=\".27\" data-w=\"40vmin\" data-r=\"-14\" style=\"z-index:12\">\n    <svg viewBox=\"0 0 240 48\"><defs>\n<linearGradient id=\"hlB\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#fff59a\"/><stop offset=\".28\" stop-color=\"#ffe94a\"/><stop offset=\".7\" stop-color=\"#f2cc12\"/><stop offset=\"1\" stop-color=\"#b8920a\"/></linearGradient>\n<linearGradient id=\"hlC\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#5a5a5e\"/><stop offset=\".35\" stop-color=\"#2e2e32\"/><stop offset=\"1\" stop-color=\"#121214\"/></linearGradient>\n<linearGradient id=\"hlT\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"#ffd21a\"/><stop offset=\"1\" stop-color=\"#ffb000\"/></linearGradient></defs>\n<path d=\"M6 24c0-6 4-10 10-10h120v20H16c-6 0-10-4-10-10z\" fill=\"url(#hlB)\"/>\n<path d=\"M14 17.5h118\" stroke=\"#fffde0\" stroke-width=\"2.4\" stroke-linecap=\"round\" opacity=\".9\"/>\n<path d=\"M14 30.5h118\" stroke=\"#a88608\" stroke-width=\"1\" opacity=\".5\"/>\n<rect x=\"16\" y=\"20\" width=\"18\" height=\"8\" rx=\"4\" fill=\"#fff\" opacity=\".35\"/><rect x=\"18\" y=\"21.5\" width=\"12\" height=\"5\" rx=\"2.5\" fill=\"#ffe000\" opacity=\".9\"/><path d=\"M110 14v20M116 14v20\" stroke=\"#e05a12\" stroke-width=\"2.4\"/><rect x=\"40\" y=\"18.5\" width=\"64\" height=\"11\" rx=\"2\" fill=\"#fff8c8\" opacity=\".55\"/>\n<text x=\"72\" y=\"26.6\" text-anchor=\"middle\" font-family=\"Prompt,sans-serif\" font-size=\"7\" font-weight=\"800\" fill=\"#6b5304\" letter-spacing=\"1.6\">HIGHLIGHT</text>\n<path d=\"M136 12h58a6 6 0 0 1 6 6v12a6 6 0 0 1-6 6h-58z\" fill=\"url(#hlC)\"/>\n<path d=\"M140 16h52\" stroke=\"#8a8a90\" stroke-width=\"1.4\" stroke-linecap=\"round\" opacity=\".7\"/>\n<path d=\"M146 8h40a3 3 0 0 1 3 3v3h-46v-3a3 3 0 0 1 3-3z\" fill=\"#3a3a3e\"/><path d=\"M150 10h34\" stroke=\"#9a9aa0\" stroke-width=\"1.2\" stroke-linecap=\"round\"/>\n<rect x=\"134\" y=\"12\" width=\"5\" height=\"24\" fill=\"#ffe94a\"/><rect x=\"134\" y=\"12\" width=\"5\" height=\"24\" fill=\"#000\" opacity=\".15\"/>\n<path d=\"M200 15h12l18 6v6l-18 6h-12z\" fill=\"url(#hlC)\"/>\n<path d=\"M226 20l10 2v4l-10 2z\" fill=\"url(#hlT)\"/><path d=\"M236 22v4\" stroke=\"#fff3a0\" stroke-width=\"1.2\" stroke-linecap=\"round\"/><circle cx=\"236\" cy=\"24\" r=\"5\" fill=\"#ffe94a\" opacity=\".25\"/>\n<path d=\"M212 19l14 3\" stroke=\"#77777c\" stroke-width=\"1\" opacity=\".7\"/>\n</svg></div>\n  <!-- ตรายางกับแป้นหมึก -->\n  <div class=\"L obj\" data-k=\"1.2\" data-x=\".12\" data-y=\".3\" data-w=\"22vmin\" data-r=\"10\" style=\"z-index:12\">\n    <svg viewBox=\"0 0 120 110\"><defs><radialGradient id=\"stW\" cx=\".4\" cy=\".35\"><stop offset=\"0\" stop-color=\"#a1683c\"/><stop offset=\"1\" stop-color=\"#5e3a1e\"/></radialGradient></defs>\n    <rect x=\"8\" y=\"58\" width=\"104\" height=\"46\" rx=\"8\" fill=\"#2a1f18\"/><rect x=\"14\" y=\"64\" width=\"92\" height=\"34\" rx=\"5\" fill=\"#8f1d22\"/><rect x=\"14\" y=\"64\" width=\"92\" height=\"34\" rx=\"5\" fill=\"none\" stroke=\"#c23a40\" stroke-width=\"1.5\" opacity=\".6\"/>\n    <rect x=\"34\" y=\"40\" width=\"52\" height=\"16\" rx=\"3\" fill=\"#3a2a1e\"/><rect x=\"38\" y=\"52\" width=\"44\" height=\"6\" rx=\"1.5\" fill=\"#b3161a\"/>\n    <path d=\"M60 8c-11 0-16 8-14 18l3 14h22l3-14c2-10-3-18-14-18z\" fill=\"url(#stW)\"/><ellipse cx=\"55\" cy=\"16\" rx=\"4\" ry=\"6\" fill=\"#fff\" opacity=\".22\"/></svg></div>\n  <!-- คลิปหนีบกระดาษกระจาย -->\n  <div class=\"L obj\" data-k=\"1.05\" data-x=\"-.2\" data-y=\".17\" data-w=\"6vmin\" data-r=\"38\" style=\"z-index:5\">\n    <svg viewBox=\"0 0 30 72\"><defs><linearGradient id=\"pcS\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop offset=\"0\" stop-color=\"#8d9198\"/><stop offset=\".45\" stop-color=\"#f4f6fa\"/><stop offset=\".55\" stop-color=\"#c3c7ce\"/><stop offset=\"1\" stop-color=\"#8d9198\"/></linearGradient></defs>\n<path d=\"M11 60V16a6.5 6.5 0 0 1 13 0v40a9.5 9.5 0 0 1-19 0V22\" fill=\"none\" stroke=\"rgba(0,0,0,.35)\" stroke-width=\"3.6\" stroke-linecap=\"round\" transform=\"translate(1.6 2)\"/>\n<path d=\"M11 60V16a6.5 6.5 0 0 1 13 0v40a9.5 9.5 0 0 1-19 0V22\" fill=\"none\" stroke=\"url(#pcS)\" stroke-width=\"3.4\" stroke-linecap=\"round\"/>\n<path d=\"M11 60V16a6.5 6.5 0 0 1 13 0v40a9.5 9.5 0 0 1-19 0V22\" fill=\"none\" stroke=\"#fff\" stroke-width=\".9\" stroke-linecap=\"round\" opacity=\".7\" transform=\"translate(-.6 -.6)\"/><path d=\"M17.5 7.5v3M16 9h3\" stroke=\"#fff\" stroke-width=\".9\" stroke-linecap=\"round\"/><circle cx=\"17.5\" cy=\"9\" r=\"1.2\" fill=\"#fff\"/></svg></div>\n  <div class=\"L obj\" data-k=\"1.05\" data-x=\".25\" data-y=\"-.2\" data-w=\"5.5vmin\" data-r=\"-52\" style=\"z-index:5\">\n    <svg viewBox=\"0 0 30 72\"><defs><linearGradient id=\"pcG\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop offset=\"0\" stop-color=\"#9c7424\"/><stop offset=\".45\" stop-color=\"#fff0b8\"/><stop offset=\".55\" stop-color=\"#d9b14e\"/><stop offset=\"1\" stop-color=\"#9c7424\"/></linearGradient></defs>\n<path d=\"M11 60V16a6.5 6.5 0 0 1 13 0v40a9.5 9.5 0 0 1-19 0V22\" fill=\"none\" stroke=\"rgba(0,0,0,.35)\" stroke-width=\"3.6\" stroke-linecap=\"round\" transform=\"translate(1.6 2)\"/>\n<path d=\"M11 60V16a6.5 6.5 0 0 1 13 0v40a9.5 9.5 0 0 1-19 0V22\" fill=\"none\" stroke=\"url(#pcG)\" stroke-width=\"3.4\" stroke-linecap=\"round\"/>\n<path d=\"M11 60V16a6.5 6.5 0 0 1 13 0v40a9.5 9.5 0 0 1-19 0V22\" fill=\"none\" stroke=\"#fff\" stroke-width=\".9\" stroke-linecap=\"round\" opacity=\".7\" transform=\"translate(-.6 -.6)\"/><path d=\"M17.5 7.5v3M16 9h3\" stroke=\"#fff\" stroke-width=\".9\" stroke-linecap=\"round\"/><circle cx=\"17.5\" cy=\"9\" r=\"1.2\" fill=\"#fff\"/></svg></div>\n  <!-- โน้ตกระดาษ -->\n  <div class=\"L obj\" data-k=\"1.45\" data-x=\".33\" data-y=\".14\" data-w=\"27vmin\" data-r=\"9\" style=\"z-index:12\">\n    <div class=\"note\">อย่าลืม!<br>อ่านทุกบรรทัด<br>ก่อนเซ็น ✍️</div></div>\n\n  <svg class=\"shaft\" id=\"shaft\" aria-hidden=\"true\"><defs>\n    <linearGradient id=\"gsh\" gradientUnits=\"userSpaceOnUse\"><stop offset=\"0\" stop-color=\"#fff0c8\" stop-opacity=\".95\"/><stop offset=\".5\" stop-color=\"#ffc066\" stop-opacity=\".38\"/><stop offset=\"1\" stop-color=\"#ff9a3c\" stop-opacity=\"0\"/></linearGradient>\n    <filter id=\"fsh\" x=\"-20%\" y=\"-20%\" width=\"140%\" height=\"140%\"><feGaussianBlur stdDeviation=\"10\"/></filter></defs>\n    <path id=\"shp\" fill=\"url(#gsh)\" filter=\"url(#fsh)\"/><g id=\"shd\"></g></svg>\n  <div class=\"dark\" id=\"dk\"></div>\n  <div class=\"flash\" id=\"flash\"></div>\n\n  <!-- สัญญาหลัก -->\n  <div class=\"L cw\" id=\"cw\">\n    <div class=\"paper\" id=\"pp\"><i class=\"pp-clip\" aria-hidden=\"true\"></i><div class=\"pp-cv\" aria-hidden=\"true\"><small>สัญญาฉบับนี้</small><b>สัญญาเช่าห้องพัก</b><span class=\"pp-ln\"></span><span class=\"pp-ln s\"></span><span class=\"pp-ln\"></span><span class=\"pp-ln m\"></span><span class=\"pp-ln\"></span><span class=\"pp-ln s\"></span><em>รอตรวจ</em></div></div>\n    <div class=\"rows\" id=\"rows\"></div>\n    <div class=\"curl\" id=\"curl\"></div>\n    <div class=\"scraps\" id=\"scraps\"></div>\n    <div class=\"uvl\" id=\"uvl\"><div class=\"rows\" id=\"urows\"></div></div>\n    <div class=\"beam\" id=\"beam\"></div>\n    <svg class=\"uvs\" id=\"uvs\" aria-hidden=\"true\"><defs>\n      <linearGradient id=\"gcone\" gradientUnits=\"userSpaceOnUse\"><stop offset=\"0\" stop-color=\"#e7c9ff\" stop-opacity=\".75\"/><stop offset=\".25\" stop-color=\"#b06bff\" stop-opacity=\".38\"/><stop offset=\"1\" stop-color=\"#7a3cff\" stop-opacity=\".16\"/></linearGradient>\n      <radialGradient id=\"gspot\"><stop offset=\"0\" stop-color=\"#f1dcff\" stop-opacity=\".55\"/><stop offset=\".45\" stop-color=\"#b06bff\" stop-opacity=\".35\"/><stop offset=\".8\" stop-color=\"#7a3cff\" stop-opacity=\".12\"/><stop offset=\"1\" stop-color=\"#7a3cff\" stop-opacity=\"0\"/></radialGradient>\n      <radialGradient id=\"gled\"><stop offset=\"0\" stop-color=\"#fff\" stop-opacity=\".95\"/><stop offset=\".25\" stop-color=\"#d6b4ff\" stop-opacity=\".8\"/><stop offset=\"1\" stop-color=\"#8a4dff\" stop-opacity=\"0\"/></radialGradient>\n      <linearGradient id=\"gbody\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#4a4258\"/><stop offset=\".45\" stop-color=\"#221d2c\"/><stop offset=\"1\" stop-color=\"#110e17\"/></linearGradient>\n      <linearGradient id=\"gmet\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#f2f2f6\"/><stop offset=\".4\" stop-color=\"#9a9aa6\"/><stop offset=\".7\" stop-color=\"#5a5a66\"/><stop offset=\"1\" stop-color=\"#2a2a33\"/></linearGradient>\n      <filter id=\"fblur\" x=\"-50%\" y=\"-50%\" width=\"200%\" height=\"200%\"><feGaussianBlur stdDeviation=\"6\"/></filter></defs>\n      <path id=\"ucone\" class=\"scr\" fill=\"url(#gcone)\" filter=\"url(#fblur)\"/>\n      <ellipse id=\"uspot\" class=\"scr\" fill=\"url(#gspot)\"/>\n      <g id=\"udust\" class=\"scr\"></g>\n      <g id=\"utorch\" filter=\"drop-shadow(6px 10px 8px rgba(0,0,0,.6))\">\n        <circle id=\"uled\" cx=\"4\" cy=\"0\" r=\"40\" fill=\"url(#gled)\" class=\"scr\"/>\n        <rect x=\"-128\" y=\"-9\" width=\"10\" height=\"18\" rx=\"3\" fill=\"#3a3046\"/>\n        <rect x=\"-120\" y=\"-11\" width=\"86\" height=\"22\" rx=\"6\" fill=\"url(#gbody)\"/>\n        <path d=\"M-112 -11v22M-106 -11v22M-100 -11v22M-94 -11v22M-88 -11v22\" stroke=\"#000\" stroke-opacity=\".45\" stroke-width=\"2\"/>\n        <rect x=\"-74\" y=\"-15\" width=\"16\" height=\"5\" rx=\"2\" fill=\"#b06bff\"/><rect x=\"-72\" y=\"-14\" width=\"6\" height=\"2\" rx=\"1\" fill=\"#e9d8ff\"/>\n        <path d=\"M-36 -11 L-8 -17 L0 -17 L0 17 L-8 17 L-36 11Z\" fill=\"url(#gmet)\"/>\n        <path d=\"M-30 -10 L-8 -15\" stroke=\"#fff\" stroke-width=\"2\" opacity=\".55\" stroke-linecap=\"round\"/>\n        <rect x=\"-2\" y=\"-18\" width=\"5\" height=\"36\" rx=\"2\" fill=\"#c9c9d2\"/>\n        <ellipse cx=\"3\" cy=\"0\" rx=\"4\" ry=\"15\" fill=\"#5a4a6e\"/><g style=\"opacity:var(--led,0)\"><ellipse cx=\"3\" cy=\"0\" rx=\"4\" ry=\"15\" fill=\"#e8d2ff\"/><ellipse cx=\"3\" cy=\"0\" rx=\"2.2\" ry=\"10\" fill=\"#fff\"/></g>\n      </g></svg>\n    <svg class=\"nib\" viewBox=\"0 0 58 14\" aria-hidden=\"true\"><defs><linearGradient id=\"ng\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#ffe6a3\"/><stop offset=\".5\" stop-color=\"#d9a54a\"/><stop offset=\"1\" stop-color=\"#8a6420\"/></linearGradient></defs>\n      <path d=\"M0 12 L16 5 L16 13Z\" fill=\"url(#ng)\"/><path d=\"M2 12 L13 8\" stroke=\"#5a4210\" stroke-width=\"1\"/><rect x=\"16\" y=\"3\" width=\"42\" height=\"11\" rx=\"5\" fill=\"#111\"/><rect x=\"16\" y=\"3\" width=\"4\" height=\"11\" fill=\"url(#ng)\"/><path d=\"M22 5h32\" stroke=\"#fff\" stroke-width=\"1.5\" opacity=\".25\"/></svg>\n    <div class=\"shock\" id=\"shock\"></div>\n    <div class=\"splat\" id=\"splat\"></div>\n    <div class=\"stamp\" id=\"stamp\">พบความเสี่ยง<small>VELLUM CHECK</small></div>\n    <svg class=\"torch\" viewBox=\"0 0 120 26\" aria-hidden=\"true\"><rect x=\"22\" y=\"3\" width=\"98\" height=\"20\" rx=\"6\" fill=\"#2a2433\"/><rect x=\"0\" y=\"0\" width=\"26\" height=\"26\" rx=\"5\" fill=\"#3a3046\"/><rect x=\"2\" y=\"4\" width=\"6\" height=\"18\" rx=\"2\" fill=\"#c08bff\"/></svg>\n  </div>\n\n  </div>\n  <canvas class=\"dust\" id=\"dust\"></canvas>\n  <div class=\"vig\"></div>\n  <div class=\"dawn\" id=\"dawn\"></div>\n\n  <div class=\"scrim\" id=\"scrim\"></div>\n  <h1 class=\"ttl\" id=\"ttl\" aria-label=\"อ่านให้ครบ ก่อนเซ็น\"><small>AI CONTRACT REVIEW</small><span class=\"l1\">อ่านให้ครบ</span><span class=\"l2\">ก่อนเซ็น</span></h1>\n  <div class=\"ttx\" id=\"ttx\"><p>AI อ่านสัญญาทุกบรรทัด ชี้จุดเสี่ยงก่อนคุณเซ็น</p><a class=\"cta\" href=\"/#checkCard\">เริ่มตรวจสัญญา →</a></div>\n  <div class=\"hint\" id=\"hint\">เลื่อนลงเพื่อเริ่มอ่าน<span class=\"sc\"></span></div>\n\n  <div class=\"cap top\"><p data-c=\"1\">สัญญาฉบับนี้ <b>ดูปกติ</b>…</p><p data-c=\"2\">ลองส่อง<span class=\"u\">ตัวหนังสือเล็ก</span>ด้วยแว่นขยาย 🔍</p><p data-c=\"3\">เจอ<span class=\"u\">ข้อที่เขียนตัวเล็ก</span> 3 จุด</p></div>\n  <div class=\"uvc\" id=\"uvc\"><i><b></b><b></b><b></b></i><span>พบแล้ว <b id=\"uvn\">0</b>/3</span></div>\n  <div class=\"rh\" id=\"rh\"><small>RESULT</small><h2>พบ <em><span class=\"n\" id=\"cnt\">0</span> จุดเสี่ยง</em></h2><p>3 จุดเขียนไว้ตัวเล็ก อ่านผ่าน ๆ แล้วพลาดง่าย</p><span class=\"money\">💸 เสี่ยงเสียเงินอย่างน้อย <b id=\"money\">0</b> บาท</span></div>\n  <div class=\"end\" id=\"end\"><span class=\"flh\">แตะการ์ดเพื่อดูวิธีแก้ <b>👆</b></span><a class=\"go\" href=\"/#checkCard\">ตรวจสัญญาของคุณ →</a><a class=\"paste\" href=\"/#checkCard\">หรือวางสัญญาตรงนี้…</a><button type=\"button\" class=\"again\" id=\"again\">↺ ดูอีกรอบ</button><div class=\"more\"><a href=\"#manifesto\">ดูวิธีอ่าน</a><a href=\"#introVideo\">ดูคลิปแนะนำ</a></div><p class=\"note2\">เครื่องมือคัดกรองเบื้องต้น ไม่ใช่คำปรึกษาทางกฎหมาย · ตัวอย่างนี้เป็นข้อมูลสมมติ</p></div>\n</div>\n</section>";
  function mount() {
    try { performance.mark('vch-mount'); } catch (e) {}
    var main = document.querySelector('main'), old = document.querySelector('main > .hero');
    if (!main || !document.body.attachShadow) return;
    var host = document.createElement('section'); host.className = 'vch'; host.id = 'vch'; host.setAttribute('data-v', 'home'); host.setAttribute('aria-label', 'Vellum Check · อ่านให้ครบ ก่อนเซ็น');
    if (old) main.insertBefore(host, old); else main.insertBefore(host, main.firstChild);
    var SR = host.attachShadow({ mode: 'open' });
    SR.innerHTML = '<style>' + CSS + '</style>' + HTML;
    var gs = document.createElement('style'); gs.textContent =
      'html.vch-on main > .hero{display:none !important}' +
      'main > .vch{grid-area:hero !important;grid-column:1 / -1;width:100% !important;max-width:none !important;margin:0 !important;justify-self:stretch !important}' +
      'body.has-nav .vch{--vh-nav:64px}' +
      'html.vc-spa:not([data-view="home"]) .vch{display:none !important}' +
      '@media (max-width:767px){html.vch-on .vch{height:100svh}}';
    document.head.appendChild(gs);
    /* v16: ธีมหน้าปก — รอไฟล์ธีมสั้น ๆ (ไม่เกิน 0.4 วินาที) ก่อนเปิดจอ จะได้ไม่เห็นฉากเดิมแวบ */
    var TH = document.documentElement.getAttribute('data-htheme'), shown = false;
    function reveal() { if (shown) return; shown = true; document.documentElement.classList.add('vch-on'); if (window.__vchBoot) window.__vchBoot(); }
    window.__vchReveal = reveal;
    /* ลิงก์ในฉาก (#checkCard ฯลฯ): ส่งต่อให้ระบบสลับหน้าของเว็บ (hash) */
    SR.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"], a[href^="/#"]'); if (!a) return;
      e.preventDefault(); var h = a.getAttribute('href').replace(/^\//, ''); if (location.hash === h) window.dispatchEvent(new HashChangeEvent('hashchange')); else location.hash = h;
    });
    run(host, SR);
    /* v22: รอไฟล์ธีมได้นานขึ้น (เดิม 0.4 วิ ทำให้เน็ตช้าเห็นฉากออริจินอลแวบก่อน) · ไฟล์ธีมมาเมื่อไหร่เปิดจอทันที · โหลดพลาดเปิดเลย */
    if (!TH || TH === 'classic' || host.__th || window.__vchThFail) reveal(); else setTimeout(reveal, (document.documentElement.classList.contains('vc-nsw') || document.documentElement.classList.contains('vc-rsw')) ? 15000 : 5000);
    try { performance.mark('vch-ready'); } catch (e) {}
  }
  function run(host, SR) {
  /* ---------- ข้อมูลแถวในสัญญา (ข้อมูลสมมติ) ----------
     k: s=ปกติ  r=เสี่ยงที่มองเห็น  h=เขียนตัวเล็ก (อ่านชัดเมื่อส่องแว่นขยาย) */
  var ROWS = [
    { k: 's', cls: 'h', t: 'สัญญาเช่าห้องพัก' },
    { k: 's', t: 'ข้อ 1 ผู้ให้เช่าตกลงให้ นายตัวอย่าง นามสมมติ เช่าห้อง 000' },
    { k: 's', t: 'ข้อ 2 ค่าเช่าเดือนละ <b>8,500 บาท</b> ชำระทุกวันที่ 1' },
    { k: 'h', t: '* ผู้ให้เช่าปรับค่าเช่าได้ตลอดเวลา โดยไม่ต้องแจ้ง', c: 'var(--hi)', card: 'ขึ้นค่าเช่าได้ตลอดเวลา', tag: 'ตัวเล็ก', fix: 'ขอให้แจ้งล่วงหน้า 30 วัน และขึ้นได้ไม่เกินปีละครั้ง' },
    { k: 'r', t: 'ข้อ 3 เงินประกัน 17,000 บาท หักได้ตามที่เห็นสมควร', c: 'var(--hi)', card: 'หักเงินประกันตามใจ', tag: 'เงินประกัน', fix: 'ขอให้ระบุรายการที่หักได้ และแนบใบเสร็จทุกครั้ง' },
    { k: 'r', t: 'ข้อ 4 ชำระล่าช้า ปรับวันละ <b>300 บาท</b>', c: 'var(--md)', card: 'ค่าปรับวันละ 300 บาท', tag: 'ค่าปรับ', fix: 'ต่อรองเหลือวันละ 50 บาท หรือกำหนดเพดานสูงสุด' },
    { k: 'h', t: '* ยกเลิกก่อนกำหนด ยึดเงินประกันทั้งหมดทุกกรณี', c: 'var(--hi)', card: 'ยกเลิก = เสียเงินประกันหมด', tag: 'ตัวเล็ก', fix: 'ขอคืนเงินประกันบางส่วน ถ้าแจ้งล่วงหน้า 30 วัน' },
    { k: 's', t: 'ข้อ 5 ห้ามนำสัตว์เลี้ยงเข้ามาในห้อง' },
    { k: 'h', t: '* ต่ออายุอัตโนมัติ หากไม่แจ้งล่วงหน้า 90 วัน', c: 'var(--md)', card: 'ต่อสัญญาเองอัตโนมัติ', tag: 'ตัวเล็ก', fix: 'ให้ต่ออายุเมื่อทั้งสองฝ่ายยืนยันเป็นหนังสือเท่านั้น' },
    { k: 's', cls: 'sig', t: 'ลงชื่อ<i class="sg"><svg viewBox="0 0 120 30" preserveAspectRatio="none"><path id="sgp" d="M4 22C9 8 17 3 16 16 15 27 23 12 29 14 34 16 31 24 37 21 43 17 45 7 50 11 55 16 51 25 58 21 64 17 69 11 74 17 78 23 85 11 91 14 97 17 103 18 116 7M30 26C50 23 76 24 104 22"/></svg></i>ผู้ให้เช่า<b class="gap"></b>ลงชื่อ<i class="me"><em class="wt">รอคุณอ่านก่อนเซ็น…</em></i>ผู้เช่า' }
  ];
  var rowsEl = SR.getElementById('rows'), urows = SR.getElementById('urows');
  ROWS.forEach(function (r, i) {
    var d = document.createElement('div'); d.className = 'row ' + (r.cls || '') + (r.k === 'h' ? ' hid rk' : r.k === 'r' ? ' rk' : '');
    if (r.c) d.style.setProperty('--c', r.c);
    d.innerHTML = '<span class="ink">' + (r.cls === 'sig' ? r.t : '<span class="tx">' + r.t + '</span>') + (r.k === 'r' ? '<span class="mk"></span>' : '') + '</span>' + (r.k === 'h' ? '<span class="uvt">' + r.t + '</span>' : '') +
      (r.card ? '<span class="card"><span class="fr"><i></i><b>' + r.card + '</b><em class="' + (r.k === 'h' ? 'u' : '') + '">' + r.tag + '</em></span><span class="bkf"><small>✍ วิธีแก้</small><span>' + r.fix + '</span></span></span>' : '');
    rowsEl.appendChild(d);
    var u = document.createElement('div'); u.className = 'row ' + (r.cls || '') + (r.k === 'h' ? ' fp' : '');
    u.innerHTML = '<span class="t dim">' + r.t.replace(/<em[^>]*>.*?<\/em>/g, '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ') + '</span>';
    urows.appendChild(u);
  });
  var rowEls = [].slice.call(rowsEl.children);
  (function () { var sp = SR.getElementById('splat'), h = '', s2 = 3; function r2() { s2 = (s2 * 9301 + 49297) % 233280; return s2 / 233280; }
    for (var i = 0; i < 16; i++) { var a = r2() * 6.28, d = 60 + r2() * 110, z = 3 + r2() * 9; h += '<i style="width:' + z + 'px;height:' + z + 'px;margin:' + (-z / 2) + 'px;--dx:' + (Math.cos(a) * d).toFixed(0) + 'px;--dy:' + (Math.sin(a) * d * .8).toFixed(0) + 'px"></i>'; }
    sp.innerHTML = h; })();
  /* แตกหมึกล่องหนเป็นตัวอักษร (รวมสระ/วรรณยุกต์ไทยเข้ากับตัวหน้า) */
  function graph(t) {
    if (window.Intl && Intl.Segmenter) return Array.from(new Intl.Segmenter('th', { granularity: 'grapheme' }).segment(t), function (x) { return x.segment; });
    return t.match(/.[\u0E31\u0E34-\u0E3A\u0E47-\u0E4E]*/g) || [t];
  }
  var hidCh = [], hk = 0;
  rowEls.forEach(function (r, i) {
    if (ROWS[i].k !== 'h') return; hk++;
    var uv = r.querySelector('.uvt'); uv.innerHTML = graph(ROWS[i].t).map(function (g) { return '<span class="ch">' + g + '</span>'; }).join('');
    hidCh[i] = [].slice.call(uv.children);
    r.insertAdjacentHTML('beforeend', '<span class="uvring"></span><span class="uvtag">🔍 ตัวเล็ก #' + hk + '</span>');
  });
  var uvs = SR.getElementById('uvs'), ucone = SR.getElementById('ucone'), uspot = SR.getElementById('uspot'), utorch = SR.getElementById('utorch'), udust = SR.getElementById('udust'), gcone = SR.getElementById('gcone');
  var uvc = SR.getElementById('uvc'), uvn = SR.getElementById('uvn'), uvDots = [].slice.call(uvc.querySelectorAll('i b'));
  (function () { var h = ''; for (var i = 0; i < 18; i++) h += '<circle r="' + (0.7 + (i % 3) * .5) + '" fill="#f3e6ff"/>'; udust.innerHTML = h; })();
  var BG = { on: 0, hx: 0, hy: 0, bx: 0, by: 0 }, chX = [];
  var s3 = 21; function r3() { s3 = (s3 * 9301 + 49297) % 233280; return s3 / 233280; }
  function torn() { var top = [], bot = [], n = 18, i; for (i = 0; i <= n; i++) { top.push((i / n * 100).toFixed(1) + '% ' + (r3() * 9).toFixed(1) + '%'); bot.push(((n - i) / n * 100).toFixed(1) + '% ' + (91 + r3() * 9).toFixed(1) + '%'); } return 'polygon(' + top.concat(bot).join(',') + ')'; }
  rowEls.forEach(function (r) { var sp = document.createElement('span'); sp.className = 'strip'; sp.style.clipPath = torn(); r.insertBefore(sp, r.firstChild);
    var c = r.querySelector('.card'); if (c) c.insertAdjacentHTML('afterbegin', '<span class="gl"></span>'); });
  var scrapsEl = SR.getElementById('scraps'), SCR = [];
  for (var si = 0; si < 16; si++) { var a3 = r3() * 6.28, d3 = 160 + r3() * 260; SCR.push({ x: Math.cos(a3) * d3, y: Math.sin(a3) * d3 * .9, r: (r3() - .5) * 720, z: r3() });
    scrapsEl.insertAdjacentHTML('beforeend', '<i style="--w:' + (6 + r3() * 12).toFixed(0) + 'px;--h:' + (4 + r3() * 9).toFixed(0) + 'px"></i>'); }
  var scrEls = [].slice.call(scrapsEl.children), curlEl = SR.getElementById('curl'), dawnEl = SR.getElementById('dawn');
  var sgp = SR.getElementById('sgp'), sgLen = sgp.getTotalLength(), sgI = sgp.closest('i'), sigRow = sgp.closest('.row');
  sgp.style.strokeDasharray = sgLen; sgp.style.strokeDashoffset = sgLen;
  /* การ์ดพลิกดูวิธีแก้ */
  function flip(c) {
    if (c._fl) return; c._fl = 1; var t0 = performance.now(), sw = false, back = !c.classList.contains('bk-on');
    (function st2(now) { var k = cl((now - t0) / 520), a = io(k) * 180;
      if (!sw && a >= 90) { sw = true; c.classList.toggle('bk-on', back); }
      c.style.setProperty('--frot', (a < 90 ? a : a - 180).toFixed(1) + 'deg');
      if (k < 1) requestAnimationFrame(st2); else { c.style.setProperty('--frot', '0deg'); c._fl = 0; } })(t0);
    if (sOn) tick2(2);
  }
  [].slice.call(SR.querySelectorAll('.row .card')).forEach(function (c) { c.addEventListener('click', function () { autoFl = true; flip(c); }); });
  var autoFl = false;
  /* ลำแสงโคมไฟ */
  var shaft = SR.getElementById('shaft'), shp = SR.getElementById('shp'), gsh = SR.getElementById('gsh'), shd = SR.getElementById('shd');
  (function () { var h = ''; for (var i = 0; i < 26; i++) h += '<circle r="' + (0.8 + (i % 3) * .6) + '" fill="#fff1d6"/>'; shd.innerHTML = h; })();
  var SH = { lx: 0, ly: 0, ex: 0, ey: 0, w: 0, on: 0 };
  function shaftGeom() {
    SH.lx = W * .08; SH.ly = H * .14; SH.ex = W * .56; SH.ey = H * .6; SH.w = Math.min(W, H) * .42;
    shaft.setAttribute('viewBox', '0 0 ' + W + ' ' + H); shaft.setAttribute('width', W); shaft.setAttribute('height', H);
    var dx = SH.ex - SH.lx, dy = SH.ey - SH.ly, L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L;
    shp.setAttribute('d', 'M' + (SH.lx + nx * 18) + ' ' + (SH.ly + ny * 18) + 'L' + (SH.ex + nx * SH.w) + ' ' + (SH.ey + ny * SH.w) + 'Q' + (SH.ex + dx / L * SH.w * .5) + ' ' + (SH.ey + dy / L * SH.w * .5) + ' ' + (SH.ex - nx * SH.w) + ' ' + (SH.ey - ny * SH.w) + 'L' + (SH.lx - nx * 18) + ' ' + (SH.ly - ny * 18) + 'Z');
    gsh.setAttribute('x1', SH.lx); gsh.setAttribute('y1', SH.ly); gsh.setAttribute('x2', SH.ex + dx / L * SH.w * .4); gsh.setAttribute('y2', SH.ey + dy / L * SH.w * .4);
  }
  var nib = SR.querySelector('.nib'), stampEl = SR.getElementById('stamp'), cntEl = SR.getElementById('cnt'), moneyEl = SR.getElementById('money');
  var risky = rowEls.map(function (e, i) { return ROWS[i].card ? i : -1; }).filter(function (i) { return i > -1; });
  var hiddenIdx = rowEls.map(function (e, i) { return ROWS[i].k === 'h' ? i : -1; }).filter(function (i) { return i > -1; });

  /* สุ่มทิศทางการกระจายแบบคงที่ */
  var seed = 7; function rnd() { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; }
  var fly = ROWS.map(function () { return { x: (rnd() - .5) * 900, y: (rnd() - .5) * 700, z: -400 - rnd() * 900, rx: (rnd() - .5) * 120, rz: (rnd() - .5) * 70 }; });

  var cam = SR.getElementById('cam'), lampL = 1, camTf = '', poolOp = '', poolEl = SR.getElementById('pool');
  var canBlur = (navigator.hardwareConcurrency || 4) >= 6 && !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* ---------- เสียง (ปิดไว้ก่อน ต้องกดเปิดเอง) ---------- */
  var AC = null, sOn = false, lastL = 1, uvDone = false, sb = SR.getElementById('snd');
  var eqI = [].slice.call(sb.querySelectorAll('.eq i')), stip = SR.getElementById('stip'), eqBuf = null;
  var sbE = sb.querySelector('.em'), sbS = sb.querySelector('.t2x');
  function sbUI() { if (sbE) sbE.textContent = sOn ? '🎧' : '😴'; if (sbS) sbS.textContent = sOn ? ' · กำลังเล่น' : ' · แตะเพื่อฟัง'; sb.classList.toggle('on', sOn); sb.setAttribute('aria-pressed', String(sOn)); sb.setAttribute('aria-label', sOn ? 'ปิดเสียงประกอบ' : 'เปิดเสียงประกอบ'); if (sOn) tipOff(); }
  /* คลื่นเสียงเต้นตามเพลงจริง (AnalyserNode) */
  function eqTick() {
    if (!MU || !MU.on || !MU.an) { if (eqI[0]._v !== 0) { eqI.forEach(function (e) { e.style.transform = ''; }); eqI[0]._v = 0; } return; }
    if (!eqBuf) eqBuf = new Uint8Array(MU.an.frequencyBinCount); MU.an.getByteFrequencyData(eqBuf);
    var B = [[1, 3], [3, 6], [6, 12], [12, 24], [24, 48]];
    eqI.forEach(function (e, k) { var a = 0; for (var j = B[k][0]; j < B[k][1]; j++) a += eqBuf[j]; a /= (B[k][1] - B[k][0]) * 255; e.style.transform = 'scaleY(' + Math.max(.16, Math.min(1, a * 1.9)).toFixed(2) + ')'; });
    eqI[0]._v = 1;
  }
  /* ป้ายชวนเปิดเสียง (ครั้งแรกเท่านั้น) */
  var tipT = 0;
  function tipOff() { if (stip.classList.contains('show')) stip.classList.remove('show'); clearTimeout(tipT); }
  try { if (!localStorage.getItem('vc_hero_sndtip')) { localStorage.setItem('vc_hero_sndtip', '1'); setTimeout(function () { if (!sOn && (lastP < .02)) { stip.classList.add('show'); tipT = setTimeout(tipOff, 4200); } }, 1400); } } catch (e) {}
  function ensureAC() { if (!AC) { try { AC = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { AC = null; } } if (AC && AC.state === 'suspended') AC.resume(); }
  sb.addEventListener('click', function () {
    sb.classList.add('seen'); sOn = !sOn; sbUI(); try { localStorage.setItem('vc_hero_snd', sOn ? '1' : '0'); } catch (e) {}
    if (sOn) { ensureAC(); musicOn(); } else musicOff();
  });
  /* จำค่าเปิดเสียงไว้ แต่เบราว์เซอร์ให้เริ่มเสียงได้หลังผู้ใช้แตะจอครั้งแรกเท่านั้น */
  try { if (localStorage.getItem('vc_hero_snd') === '1') { sOn = true; sbUI(); } } catch (e) {}
  function gest() { if (sOn && !(MU && MU.on)) { ensureAC(); musicOn(); } }
  ['pointerdown', 'keydown', 'touchend'].forEach(function (e) { addEventListener(e, gest, { passive: true }); });

  /* ---------- ดนตรีประกอบ (สร้างด้วยโค้ดทั้งหมด ไม่มีไฟล์เพลง ไม่มีลิขสิทธิ์) ----------
     4 ชั้นเสียงที่ค่อย ๆ ผสมตามเรื่อง: warm (โต๊ะทำงาน) · dark (ไฟดับ/UV) · tension (กำลังส่อง) · resolve (ผลตรวจ/รุ่งเช้า) */
  var MU = null;
  /* v21: ธีมเปลี่ยนเพลงได้ — window.VCHT[ธีม].music = { title, build, sched, mix } */
  function tMus() { var t = host.__th && window.VCHT && window.VCHT[host.__th]; return t && t.music; }
  function hz(m) { return 440 * Math.pow(2, (m - 69) / 12); }
  function musicBuild() {
    var A = AC, out = A.createGain(); out.gain.value = 0;
    var comp = A.createDynamicsCompressor(); comp.threshold.value = -18; comp.ratio.value = 3; out.connect(comp); comp.connect(A.destination);
    var rv = A.createConvolver(), len = A.sampleRate * 3.2, ir = A.createBuffer(2, len, A.sampleRate);
    for (var c = 0; c < 2; c++) { var d = ir.getChannelData(c); for (var i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 2.6); }
    rv.buffer = ir; var rvG = A.createGain(); rvG.gain.value = .55; rv.connect(rvG); rvG.connect(out);
    function bus() { var g = A.createGain(); g.gain.value = 0; g.connect(out); var s2 = A.createGain(); s2.gain.value = .6; g.connect(s2); s2.connect(rv); return g; }
    var an = A.createAnalyser(); an.fftSize = 256; an.smoothingTimeConstant = .7; comp.connect(an);
    var M = { an: an, out: out, rv: rv, warm: bus(), dark: bus(), ten: bus(), res: bus(), on: false, next: 0, step: 0, bellT: 0, beatT: 0, mix: { w: 1, d: 0, t: 0, r: 0 } };
    /* เสียงห้องเงียบ ๆ (noise กรองต่ำ) */
    var nb = A.createBuffer(1, A.sampleRate * 2, A.sampleRate), nd = nb.getChannelData(0); for (var j = 0; j < nd.length; j++) nd[j] = Math.random() * 2 - 1;
    var ns = A.createBufferSource(); ns.buffer = nb; ns.loop = true; var nf = A.createBiquadFilter(); nf.type = 'lowpass'; nf.frequency.value = 420; var ng = A.createGain(); ng.gain.value = .05;
    ns.connect(nf); nf.connect(ng); ng.connect(M.warm); ns.start();
    /* โดรนลึกลับ: saw 2 ตัวเพี้ยนกันนิด ผ่าน lowpass ที่เปิดกว้างขึ้นตามการส่อง */
    M.df = A.createBiquadFilter(); M.df.type = 'lowpass'; M.df.frequency.value = 260; M.df.Q.value = 6; var dg = A.createGain(); dg.gain.value = .11; M.df.connect(dg); dg.connect(M.dark);
    [45, 45.08, 52].forEach(function (m, k) { var o = A.createOscillator(); o.type = k === 2 ? 'triangle' : 'sawtooth'; o.frequency.value = hz(m); o.connect(M.df); o.start(); });
    var lfo = A.createOscillator(), lg = A.createGain(); lfo.frequency.value = .13; lg.gain.value = 120; lfo.connect(lg); lg.connect(M.df.frequency); lfo.start();
    /* แพดสว่าง (F add9) สำหรับตอนจบ */
    [53, 60, 64, 67, 69].forEach(function (m, k) { var o = A.createOscillator(), g = A.createGain(); o.type = 'sine'; o.frequency.value = hz(m); o.detune.value = (k - 2) * 4; g.gain.value = .045; o.connect(g); g.connect(M.res); o.start(); });
    var TM = tMus(); if (TM && TM.build) { try { TM.build(A, M, { bus: bus, hz: hz }); } catch (e) {} }
    return M;
  }
  function pluck(bus, f, t, dur, g, type) {
    var A = AC, o = A.createOscillator(), o2 = A.createOscillator(), e = A.createGain(), lp = A.createBiquadFilter();
    o.type = type || 'triangle'; o2.type = 'sine'; o.frequency.value = f; o2.frequency.value = f * 2.001;
    lp.type = 'lowpass'; lp.frequency.setValueAtTime(Math.min(6000, f * 6), t); lp.frequency.exponentialRampToValueAtTime(Math.max(200, f * 1.2), t + dur);
    e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(g, t + .012); e.gain.exponentialRampToValueAtTime(.0008, t + dur);
    var e2 = A.createGain(); e2.gain.value = .25; o.connect(lp); o2.connect(e2); e2.connect(lp); lp.connect(e); e.connect(bus);
    o.start(t); o2.start(t); o.stop(t + dur + .05); o2.stop(t + dur + .05);
  }
  function kick(bus, t, g) {
    var A = AC, o = A.createOscillator(), e = A.createGain(); o.type = 'sine';
    o.frequency.setValueAtTime(90, t); o.frequency.exponentialRampToValueAtTime(38, t + .22);
    e.gain.setValueAtTime(g, t); e.gain.exponentialRampToValueAtTime(.001, t + .3); o.connect(e); e.connect(bus); o.start(t); o.stop(t + .32);
  }
  /* คอร์ดอุ่น ๆ ช่วงโต๊ะทำงาน (Cmaj7 · Am7 · Fmaj7 · G6) และคอร์ดสว่างช่วงจบ (F · C/E · Dm9 · Bb6) */
  var WARM = [[60, 64, 67, 71, 74], [57, 60, 64, 67, 72], [53, 57, 60, 64, 69], [55, 59, 62, 64, 67]];
  var BRIGHT = [[65, 69, 72, 76, 79], [64, 67, 72, 76, 79], [62, 65, 69, 72, 76], [58, 62, 65, 67, 70]];
  var BELL = [81, 84, 86, 88, 91, 93];
  function sched() {
    if (!MU || !MU.on || AC.state !== 'running') return;
    var TM = tMus(); if (TM && TM.sched) { try { TM.sched(AC, MU, { pluck: pluck, kick: kick, hz: hz }); } catch (e) {} return; }
    var now = AC.currentTime, x = MU.mix;
    while (MU.next < now + .25) {
      var t = MU.next, br = x.r > x.w, set = br ? BRIGHT : WARM, ch = set[Math.floor(MU.step / 8) % 4], k = MU.step % 8;
      var idx = [0, 2, 1, 3, 4, 3, 1, 2][k], vel = (k === 0 ? .16 : .1) * (.85 + Math.random() * .3);
      if (x.w > .02 && !br) pluck(MU.warm, hz(ch[idx]), t, 1.6, vel);
      if (br && x.r > .02 && k % 2 === 0) pluck(MU.res, hz(ch[idx] + (k === 0 ? -12 : 0)), t, 2.4, vel * .9, 'sine');
      if (k === 0 && (x.w > .02 || x.r > .02)) pluck(br ? MU.res : MU.warm, hz(ch[0] - 24), t, 2.8, .09, 'sine');
      MU.step++; MU.next += br ? .42 : .36;
    }
    if (x.d > .05 && now > MU.bellT) { MU.bellT = now + 1.6 + Math.random() * 1.8; pluck(MU.dark, hz(BELL[Math.floor(Math.random() * BELL.length)]), now + .05, 3.5, .07, 'sine'); }
    if (x.t > .05 && now > MU.beatT) { var bpm = 60 + x.t * 40; kick(MU.ten, now + .02, .5); kick(MU.ten, now + .3, .3); MU.beatT = now + 60 / bpm; }
  }
  function musicOn() {
    if (!AC) return; if (!MU) MU = musicBuild(); if (MU.on) return;
    MU.on = true; MU.next = AC.currentTime + .1; MU.out.gain.cancelScheduledValues(AC.currentTime); MU.out.gain.setTargetAtTime(.55, AC.currentTime, .6);
    if (!MU.iv) MU.iv = setInterval(sched, 90);
    musicMix(lastP < 0 ? 0 : lastP);
  }
  function musicOff() { if (!MU || !MU.on) return; MU.on = false; MU.out.gain.setTargetAtTime(0, AC.currentTime, .25); }
  function musicMix(p) {
    if (!MU || !MU.on) return;
    var w = 1 - seg(p, .25, .33), d = seg(p, .27, .34) * (1 - seg(p, .62, .72)), t = seg(p, .4, .5) * (1 - seg(p, .56, .62)), r = seg(p, .8, .9);
    MU.mix = { w: w, d: d, t: t, r: r }; var n = AC.currentTime;
    MU.warm.gain.setTargetAtTime(w * .9, n, .3); MU.dark.gain.setTargetAtTime(d, n, .4); MU.ten.gain.setTargetAtTime(t * .7, n, .2); MU.res.gain.setTargetAtTime(r * .9, n, .5);
    MU.df.frequency.setTargetAtTime(220 + seg(p, .36, .58) * 900, n, .3);
    var TM = tMus(); if (TM && TM.mix) { try { TM.mix(AC, MU, p); } catch (e) {} }
  }
  /* หยุดเสียงเมื่อหน้าปกถูกซ่อน / สลับแท็บ */
  function musicIdle(h) { if (!AC) return; if (h) { if (AC.state === 'running') AC.suspend(); } else if (sOn && MU && MU.on && AC.state === 'suspended') AC.resume(); }
  document.addEventListener('visibilitychange', function () { musicIdle(document.hidden); });
  function click() {
    if (!AC) return; var n = AC.createBufferSource(), b = AC.createBuffer(1, AC.sampleRate * .03, AC.sampleRate), d = b.getChannelData(0);
    for (var i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / d.length, 3);
    var f = AC.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 2400; var g = AC.createGain(); g.gain.value = .5;
    n.buffer = b; n.connect(f); f.connect(g); g.connect(AC.destination); n.start();
  }
  function hum() {
    if (!AC) return; var o = AC.createOscillator(), g = AC.createGain(), t = AC.currentTime; o.type = 'sine';
    o.frequency.setValueAtTime(70, t); o.frequency.exponentialRampToValueAtTime(140, t + .35);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.18, t + .05); g.gain.exponentialRampToValueAtTime(.001, t + .6);
    o.connect(g); g.connect(AC.destination); o.start(t); o.stop(t + .65);
  }
  function thump() {
    if (!AC) return; var o = AC.createOscillator(), g = AC.createGain(), t = AC.currentTime; o.type = 'triangle';
    o.frequency.setValueAtTime(140, t); o.frequency.exponentialRampToValueAtTime(40, t + .25);
    g.gain.setValueAtTime(.5, t); g.gain.exponentialRampToValueAtTime(.001, t + .35); o.connect(g); g.connect(AC.destination); o.start(t); o.stop(t + .4); click();
  }
  function tear() {
    if (!AC) return; var n = AC.createBufferSource(), b = AC.createBuffer(1, AC.sampleRate * .45, AC.sampleRate), d = b.getChannelData(0);
    for (var i = 0; i < d.length; i++) { var x = i / d.length; d[i] = (Math.random() * 2 - 1) * (Math.random() < .3 ? 1 : .3) * Math.pow(1 - x, 1.5); }
    var f = AC.createBiquadFilter(); f.type = 'highpass'; f.frequency.value = 1400; var g = AC.createGain(); g.gain.value = .35; n.buffer = b; n.connect(f); f.connect(g); g.connect(AC.destination); n.start();
  }
  /* v17: เสียงแว่นขยาย — เลื่อนบนกระดาษ (เสียงเบา ๆ) + ติ๊งเมื่อเจอข้อตัวเล็ก */
  function slide() {
    if (!AC) return; var n = AC.createBufferSource(), b = AC.createBuffer(1, AC.sampleRate * .5, AC.sampleRate), d = b.getChannelData(0);
    for (var i = 0; i < d.length; i++) { var x = i / d.length; d[i] = (Math.random() * 2 - 1) * Math.sin(Math.PI * x) * .6; }
    var f = AC.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 900; f.Q.value = .7; var g = AC.createGain(); g.gain.value = .16;
    n.buffer = b; n.connect(f); f.connect(g); g.connect(AC.destination); n.start();
  }
  function ping(i) {
    if (!AC) return; var t = AC.currentTime;
    [0, 7].forEach(function (st, k) { var o = AC.createOscillator(), g = AC.createGain(); o.type = 'sine'; o.frequency.value = 880 * Math.pow(2, (st + i * 2) / 12);
      g.gain.setValueAtTime(0, t + k * .07); g.gain.linearRampToValueAtTime(.09, t + k * .07 + .01); g.gain.exponentialRampToValueAtTime(.001, t + k * .07 + .5);
      o.connect(g); g.connect(AC.destination); o.start(t + k * .07); o.stop(t + k * .07 + .55); });
  }
  function tick2(i) {
    if (!AC) return; var o = AC.createOscillator(), g = AC.createGain(), t = AC.currentTime; o.type = 'sine'; o.frequency.value = 660 + i * 90;
    g.gain.setValueAtTime(.12, t); g.gain.exponentialRampToValueAtTime(.001, t + .12); o.connect(g); g.connect(AC.destination); o.start(t); o.stop(t + .14);
  }
  var stDone = false, lastCnt = 0, lastLed = 0, tearDone = false, lastFound = 0;
  function sfx(Lv, p) {
    musicMix(p); if (p > .03) tipOff();
    if (sOn && !stDone && p > .615 && p < .68) { thump(); stDone = true; } if (p < .6) stDone = false;
    if (sOn && !uvDone && p > .3 && p < .36 && !host.__thQuiet) { slide(); uvDone = true; }
    if (p < .3) uvDone = false;
    lastL = Lv;
  }
  var R = host, hx = SR.getElementById('hx'), st = SR.getElementById('st'), cw = SR.getElementById('cw');
  var objs = [].slice.call(SR.querySelectorAll('.L[data-k]'));
  var scrim = SR.getElementById('scrim'), ttl = SR.getElementById('ttl'), caps = [].slice.call(SR.querySelectorAll('.cap p')), prog = SR.getElementById('prog');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function cl(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  function seg(p, a, b) { return cl((p - a) / (b - a)); }
  function io(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  function lerp(a, b, t) { return a + (b - a) * t; }
  /* v11: เขียนสไตล์เฉพาะเมื่อค่าเปลี่ยน — เดิมเขียนซ้ำทุกเฟรมทุกแถว/ทุกตัวอักษร ทำให้เบราว์เซอร์คำนวณสไตล์ใหม่ทั้งฉากตลอดเวลาที่เลื่อน */
  function sv(el, k, v) { v = '' + v; var c = el.__sv || (el.__sv = {}); if (c[k] === v) return; c[k] = v; el.style.setProperty(k, v); }

  /* วางของบนโต๊ะ: ตำแหน่ง/ขนาดจาก data-* */
  var W, H, vmin, cwW, cwH, rowY = [], tgt = [], txW = [];
  /* v17: วาดแว่นขยาย (มองจากบน: ขอบทองเหลือง + ด้ามไม้) — จุดกลางเลนส์ = (0,0) */
  var lensR = 0;
  function drawLens(R) {
    if (R === lensR) return; lensR = R; cw.style.setProperty('--lr', (R - 3) + 'px');
    if (!SR.getElementById('gbr')) uvs.querySelector('defs').insertAdjacentHTML('beforeend',
      '<linearGradient id="gbr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff2c4"/><stop offset=".35" stop-color="#e2b45a"/><stop offset=".7" stop-color="#a8721f"/><stop offset="1" stop-color="#6e4710"/></linearGradient>' +
      '<linearGradient id="gwd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4a26"/><stop offset=".5" stop-color="#4e2d14"/><stop offset="1" stop-color="#2e190a"/></linearGradient>' +
      '<radialGradient id="ggl" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".14"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#ffe6b0" stop-opacity=".1"/></radialGradient>');
    var L = R * 1.6;
    utorch.removeAttribute('filter');
    utorch.innerHTML =
      '<ellipse cx="' + (R * .28) + '" cy="' + (R * .36) + '" rx="' + (R + 4) + '" ry="' + (R + 2) + '" fill="rgba(40,20,5,.28)" filter="url(#fblur)"/>' +
      '<g transform="rotate(42)"><rect x="' + (R + 2) + '" y="-6" width="' + L + '" height="12" rx="6" fill="url(#gwd)" style="filter:drop-shadow(4px 6px 4px rgba(0,0,0,.45))"/>' +
      '<rect x="' + (R + 2) + '" y="-3" width="' + L + '" height="2" rx="1" fill="#fff" opacity=".18"/>' +
      '<rect x="' + (R - 4) + '" y="-8" width="14" height="16" rx="3" fill="url(#gbr)"/></g>' +
      '<circle r="' + R + '" fill="url(#ggl)"/>' +
      '<circle r="' + R + '" fill="none" stroke="url(#gbr)" stroke-width="7" style="filter:drop-shadow(2px 4px 3px rgba(0,0,0,.4))"/>' +
      '<circle r="' + (R - 4.5) + '" fill="none" stroke="#5a3a0c" stroke-opacity=".55" stroke-width="1"/>' +
      '<path d="M' + (-R * .62) + ' ' + (-R * .3) + 'A' + (R * .7) + ' ' + (R * .7) + ' 0 0 1 ' + (-R * .18) + ' ' + (-R * .66) + '" stroke="#fff" stroke-opacity=".55" stroke-width="3" fill="none" stroke-linecap="round"/>';
  }
  function layout() {
    W = st.clientWidth; H = st.clientHeight; vmin = Math.min(W, H);
    objs.forEach(function (o) { if (o.dataset.w) { o.style.width = o.dataset.w; } });
    objs.forEach(function (o) { o._w = o.offsetWidth; o._h = o.offsetHeight; });
    cwW = cw.offsetWidth; cwH = rowsEl.offsetHeight; cw.style.height = cwH + 'px';
    rowY = rowEls.map(function (r) { return r.offsetTop; });
    shaftGeom();
    hiddenIdx.forEach(function (i) { chX[i] = hidCh[i].map(function (c) { return 18 + c.offsetLeft + c.offsetWidth / 2; }); });
    uvs.setAttribute('width', cwW); uvs.setAttribute('height', cwH); uvs.setAttribute('viewBox', '0 0 ' + cwW + ' ' + cwH);
    drawLens(Math.round(Math.max(36, Math.min(56, cwW * .115))));
    txW = rowEls.map(function (r) { var t = r.querySelector('.tx'); return t ? t.offsetWidth : r.offsetWidth; });
    /* ตำแหน่งการ์ดผลตรวจ: เรียงกลางจอ ใต้หัวข้อผลลัพธ์ */
    var hd = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--art-head')) || 56, rhT = Math.max(H * .1, hd + 14), nvH = parseFloat(getComputedStyle(host).getPropertyValue('--vh-nav')) || 0, gap = Math.min(62, (H * .42 - nvH + 10) / risky.length), top0 = Math.max(H * .27, rhT + 150), cTop = (H - cwH) / 2;
    tgt = rowEls.map(function (r, i) { var k = risky.indexOf(i); return k < 0 ? null : (top0 + k * gap) - (cTop + rowY[i]); });
    SR.getElementById('rh').style.top = rhT + 'px'; host.classList.toggle('vh-tight', H - nvH < 760);
    /* v12: การ์ดผลตรวจไม่ชิดกัน — ความสูงการ์ดปรับตามระยะห่างที่มี ให้เหลือช่องว่างระหว่างการ์ดอย่างน้อย ~12px */
    host.style.setProperty('--chh', Math.max(38, Math.min(50, gap - 14)).toFixed(0) + 'px');
    SR.getElementById('end').style.top = (top0 + risky.length * gap + 18) + 'px';
  }

  var VZ = { shaft: SR.getElementById('shaft'), flash: SR.getElementById('flash'), dawn: SR.getElementById('dawn'), beam: SR.getElementById('beam'), uvl: SR.getElementById('uvl'), uvs: SR.getElementById('uvs') };
  var lastP = -1;
  function frame(p) {
    if (p === lastP) return; lastP = p;
    sv(prog, '--pp', p.toFixed(3));
    /* ---- ฉาก 1: โต๊ะทำงาน → กล้องดิ่งลงไปที่สัญญา (0 – .26) ---- */
    var d = io(seg(p, .04, .26));
    objs.forEach(function (o) {
      var k = +o.dataset.k, x = +(o.dataset.x || 0) * W, y = +(o.dataset.y || 0) * H, r = +(o.dataset.r || 0);
      var s = 1 + d * k * 2.4, w = o._w, h = o._h;  /* v11: ขนาดอ่านไว้ตอน layout() — ไม่อ่านกลางเฟรมหลังเขียนสไตล์ (บังคับคำนวณเลย์เอาต์ซ้ำทุกชิ้น) */
      sv(o, 'transform', 'translate(' + (x * s - w / 2) + 'px,' + (y * s - h / 2) + 'px) rotate(' + r + 'deg) scale(' + s + ')');
      if (o.classList.contains('leafsh')) { sv(o, 'opacity', 1 - seg(d, .55, .95)); }
      else if (!o.classList.contains('desk') && !o.classList.contains('pool')) {
        sv(o, 'opacity', 1 - seg(d, .55, .95));
        /* ระยะชัด: ของที่ใกล้กล้องเบลอเมื่อกล้องดิ่ง (เฉพาะเครื่องแรงพอ) */
        if (!canBlur) sv(o, 'filter', 'drop-shadow(' + (22 * lampL + 4).toFixed(0) + 'px ' + (30 * lampL + 6).toFixed(0) + 'px 12px rgba(0,0,0,' + (.35 + .2 * lampL).toFixed(2) + '))');
        if (canBlur) { var bl = Math.min(7, (o.classList.contains('near') ? .5 : 0) * k + d * k * 2.2); sv(o, 'filter', 'drop-shadow(' + (24 * lampL + 4).toFixed(0) + 'px ' + (34 * lampL + 6).toFixed(0) + 'px 14px rgba(0,0,0,' + (.35 + .25 * lampL).toFixed(2) + '))' + (bl > .4 ? ' blur(' + Math.round(bl) + 'px)' : '')); }
      }
    });
    var cs = lerp(.56, 1, d), crz = lerp(-4, 0, d);
    var ex = io(seg(p, .65, .81)); /* ฉาก 3 */
    sv(cw, 'transform', 'translate(' + (-cwW / 2) + 'px,' + (-cwH / 2 + lerp(H * .1, 0, d)) + 'px) rotate(' + crz + 'deg) scale(' + cs + ')');
    sv(st, '--th', (1 - seg(d, .2, .8)).toFixed(3));
    var t1 = seg(p, 0, .12); sv(ttl, '--o1', 1 - t1); var ppc = SR.__ppc || (SR.__ppc = SR.querySelector('.pp-cv')); if (ppc) sv(ppc, '--o1', Math.max(0, 1 - t1 * 1.6)); if (scrim) sv(scrim, '--o1', 1 - t1); sv(ttl, '--ty', (-t1 * 40) + 'px'); sv(ttl, '--tb', (Math.round(t1 * 4) * 2) + 'px'); /* v23: เบลอเป็นขั้น (0/2/4/6/8px) → ไม่ต้องวาดหัวข้อใหม่ทุกเฟรม */ st.classList.toggle('vc-dive', p > .05); ttl.classList.toggle('tq', t1 > .12); sv(ttl, '--ts', 1 + t1 * .1); var ttx = SR.getElementById('ttx'); if (ttx) { sv(ttx, '--o1', 1 - t1); sv(ttx, '--ty', (-t1 * 40) + 'px'); sv(ttx, 'pointer-events', t1 > .4 ? 'none' : ''); }
    sv(SR.getElementById('hint'), 'opacity', 1 - seg(p, 0, .05));

    /* ---- ฉาก 2 (v17): แว่นขยายไล่อ่านข้อที่เขียนตัวเล็ก (.3 – .6) — ไฟโคมเปิดอยู่ตลอด ---- */
    /* ไฟหรี่ลงนุ่ม ๆ ตอนประทับตรา (.6 – .66) ให้การ์ดผลตรวจเด่น แล้วสว่างอีกครั้งตอนจบ */
    var Lv = 1 - io(seg(p, .6, .66));
    var dawn = io(seg(p, .88, .98)); Lv = Math.max(Lv, dawn * .85); sv(st, '--dw', dawn.toFixed(3));
    SH.on = Lv * (1 - seg(d, .3, .8)); sv(cam, '--sh', SH.on.toFixed(3));
    if (!autoFl && p > .97) { autoFl = true; var c0 = rowEls[risky[0]].querySelector('.card'); setTimeout(function () { flip(c0); setTimeout(function () { if (c0.classList.contains('bk-on')) flip(c0); }, 2200); }, 500); }
    lampL = Lv; sv(cam, '--bo', (.2 + .8 * Lv).toFixed(3));
    var dk = (1 - Lv) * (1 - seg(p, .86, .95) * .2); sv(cam, '--dk', (dk * .9).toFixed(3));
    var fl = 0; sv(cam, '--fl', 0);
    sfx(Lv, p);
    /* แว่นขยาย: เลื่อนเข้าจากมุมขวาล่าง → ไล่บรรทัดตัวเล็กทีละแถว (ซิกแซก) → ยกออกไปมุมขวาบน */
    var mIn = io(seg(p, .3, .35)), mOut = io(seg(p, .56, .6)), mOn = seg(p, .3, .32) * (1 - seg(p, .58, .6));
    var u = seg(p, .35, .56), n = hiddenIdx.length, f = u * n, ri = Math.min(n - 1, Math.floor(f)), fr = f - ri, dir = ri % 2 ? -1 : 1;
    /* ช่วงต้นของแต่ละแถว: เลื่อนลงจากแถวก่อนหน้าก่อน แล้วค่อยไล่ตามบรรทัด */
    var mv = seg(fr, 0, .14), rd = seg(fr, .14, 1);
    var yNow = rowY[hiddenIdx[ri]] + 17, yPrev = ri > 0 ? rowY[hiddenIdx[ri - 1]] + 17 : yNow;
    var ry = ri > 0 ? lerp(yPrev, yNow, io(mv)) : yNow;
    var bx = cwW * (dir > 0 ? lerp(.1, .9, io(rd)) : lerp(.9, .1, io(rd)));
    if (u <= 0) { bx = cwW * .1; ry = rowY[hiddenIdx[0]] + 17; rd = 0; }
    if (u >= 1) { var lastDir = (n - 1) % 2 ? -1 : 1; bx = cwW * (lastDir > 0 ? .9 : .1); ry = rowY[hiddenIdx[n - 1]] + 17; }
    var lx = lerp(cwW + 70, bx, mIn), ly = lerp(cwH + 90, ry, mIn);
    lx = lerp(lx, cwW + 60, mOut); ly = lerp(ly, -90, mOut);
    var lift = Math.sin(mv * Math.PI) * 6;           /* ยกแว่นนิด ๆ ตอนเปลี่ยนแถว */
    sv(cw, '--to', mOn.toFixed(3)); sv(cw, '--led', 0); sv(cw, '--bk', 0);
    sv(cw, '--uo', mOn.toFixed(3)); sv(cw, '--pu', 0); sv(cw, '--pd', (dk * .7).toFixed(3));
    sv(cw, '--bx', lx.toFixed(1) + 'px'); sv(cw, '--by', (ly - lift).toFixed(1) + 'px');
    var uvOn = mOn, tIn = mOn, uOff = 1;
    /* ตัวหนังสือที่แว่นผ่านแล้ว ขยายเป็นตัวปกติ + ไฮไลต์ ค้างไว้ */
    var found = 0, bxr = lx;
    hiddenIdx.forEach(function (i, k) {
      var r = rowEls[i], xs = chX[i], chs = hidCh[i], cur = (k === ri && u > 0 && u < 1 && rd > 0), done = u >= 1 || k < ri || (k === ri && rd > .97);
      sv(r, '--lit', (done || cur) ? 1 : 0);
      chs.forEach(function (c, j) {
        var q;
        if (done) q = 1;
        else if (!cur) q = 0;
        else { var pass = dir > 0 ? bxr - xs[j] : xs[j] - bxr; q = cl((pass + 10) / 40); }
        sv(c, 'opacity', q.toFixed(3));
        sv(c, 'filter', q > 0 && q < 1 ? 'blur(' + (Math.round((1 - q) * 6) / 2) + 'px)' : '');
      });
      var tg = done ? 1 : 0; if (done) found++;
      sv(r, '--tg', tg); sv(r, '--rg', done ? 1 : cur ? cl(rd * 1.05) : 0);
    });
    if (found > lastFound && sOn && !host.__thQuiet) ping(found); lastFound = found;
    uvn.textContent = found; uvDots.forEach(function (d, k) { d.classList.toggle('on', k < found); });
    if (thFrame) { try { thFrame(p, { found: found, rowY: rowY, hidden: hiddenIdx, cwW: cwW, cwH: cwH, cw: cw, lx: lx, ly: ly, SR: SR }); } catch (x) {} }
    sv(uvc, '--co2', (seg(p, .34, .36) * (1 - seg(p, .57, .6))).toFixed(3));
    utorch.setAttribute('transform', 'translate(' + lx.toFixed(1) + ' ' + (ly - lift).toFixed(1) + ')');
    BG.on = 0;

    /* ---- ข้อ 1: ตัวหนังสือเขียนตัวเอง (.02 – .3) ---- */
    var wN = rowEls.length, wA = .02, wB = .245, wS = (wB - wA) / wN, wf = reduce ? 1 : seg(p, wA, wB) * wN, wi = Math.min(wN - 1, Math.floor(wf));
    rowEls.forEach(function (r, i) { var q = cl(wf - i); sv(r, '--wx', q >= 1 ? '4000px' : (q * (txW[i] + 4)).toFixed(1) + 'px'); });
    var wq = cl(wf - wi), nx = 18 + wq * txW[wi], ny = 20 + rowY[wi] + 22;
    sv(cw, '--nx', nx.toFixed(1) + 'px'); sv(cw, '--ny', ny.toFixed(1) + 'px');
    sv(cw, '--nw', (Math.sin(wq * 60) * 2.2).toFixed(2) + 'px');
    /* v8: เซ็นชื่อฝั่งผู้ให้เช่า (.25 – .285) */
    var sgq = reduce ? 1 : io(seg(p, .25, .285)); sv(sgp, 'stroke-dashoffset', (sgLen * (1 - sgq)).toFixed(1));
    if (sgq > 0 && sgq < 1) {
      var pt = sgp.getPointAtLength(sgLen * sgq), sw = sgI.offsetWidth * .92 / 120, shh = 24 / 30;
      nx = sigRow.offsetLeft + sgI.offsetLeft + sgI.offsetWidth * .04 + pt.x * sw; ny = sigRow.offsetTop + sgI.offsetTop + sgI.offsetHeight + 2 - 24 + pt.y * shh + 12;
      sv(cw, '--nx', nx.toFixed(1) + 'px'); sv(cw, '--ny', ny.toFixed(1) + 'px'); sv(cw, '--nw', '0px');
    }
    sv(sigRow, '--wt', seg(p, .29, .31) * (1 - seg(p, .6, .64)));
    sv(cw, '--no', (seg(p, .015, .03) * (1 - seg(p, .29, .31))).toFixed(3));
    /* ---- ข้อ 3: ตราประทับ "พบความเสี่ยง" (.59 – .66) ---- */
    var sIn = seg(p, .59, .615), sOut = seg(p, .65, .69);
    sv(cw, '--so', (cl(sIn * 3) * (1 - sOut)).toFixed(3)); sv(cw, '--ss', (lerp(2.6, 1, io(sIn)) + sOut * .25).toFixed(3));
    var hit = seg(p, .612, .625), shk = seg(p, .615, .65);
    sv(cw, '--sp', (cl(hit * 4) * (1 - sOut)).toFixed(3)); sv(cw, '--sr', io(hit).toFixed(3));
    sv(cw, '--ko', (hit > 0 ? (1 - shk) * .9 : 0).toFixed(3)); sv(cw, '--ks', (1 + shk * 9).toFixed(2));
    var sa = (1 - shk) * (shk > 0 ? 9 : 0), shx = Math.sin(p * 2400) * sa, shy = Math.cos(p * 3100) * sa * .7;
    sv(st, '--shx', shx.toFixed(2) + 'px'); sv(st, '--shy', shy.toFixed(2) + 'px');
    /* ---- ฉาก 3: สัญญาระเบิดเป็นเส้น (.65 – .81) ---- */
    sv(cw, '--pa', (1 - seg(p, .66, .7)).toFixed(3));
    /* v7: มุมกระดาษม้วนขึ้น แล้วฉีกเป็นแถบ */
    var cu = io(seg(p, .63, .665)); sv(curlEl, '--cs', (cu * Math.min(cwW, cwH) * .32).toFixed(1) + 'px');
    var sb = seg(p, .655, .67);
    var sx = seg(p, .655, .79);
    scrEls.forEach(function (e, k) { var S = SCR[k], q = io(sx); sv(e, 'transform', 'translate(' + (S.x * q).toFixed(1) + 'px,' + (S.y * q + q * q * 120).toFixed(1) + 'px) rotate(' + (S.r * q).toFixed(0) + 'deg) scale(' + (1 + S.z * q) + ')'); sv(e, '--sco', (sx > 0 ? 1 - seg(sx, .55, 1) : 0).toFixed(3)); });
    if (sOn && !tearDone && p > .655 && p < .72) { tear(); tearDone = true; } if (p < .64) tearDone = false;
    var cardF = io(seg(p, .74, .86));
    rowEls.forEach(function (r, i) {
      var F = fly[i];
      if (tgt[i] == null) {
        sv(r, 'transform', 'translate3d(' + F.x * ex + 'px,' + F.y * ex + 'px,' + F.z * ex + 'px) rotateX(' + F.rx * ex + 'deg) rotateZ(' + F.rz * ex + 'deg)');
        sv(r, 'opacity', 1 - seg(ex, .3, .9));
      } else {
        /* แถวเสี่ยง: พุ่งเข้าหากล้อง หมุนนิด ๆ แล้วไปเรียงเป็นการ์ด */
        var pop = Math.sin(Math.PI * ex) * 220, lift = Math.sin(Math.PI * ex) * F.rz * .4;
        var yy = lerp(0, tgt[i], io(seg(p, .7, .85)));
        sv(r, 'transform', 'translate3d(0,' + yy + 'px,' + pop + 'px) rotateZ(' + lift + 'deg)');
        sv(r, 'opacity', 1);
        sv(r, '--rm', seg(p, .6, .66).toFixed(3));
      }
      var kk = risky.indexOf(i), cf = kk < 0 ? cardF : io(seg(p, .74 + kk * .018, .8 + kk * .018));
      var cp = kk < 0 ? 1 : (cf < 1 ? 1 + Math.sin(cf * Math.PI) * .12 : 1);
      sv(r, '--sb', (sb * (kk < 0 ? 1 - seg(ex, .5, .9) : 1 - cf)).toFixed(3));
      sv(r, '--co', cf.toFixed(3)); sv(r, '--io', (1 - cf).toFixed(3)); sv(r, '--cp', (cf * cp).toFixed(3));
    });
    /* ---- ฉาก 4: ผลตรวจ + ปุ่ม (.84 – 1) ---- */
    var ro = seg(p, .83, .88), eo = io(seg(p, .9, .97));
    /* ข้อ 4: ตัวนับ 0 → 5 และยอดเงินเสี่ยง */
    var cn = Math.round(seg(p, .845, .9) * risky.length);
    if (cn !== lastCnt) { if (sOn && cn > lastCnt) tick2(cn); lastCnt = cn; cntEl.textContent = cn; sv(cntEl, '--nb', 1.25); setTimeout(function () { sv(cntEl, '--nb', 1); }, 120); }
    moneyEl.textContent = Math.round(io(seg(p, .85, .92)) * 17000).toLocaleString('en-US');
    SR.getElementById('skip').classList.toggle('off', !(p > .015 && p < .86));
    var scnB = SR.getElementById('scn'); if (scnB) scnB.classList.toggle('off', p > .03);
    sv(st, '--ro', ro.toFixed(3)); sv(st, '--eo', eo.toFixed(3)); sv(st, '--ep', eo > .5 ? 'auto' : 'none');
    var ci = p < .12 ? 0 : p < .3 ? 1 : p < .44 ? 2 : p < .58 ? 3 : 0;
    caps.forEach(function (c) { c.classList.toggle('on', +c.getAttribute('data-c') === ci); });
    dustMode = p < .64 ? 0 : 2;
    /* v11: ชั้นแสง/การ์ดที่โปร่งใสหมด (opacity 0) → ซ่อนจริง ไม่ให้เบราว์เซอร์วาด/ผสมภาพเต็มจอทุกเฟรมโดยมองไม่เห็น */
    var HV = function (el, on) { if (el) sv(el, 'visibility', on ? '' : 'hidden'); };
    HV(VZ.shaft, SH.on > .001); HV(VZ.flash, fl > .001); HV(VZ.dawn, dawn > .001); HV(VZ.beam, uvOn > .001); HV(VZ.uvl, uvOn > .001); HV(VZ.uvs, tIn * uOff > .001);
    rowEls.forEach(function (r, i) { var cd = r.__cd || (r.__cd = r.querySelector('.card')); if (cd) HV(cd, +(r.__sv && r.__sv['--co'] || 0) > .001); });
  }
  function pr() { var tot = host.scrollHeight - host.clientHeight; return tot > 0 ? cl(host.scrollTop / tot) : 0; }
  var tick = false;
  function on() { if (!tick) { tick = true; requestAnimationFrame(function () { tick = false; frame(pr()); }); } }

  /* ---------- ฝุ่นลอยในแสง ---------- */
  var dustFc = 0, cv = SR.getElementById('dust'), cx = cv.getContext('2d'), P = [], dustMode = 0, DPR = Math.min(2, devicePixelRatio || 1);
  function initDust() { cv.width = W * DPR; cv.height = H * DPR; P = []; for (var i = 0; i < 46; i++) P.push({ x: Math.random() * W, y: Math.random() * H, r: .6 + Math.random() * 1.8, v: .1 + Math.random() * .35, a: Math.random() * 6.28 }); }
  function dust() {
    if (!host.offsetParent && getComputedStyle(host).position !== 'fixed') { musicIdle(true); setTimeout(function () { requestAnimationFrame(dust); }, 400); return; }
    /* v7: มีหน้าต่างเปิดทับ (เช็กอิน/ร้านค้า/ล็อกอิน) หรือสลับแอป → พักฉาก ไม่วาดทุกเฟรมอยู่ข้างหลัง */
    if (document.hidden || (window.VCPause && VCPause.on())) { setTimeout(function () { requestAnimationFrame(dust); }, 300); return; }
    musicIdle(document.hidden); eqTick();
    /* v7: ฝุ่นลอยช้ามาก วาดแคนวาสทุก 2 เฟรม (ก้าวละ 2 เท่า ความเร็วเท่าเดิม) — ลดการส่งภาพเต็มจอขึ้นการ์ดจอครึ่งหนึ่ง */
    if (!(dustFc = (dustFc + 1) & (window.VCLite ? 3 : 1))) {
    cx.setTransform(DPR, 0, 0, DPR, 0, 0); cx.clearRect(0, 0, W, H);
    var col = dustMode === 1 ? '200,150,255' : '255,220,160';
    P.forEach(function (q) { q.y -= q.v * 2; q.a += .02; q.x += Math.sin(q.a) * .5; if (q.y < -5) { q.y = H + 5; q.x = Math.random() * W; }
      cx.globalAlpha = (dustMode === 2 ? .25 : .55) * (.5 + .5 * Math.sin(q.a * 2)); cx.fillStyle = 'rgb(' + col + ')'; cx.beginPath(); cx.arc(q.x, q.y, q.r, 0, 6.28); cx.fill(); }); }
    if (SH.on > .01) {
      var t5 = performance.now() * .00004, c5 = shd.children, dx5 = SH.ex - SH.lx, dy5 = SH.ey - SH.ly, L5 = Math.hypot(dx5, dy5);
      for (var j5 = 0; j5 < c5.length; j5++) { var a5 = (t5 * (1 + j5 % 5 * .2) + j5 / c5.length) % 1, o5 = Math.sin(j5 * 7.31) * .85 * lerp(10, SH.w, a5) + Math.sin(performance.now() * .0007 + j5) * 6;
        c5[j5].setAttribute('cx', (SH.lx + dx5 * a5 - dy5 / L5 * o5).toFixed(1)); c5[j5].setAttribute('cy', (SH.ly + dy5 * a5 + dx5 / L5 * o5).toFixed(1)); c5[j5].setAttribute('opacity', (Math.sin(a5 * Math.PI) * .9).toFixed(2)); }
    }
    if (BG.on > .01) {
      var tt0 = performance.now() * .00006, cs2 = udust.children, dxv = BG.bx - BG.hx, dyv = BG.by - BG.hy, L2 = Math.hypot(dxv, dyv), px = -dyv / L2, py = dxv / L2;
      for (var di = 0; di < cs2.length; di++) {
        var a2 = (tt0 * (1 + di % 4 * .35) + di / cs2.length) % 1, off = Math.sin(di * 12.9898) * .9 * lerp(8, BG.ew, a2), wob = Math.sin(performance.now() * .001 + di) * 4;
        cs2[di].setAttribute('cx', (BG.hx + dxv * a2 + px * (off + wob)).toFixed(1)); cs2[di].setAttribute('cy', (BG.hy + dyv * a2 + py * (off + wob)).toFixed(1));
        cs2[di].setAttribute('opacity', (Math.sin(a2 * Math.PI) * .85).toFixed(2));
      }
    }
    /* ฉากขยับเองเบา ๆ ก่อนเลื่อน: กล้องโยก + แสงโคมไฟกะพริบอุ่น */
    var t = performance.now(), amp = 1 - seg(lastP < 0 ? 0 : lastP, .04, .26);
    /* v7 ลื่นขึ้น: เขียน transform/opacity ตรงที่ตัวเอง (เดิมตั้งตัวแปร CSS บน .cam ทุกเฟรม → ทุกชิ้นในฉากคำนวณสไตล์ใหม่ทุกเฟรม) */
    var tf = 'translate(calc(' + (Math.sin(t * .00042) * 7 * amp).toFixed(2) + 'px + var(--shx,0px)),calc(' + (Math.cos(t * .00031) * 5 * amp).toFixed(2) + 'px + var(--shy,0px))) rotate(' + (Math.sin(t * .00023) * .45 * amp).toFixed(3) + 'deg) scale(1.03)';
    if (tf !== camTf) { camTf = tf; cam.style.transform = tf; }
    var fk = .93 + .05 * Math.sin(t * .0031) + .02 * Math.sin(t * .0173), po = (lampL * fk).toFixed(3);
    if (poolEl && po !== poolOp) { poolOp = po; poolEl.style.opacity = po; }
    if (!reduce) requestAnimationFrame(dust);
  }

  function boot() {
    if (!host.offsetParent) return;
    layout(); initDust(); lastP = -1;
    if (reduce) { frame(.97); dust(); return; }
    frame(pr());
  }
  /* ข้อ 6: ข้าม + ดูอีกรอบ (เล่นอัตโนมัติ) */
  function endY() { return (host.scrollHeight - host.clientHeight) * .975; }
  var play = 0;
  function stopPlay() { if (play) { cancelAnimationFrame(play); play = 0; R.classList.remove('playing'); } }
  SR.getElementById('skip').addEventListener('click', function () { stopPlay(); host.scrollTo(0, endY()); });
  SR.getElementById('again').addEventListener('click', function () {
    stopPlay(); host.scrollTo(0, 0); R.classList.add('playing');
    var y0 = 0, y1 = endY(), dur = 9000, t0 = performance.now();
    function stepP(now) { var k = cl((now - t0) / dur); host.scrollTo(0, y0 + (y1 - y0) * k); if (k < 1) play = requestAnimationFrame(stepP); else { play = 0; R.classList.remove('playing'); } }
    play = requestAnimationFrame(stepP);
  });
  ['wheel', 'touchstart', 'keydown'].forEach(function (e) { host.addEventListener(e, stopPlay, { passive: true }); });

  /* v20: ปุ่มเปลี่ยนฉาก — แผงเป็น "กลุ่มฉาก" (กลุ่มที่มีหลายฉาก = โฟลเดอร์ กดแล้วเห็นฉากข้างใน)
     เพิ่มธีมใหม่: ใส่ใน TH (ชื่อ/คำอธิบาย/ไอคอน) แล้วใส่ id ลงกลุ่มใน GR (หรือสร้างกลุ่มใหม่) · ไฟล์ hero-theme-<id>.js + ok{} ใน index.html */
  (function () {
    var TH = {
      classic: ['ออริจินอล', 'โต๊ะไม้ใต้โคมไฟ', '🪵'], morning: ['แดดเช้า', 'แสงลอดมู่ลี่', '☀️'], night: ['คืนฝนตก', 'ฝนพรำนอกหน้าต่าง', '🌧'], newyear: ['ปีใหม่', 'ไฟประดับ พลุ', '✨'],
      noir: ['นักสืบ', 'บอร์ดสืบสวนขาวดำ', '🕵️'], paper: ['งานกระดาษ', 'กระดาษตัดซ้อนชั้น', '✂️']
    };
    var GR = [
      { id: 'auto', name: 'อัตโนมัติ', desc: 'เปลี่ยนตามเวลา' },
      { id: 'g-classic', name: 'คลาสสิก', desc: 'โต๊ะไม้ใต้โคมไฟ', items: ['classic', 'morning', 'night', 'newyear'] },
      { id: 'g-noir', items: ['noir'] },
      { id: 'g-paper', items: ['paper'] },
      { id: 'random', name: 'สุ่มฉาก', desc: 'ลุ้นว่าจะได้อะไร' }
    ];
    var ALL = Object.keys(TH);
    var btn = SR.getElementById('scn'), ico = SR.getElementById('scni'), pn = SR.getElementById('scp'), list = SR.getElementById('scpl'), ttlE = SR.getElementById('scpt'), sub = SR.getElementById('scps'), cv = SR.getElementById('scv'), bk = SR.getElementById('scpb');
    var H = document.documentElement, cur = H.getAttribute('data-htheme') || 'classic', mode = H.getAttribute('data-htmode') || 'auto';
    ico.textContent = (TH[cur] || [])[2] || '🎬';
    var nowTxt = 'ตอนนี้: ' + (TH[cur] || ['?'])[0] + (mode === 'pick' ? ' (เลือกเอง) · เว็บจำไว้ให้' : ' (อัตโนมัติตามเวลา)');
    function thumb(id) { return '<span class="tb t-' + id + '">' + (id === 'noir' ? '<i></i><i></i><i></i>' : '') + '</span>'; }
    function card(o) { /* o: {t, name, desc, on, inner, cnt, now} */
      return '<button type="button" class="sc-c' + (o.on ? ' cur' : '') + '" data-t="' + o.t + '"><span class="tb ' + (o.cls || ('t-' + o.t)) + '">' + (o.inner || '') + (o.cnt ? '<em class="cnt">' + o.cnt + '</em>' : '') + '</span><b>' + o.name + '</b><small>' + o.desc + '</small>' + (o.now ? '<span class="now">' + o.now + '</span>' : '') + '</button>';
    }
    function thInner(id) { return id === 'noir' ? '<i></i><i></i><i></i>' : ''; }
    function showTop(dir) {
      pn.classList.remove('sub'); ttlE.textContent = 'เลือกฉากหน้าปก'; sub.textContent = nowTxt;
      list.innerHTML = GR.map(function (g) {
        if (g.id === 'auto') return card({ t: 'auto', name: g.name, desc: g.desc, on: mode !== 'pick' });
        if (g.id === 'random') return card({ t: 'random', name: g.name, desc: g.desc });
        if (g.items.length === 1) { var id = g.items[0]; return card({ t: id, name: TH[id][0], desc: TH[id][1], on: mode === 'pick' && cur === id, inner: thInner(id) }); }
        var inG = g.items.indexOf(cur) > -1;
        return card({ t: g.id, cls: 't-grp', name: g.name, desc: g.desc, cnt: g.items.length + ' ฉาก', on: mode === 'pick' && inG, now: inG ? 'ตอนนี้: ' + TH[cur][0] : '',
          inner: g.items.slice(0, 3).map(function (id) { return '<span class="t-' + id + '">' + thInner(id) + '</span>'; }).join('') });
      }).join('');
      anim(dir || ''); return list;
    }
    function showGroup(g) {
      pn.classList.add('sub'); ttlE.textContent = g.name; sub.textContent = g.desc + ' · ' + g.items.length + ' ฉาก';
      list.innerHTML = g.items.map(function (id) { return card({ t: id, name: TH[id][0], desc: TH[id][1], on: mode === 'pick' && cur === id, inner: thInner(id) }); }).join('');
      anim('in'); setTimeout(function () { foc(list.querySelector('.cur') || list.firstChild); }, 30);
    }
    function anim(c) { list.classList.remove('in', 'out'); if (!c) return; void list.offsetWidth; list.classList.add(c); }
    /* v24: โฟกัสการ์ดโดยไม่ให้เบราว์เซอร์เลื่อนฉากหลังไปด้านข้าง (เดิม focus/scrollIntoView ทำให้ #st เลื่อนซ้าย เห็นธีมอื่นโผล่ขอบขวา) */
    var stg = SR.getElementById('st');
    function unshift() { if (stg && stg.scrollLeft) stg.scrollLeft = 0; }
    if (stg) stg.addEventListener('scroll', unshift, { passive: true });
    function foc(c) { if (!c) return; try { c.focus({ preventScroll: true }); } catch (e) { c.focus(); } if (list.scrollWidth > list.clientWidth) { var lr = list.getBoundingClientRect(), cr = c.getBoundingClientRect(); list.scrollLeft += (cr.left - lr.left) - (lr.width - cr.width) / 2; } unshift(); }
    function open() { showTop(); pn.classList.add('on'); var c = list.querySelector('.cur') || list.firstChild; setTimeout(function () { foc(c); }, 60); }
    function close() { pn.classList.remove('on'); try { btn.focus({ preventScroll: true }); } catch (e) { btn.focus(); } unshift(); }
    btn.addEventListener('click', open);
    SR.getElementById('scpx').addEventListener('click', close);
    bk.addEventListener('click', function () { showTop('out'); foc(list.querySelector('.cur') || list.firstChild); });
    pn.addEventListener('click', function (e) { if (e.target === pn) close(); });
    pn.addEventListener('keydown', function (e) { if (e.key === 'Escape') { if (pn.classList.contains('sub')) bk.click(); else close(); } });
    function prefetchTheme(t) {
      var cb = null, fin = false; function done() { if (fin) return; fin = true; if (cb) cb(); }
      if (!TH[t] || t === 'classic' || !window.fetch || !window.__vchThV) fin = true;
      else { try { fetch('hero-theme-' + t + '.js?v=' + window.__vchThV, { credentials: 'same-origin' }).then(function (r) { return r.text(); }).then(done, done); } catch (x) { fin = true; } setTimeout(done, t === 'noir' || t === 'night' ? 8000 : 4000); }
      return function (f) { cb = f; if (fin) f(); };
    }
    function curtain(t, done) {
      /* v26: ฉากนักสืบใช้ม่านแฟ้มคดีของหน้าเว็บ (#vcNsw ใน index.html) ซึ่งอยู่ต่อข้ามการรีโหลดได้ */
      if (t === 'night' && window.__vcRswShow) { try { window.__vcRswShow(); setTimeout(done, reduce ? 50 : 1300); return; } catch (x) {} }
      if (t === 'paper' && window.__vcPswShow) { try { window.__vcPswShow(); setTimeout(done, reduce ? 50 : 700); return; } catch (x) {} }
      if (t === 'noir' && window.__vcNswShow) { try { window.__vcNswShow(); setTimeout(done, reduce ? 50 : 1250); return; } catch (x) {} }
      var html = t === 'noir' ? Array.apply(null, Array(10)).map(function (_, i) { return '<i style="top:' + (i * 10) + '%;animation-delay:' + (i * .035).toFixed(3) + 's"></i>'; }).join('') + '<b></b><u></u>' : t === 'paper' ? '<i></i><i></i>' : t === 'morning' ? Array.apply(null, Array(12)).map(function (_, i) { return '<i style="top:' + (i * 100 / 12).toFixed(3) + '%;animation-delay:' + (i * .03).toFixed(2) + 's"></i>'; }).join('') : '';
      cv.className = 'scv on scv-' + (TH[t] ? t : 'dark'); cv.innerHTML = html;
      if (t === 'noir') {
        var u = cv.querySelector('u'), L1 = 'แฟ้มคดีหมายเลข 0421', k = 0;
        if (u && !reduce) setTimeout(function tw() { if (!u.isConnected) return; u.textContent = L1.slice(0, ++k); if (k < L1.length) setTimeout(tw, 38); }, 560); else if (u) u.textContent = L1;
        try { if (localStorage.getItem('vc_sfx') === '1') { var AC = window.AudioContext || window.webkitAudioContext, a = new AC(), n0 = a.currentTime;
          for (var j = 0; j < 9; j++) { var o = a.createOscillator(), g = a.createGain(), tt = n0 + j * .035; o.type = 'square'; o.frequency.value = 180 + Math.random() * 90; g.gain.setValueAtTime(.025, tt); g.gain.exponentialRampToValueAtTime(.001, tt + .05); o.connect(g); g.connect(a.destination); o.start(tt); o.stop(tt + .06); } } } catch (x) {}
      }
      setTimeout(done, reduce ? 50 : 800);
    }
    /* v25: แตะการ์ดฉาก → เริ่มโหลดไฟล์ฉากทันทีตั้งแต่นิ้วแตะ (ก่อนปล่อยนิ้ว) */
    var warmed = {};
    list.addEventListener('pointerdown', function (e) {
      var c = e.target.closest && e.target.closest('.sc-c'); if (!c) return; var t = c.getAttribute('data-t');
      if (TH[t] && t !== 'classic' && !warmed[t] && window.fetch && window.__vchThV) { warmed[t] = 1; try { fetch('hero-theme-' + t + '.js?v=' + window.__vchThV, { credentials: 'same-origin' }).catch(function () {}); } catch (x) {} }
    }, { passive: true });
    list.addEventListener('click', function (e) {
      var c = e.target.closest && e.target.closest('.sc-c'); if (!c) return;
      var t = c.getAttribute('data-t'), go = t;
      var g = GR.filter(function (x) { return x.id === t; })[0];
      if (g && g.items && g.items.length > 1) { showGroup(g); return; }
      try {
        if (t === 'auto') { localStorage.removeItem('vc_ht_pick'); sessionStorage.removeItem('vc_ht'); go = 'dark'; }
        else {
          if (t === 'random') { var pool = ALL.filter(function (x) { return x !== cur; }); go = pool[Math.floor(Math.random() * pool.length)]; }
          localStorage.setItem('vc_ht_pick', go); sessionStorage.setItem('vc_ht', go);
        }
      } catch (x) {}
      if (t !== 'auto' && t !== 'random' && go === cur && mode === 'pick') { close(); return; }
      pn.classList.remove('on');
      /* v22: ระหว่างม่านปิด โหลดไฟล์ธีมใหม่เก็บไว้ก่อน → หลังรีโหลดขึ้นฉากใหม่ทันที (รอไม่เกิน 4 วิ) */
      var pf = prefetchTheme(go), cd = false, ready = false;
      function goNow() { if (!cd || !ready) return; try { if (go === 'noir') sessionStorage.setItem('vc_nsw', String(Date.now())); if (go === 'night') sessionStorage.setItem('vc_rsw', String(Date.now())); if (go === 'paper') sessionStorage.setItem('vc_psw', String(Date.now())); } catch (x) {} try { var u = new URL(location.href); u.searchParams.delete('theme'); history.replaceState(history.state, '', u.pathname + u.search + u.hash); } catch (x) {} location.reload(); }
      pf(function () { ready = true; goNow(); });
      curtain(go, function () { cd = true; goNow(); });
    });
    window.__vchScn = btn;
  })();
  /* v16: ธีมหน้าปก — ไฟล์ hero-theme-*.js ลงทะเบียนไว้ที่ window.VCHT[ชื่อธีม] */
  var thFrame = null;
  function applyTheme() {
    var TH = document.documentElement.getAttribute('data-htheme'), t = TH && window.VCHT && window.VCHT[TH];
    if (!t || host.__th) return;
    host.__th = TH; host.setAttribute('data-th', TH);
    if (t.css) { var s = document.createElement('style'); s.textContent = t.css; SR.appendChild(s); }
    if (t.cam) { var c = document.createElement('div'); c.innerHTML = t.cam; [].slice.call(c.children).forEach(function (e) { cam.appendChild(e); if (e.matches('.L[data-k]')) objs.push(e); }); }
    if (t.stage) { var dv = document.createElement('div'); dv.className = 'thm' + (document.documentElement.classList.contains('vch-on') ? ' in' : ''); dv.setAttribute('aria-hidden', 'true'); dv.innerHTML = t.stage; st.insertBefore(dv, cam.nextSibling); }
    if (t.end) { var de = document.createElement('div'); de.className = 'thm-end'; de.setAttribute('aria-hidden', 'true'); de.innerHTML = t.end; st.insertBefore(de, cam.nextSibling); }
    if (t.frame) thFrame = t.frame;
    if (t.music && t.music.title) { var mt = SR.querySelector('.snd .t1x'); if (mt) mt.textContent = t.music.title; }
    if (t.tap) {
      /* แตะโต๊ะตอนอยู่หน้าปก → ลูกเล่นของธีม (ไม่นับปุ่ม/ลิงก์) */
      SR.addEventListener('click', function (e) {
        if (pr() > .1 || (e.target.closest && e.target.closest('button,a,.snd,.skip,.ttx'))) return;
        var lay = SR.querySelector('.thm'), r = st.getBoundingClientRect(); if (!lay) return;
        try { t.tap(e.clientX - r.left, e.clientY - r.top, lay); } catch (x) {}
      });
    }
    if (t.init) { try { t.init(SR, host); } catch (e) {} }
    if (W) boot();
    if (window.__vchReveal) window.__vchReveal();
    if (window.__vcNswOpen) requestAnimationFrame(function () { requestAnimationFrame(window.__vcNswOpen); });
    if (window.__vcRswOpen) requestAnimationFrame(function () { requestAnimationFrame(window.__vcRswOpen); });
    if (window.__vcPswOpen) requestAnimationFrame(function () { requestAnimationFrame(window.__vcPswOpen); });
  }
  window.__vchApply = applyTheme; window.__vchBoot = function () { boot(); };
  applyTheme();
  host.addEventListener('scroll', on, { passive: true });
  /* v28: resize ปลอม (ตอนสลับหน้า) ไม่ต้องคำนวณฉากทันที — เลื่อนไปหลังเฟรมแรก กดแล้วหน้าใหม่ขึ้นก่อน */
  var rzT = 0, rzW = innerWidth, rzH = innerHeight;
  addEventListener('resize', function (e) {
    var same = innerWidth === rzW && innerHeight === rzH; rzW = innerWidth; rzH = innerHeight;
    clearTimeout(rzT); rzT = setTimeout(function () { requestAnimationFrame(boot); }, (e && e.isTrusted === false && same) ? 180 : 60);
  });
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(boot);
  boot(); if (!reduce) requestAnimationFrame(dust);

  }
  /* v11: ถ้า <main> กับส่วนหัวเดิมถูกอ่านแล้ว (สคริปต์นี้วางต่อท้ายส่วนหัวใน index.html) ขึ้นปกทันที ไม่ต้องรอ DOMContentLoaded */
  if (document.readyState !== 'loading' || document.querySelector('main > .hero')) mount(); else document.addEventListener('DOMContentLoaded', mount);
})();
