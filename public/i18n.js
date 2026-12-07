/* i18n.js (ตัวเบา): โหมดไทยใช้แค่ปุ่มสลับภาษา · ถ้าผู้ใช้เลือกอังกฤษ/จีน ค่อยโหลดพจนานุกรมเต็ม i18n-full.js (ต้นฉบับเต็มอยู่ไฟล์นั้น แก้คำแปลที่นั่น)
   คนไทยส่วนใหญ่จึงไม่ต้องโหลด/อ่านพจนานุกรม ~180 KB */
(function(){var L='th';try{var s=localStorage.getItem('vc_lang');if(s==='en'||s==='zh')L=s;var q=/[?&]lang=(en|th|zh)\b/.exec(location.search);if(q)L=q[1]}catch(e){}if(L!=='th'){window.__vcI18nFull=1;document.write('<script src="i18n-full.js?v=1"><\/script>')}})();
/* ===== ภาษาอังกฤษ (i18n) — v1 =====
   - เลือกภาษาเก็บไว้ที่ localStorage 'vc_lang' ('th' ค่าเริ่มต้น / 'en' / 'zh' จีนตัวย่อ)
   - v2: ภาษาจีน = พจนานุกรมไทย→อังกฤษ แล้วแปลงอังกฤษ→จีนด้วย ZH (+ ZO สำหรับคำที่ต้องแปลต่างจากอังกฤษ)
   - โหมดไทย: ไม่ทำอะไรเลย (ไม่แตะหน้าเว็บ)
   - โหมดอังกฤษ: แปลข้อความบนหน้าเว็บด้วยพจนานุกรม (ตรงทั้งข้อความ หรือแบบแม่แบบตัวเลข {0} {1})
     ตามติดข้อความที่สคริปต์อื่นสร้างทีหลังด้วย MutationObserver · แปล placeholder / aria-label / title / alt ด้วย
   - ส่ง header x-vc-lang: en ไปกับคำขอ /api/ → เซิร์ฟเวอร์ให้ AI เขียนผลตรวจ/คำตอบเป็นภาษาอังกฤษ
   - ปุ่มสลับภาษา: ปุ่ม TH/EN บนแถบด้านบน + แถว "ภาษา" ในแผงการแสดงผล (สลับแล้วโหลดหน้าใหม่)
   ข้อความที่ยังไม่มีคำแปลจะถูกเก็บไว้ใน window.__vcMissing (ไว้เติมพจนานุกรมรอบหน้า) */
(function () {
  'use strict';
  if (window.__vcI18nFull) return;   /* อังกฤษ/จีน: i18n-full.js ทำทั้งหมดเอง */
  var LANG = 'th';
  var OKL = { th: 1, en: 1, zh: 1 };
  try { var sv = localStorage.getItem('vc_lang'); LANG = OKL[sv] ? sv : 'th'; } catch (e) {}
  /* ?lang=en|th ในลิงก์ (ใช้ตอนสลับภาษา) มีผลเหนือค่าที่จำไว้ แล้วลบออกจากแถบที่อยู่ */
  try {
    var qm = /[?&]lang=(en|th|zh)\b/.exec(location.search);
    if (qm) {
      LANG = qm[1]; localStorage.setItem('vc_lang', LANG);
      var q = location.search.replace(/([?&])lang=(en|th|zh)(&|$)/, function (m, a, b, c) { return c ? a : ''; }).replace(/([?&])_l=\d+(&|$)/, function (m, a, c) { return c ? a : ''; }).replace(/[?&]$/, '');
      history.replaceState(history.state, '', location.pathname + q + location.hash);
    }
  } catch (e) {}
  var root = document.documentElement;
  root.setAttribute('data-lang', LANG);
  /* สไตล์ของปุ่มสลับภาษา (ฝังไว้ในไฟล์นี้ ไม่ต้องมีไฟล์ CSS เพิ่ม) */
  var css = document.createElement('style');
  css.textContent =
    '.vc-lang{appearance:none;cursor:pointer;display:inline-flex;align-items:center;gap:0;padding:3px;margin:0 8px 0 auto;border-radius:99px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.05);font:600 11.5px/1 Prompt,system-ui,sans-serif;letter-spacing:.04em;flex:none}' +
    '.vc-lang span{padding:5px 8px;border-radius:99px;color:rgba(236,233,226,.55);transition:background-color .2s,color .2s}' +
    '.vc-lang span.is-on{background:linear-gradient(180deg,#f1c46a,#d6a447);color:#1c1408}' +
    '#dispPanel .vds-seg2{grid-template-columns:1fr 1fr !important}' +
    "html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .acct-menu::before{content:\"设置\" !important}html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .wallet-card-num small::after{content:\"点数\" !important}html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .pane[data-pane=\"services\"]::after{content:\"显示你账户中剩余的点数\" !important}html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .acct-info::after{content:\"✓ 账户信息\" !important}html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .wallet-total.has-credit .wallet-total-label::after{content:\"可用\" !important}html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .wallet-rows dd::after{content:\"可用次数\" !important}html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .wallet-total::after{content:\"所有类型点数合计\" !important}html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .cred-card .acct-info::after{content:\"✓ 已登录\" !important}html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authCard:has(#authLoggedIn:not([hidden])) .sheet-head h2::after{content:\"我的账户\" !important}html[data-lang=zh][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .acct-info::after{content:\"已登录\" !important}html[data-lang=zh] #authLoggedIn .cred-card .acct-info::after{content:\"✓ 已登录\" !important}html[data-lang=zh] .vsl-item::after{content:\"查看合同 ›\" !important}html[data-lang=zh].vc-art[data-view=\"desk\"][data-desk=\"check\"] #checkCard .credit-chip:not(.is-zero) b::after{content:\" 点\" !important}html[data-lang=zh] body[data-sheet=\"acct\"] #authCard .sheet-head .acct-label::after{content:\"已登录\" !important}html[data-lang=zh].vc-art[data-view=\"desk\"][data-desk=\"check\"] #checkCard:has(.ta-wrap:not(.vc-has)) #checkBtn:disabled::after{content:\"先在上方粘贴合同，再点检查\" !important}html[data-lang=zh].vc-art article.rpt.vc-m3 .ix-row.vc-swiping::after,html[data-lang=zh].vc-art article.rpt.vc-m3 .ix-row.vc-sw-back::after{content:\"✓ 已读\" !important}html[data-lang=zh].vc-art article.rpt.vc-m > .gloss .gl-title p::after{content:\" · 点击查看完整说明\" !important}html[data-lang=zh].vc-art .vc-sum .vc-sum-hd .vc-sum-meta .vc-type-chg::before{content:\"识别的类型 · \" !important}html[data-lang=zh] .hxs::before{content:\"签名\" !important}html[data-lang=zh] .vsl.fix-on .vsl-doc::before{content:\"绿色文字 = 签字前建议要求修改的措辞 · 并非法律意见\" !important}html[data-lang=zh].vc-gin::before{content:\"登录\" !important}html[data-lang=zh] #resultCard .empty::after{content:\"在左侧粘贴合同后点检查，结果会显示在这里\" !important}html[data-lang=zh] #authLoggedIn .acct-menu::before{content:\"设置\" !important}html[data-lang=zh] #authLoggedIn .wallet-card-num small::after{content:\"点数\" !important}html[data-lang=zh] #authLoggedIn .pane[data-pane=\"services\"]::after{content:\"显示你账户中剩余的点数\" !important}html[data-lang=zh] #authLoggedIn .acct-info::after{content:\"✓ 账户信息\" !important}html[data-lang=zh] #authLoggedIn .wallet-total.has-credit .wallet-total-label::after{content:\"可用\" !important}html[data-lang=zh] #authLoggedIn .wallet-rows dd::after{content:\"可用次数\" !important}html[data-lang=zh] #authLoggedIn .wallet-total::after{content:\"所有类型点数合计\" !important}" +
    '#authLoggedIn #dispPanel .vds-seg2 button b{font-size:16px !important}' +
    'html:not([data-lang=th]).i18n-wait body{opacity:0}' +
    '.vc-lnote{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:center;justify-content:center;padding:20px;background:rgba(0,0,0,0);-webkit-backdrop-filter:blur(0);backdrop-filter:blur(0);transition:background-color .26s,backdrop-filter .26s,-webkit-backdrop-filter .26s}' +
    '.vc-lnote.is-in{background:rgba(0,0,0,.62);-webkit-backdrop-filter:blur(5px);backdrop-filter:blur(5px)}' +
    '.vc-ln-card{position:relative;width:min(420px,100%);padding:22px 20px 18px;border-radius:22px;background:linear-gradient(180deg,#1b1c21,#141519);border:1px solid rgba(241,196,106,.22);box-shadow:0 30px 70px -24px rgba(0,0,0,.95),inset 0 1px 0 rgba(255,255,255,.05);color:#ece9e2;opacity:0;transform:translateY(14px) scale(.97);transition:transform .32s cubic-bezier(.2,.8,.2,1),opacity .26s}' +
    '.vc-lnote.is-in .vc-ln-card{opacity:1;transform:none}' +
    '.vc-ln-grab{display:none}' +
    '.vc-ln-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}' +
    '.vc-ln-badge{width:42px;height:42px;border-radius:50%;display:grid;place-items:center;color:#f1c46a;background:radial-gradient(circle at 35% 30%,rgba(241,196,106,.28),rgba(241,196,106,.08));box-shadow:inset 0 0 0 1px rgba(241,196,106,.35)}' +
    '.vc-ln-badge svg{width:21px;height:21px}' +
    '.vc-ln-sw{display:flex;align-items:center;gap:6px;padding:5px;border-radius:99px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}' +
    '.vc-ln-sw b{min-width:34px;padding:5px 8px;border-radius:99px;text-align:center;font-size:12px;font-weight:700;letter-spacing:.06em}' +
    '.vc-ln-sw .is-from{color:rgba(236,233,226,.55)}' +
    '.vc-ln-sw .is-to{color:#1c1408;background:linear-gradient(180deg,#f1c46a,#d6a447)}' +
    '.vc-ln-sw i{display:grid;color:#f1c46a}.vc-ln-sw i svg{width:15px;height:15px}' +
    '@media (prefers-reduced-motion:no-preference){.vc-lnote.is-in .vc-ln-sw i{animation:vcLnArrow 1.6s ease-in-out .3s infinite}.vc-lnote.is-in .vc-ln-sw .is-to{animation:vcLnPop .5s cubic-bezier(.3,1.5,.5,1) .25s both}}' +
    '@keyframes vcLnArrow{50%{transform:translateX(3px)}}@keyframes vcLnPop{from{transform:scale(.6);opacity:0}}' +
    '.vc-ln-title{font-size:19px;font-weight:700;line-height:1.3;margin:0 0 14px}' +
    '.vc-ln-title small{display:block;margin-top:2px;font-size:13px;font-weight:500;color:rgba(236,233,226,.5)}' +
    '.vc-ln-list{list-style:none;margin:0;padding:4px 0;border-top:1px solid rgba(255,255,255,.07)}' +
    '.vc-ln-list li{display:flex;gap:12px;align-items:flex-start;padding:11px 0;border-bottom:1px solid rgba(255,255,255,.07)}' +
    '.vc-ln-ic{flex:none;width:34px;height:34px;border-radius:10px;display:grid;place-items:center;color:#f1c46a;background:rgba(241,196,106,.1);box-shadow:inset 0 0 0 1px rgba(241,196,106,.22)}' +
    '.vc-ln-list b{display:block;font-size:14.5px;font-weight:600;line-height:1.45;color:#ece9e2}' +
    '.vc-ln-list small{display:block;margin-top:2px;font-size:12.5px;line-height:1.4;color:rgba(236,233,226,.5)}' +
    '.vc-ln-acts{display:flex;gap:10px;margin-top:16px}' +
    '.vc-ln-acts button{position:relative;flex:1;min-height:48px;padding:8px 12px;border-radius:14px;font-size:14px;font-weight:600;line-height:1.2;white-space:nowrap;cursor:pointer;overflow:hidden;outline:none;-webkit-tap-highlight-color:transparent}' +
    '.vc-ln-acts button:focus{outline:none !important;box-shadow:none !important}' +
    '.vc-ln-acts button:focus-visible{outline:2px solid #f1c46a !important;outline-offset:2px}' +
    '.vc-ln-no{flex:.8 !important;background:transparent;border:1px solid rgba(255,255,255,.16);color:#ece9e2}' +
    '.vc-ln-ok{border:0;background:rgba(241,196,106,.16);color:rgba(28,20,8,.85);transition:transform .15s}' +
    '.vc-ln-ok span{position:relative;z-index:1;color:#fbefd2;text-shadow:0 1px 2px rgba(0,0,0,.45);transition:color .2s,text-shadow .2s}' +
    '.vc-ln-ok:not(:disabled) span,.vc-ln-ok.is-ready span{text-shadow:none}' +
    '.vc-ln-fill{position:absolute;inset:0;width:0;background:linear-gradient(180deg,#f1c46a,#d6a447)}' +
    '.vc-lnote.is-in .vc-ln-fill{animation:vcLnFill 3s linear forwards}' +
    '@keyframes vcLnFill{to{width:100%}}' +
    '.vc-ln-ok:not(:disabled) span,.vc-ln-ok.is-ready span{color:#1c1408}' +
    '.vc-ln-ok.is-ready{box-shadow:0 8px 20px -10px rgba(241,196,106,.8) !important}' +
    '.vc-ln-ok.is-ready:active{transform:scale(.97)}' +
    '.vc-ln-ok:disabled{cursor:wait}' +
    /* มือถือ: เลื่อนขึ้นจากด้านล่าง */
    '@media (max-width:600px){.vc-lnote{align-items:flex-end;padding:0}' +
      '.vc-ln-card{width:100%;border-radius:24px 24px 0 0;border-bottom:0;padding:10px 18px calc(18px + env(safe-area-inset-bottom));transform:translateY(100%);opacity:1;transition:transform .34s cubic-bezier(.2,.8,.2,1)}' +
      '.vc-lnote.is-in .vc-ln-card{transform:none}' +
      '.vc-ln-grab{display:block;width:40px;height:4px;margin:0 auto 12px;border-radius:99px;background:rgba(255,255,255,.18)}}' +
    '.vc-lnote.is-out .vc-ln-card{transform:translateY(24px);opacity:0}' +
    '@media (max-width:600px){.vc-lnote.is-out .vc-ln-card{transform:translateY(100%);opacity:1}}' +
    '.vc-why{display:block;margin:6px 0 3px;font:500 11px/1.4 Prompt,system-ui,sans-serif;letter-spacing:.02em;color:rgba(241,196,106,.75)}' +
    '.vc-why:not(.vc-why-d)::before{content:"❝ ";opacity:.8}' +
    '.vc-why-d{margin:0 0 10px;padding:7px 10px;border-radius:9px;background:rgba(241,196,106,.07);border:1px dashed rgba(241,196,106,.3)}' +
    '.vc-lang-legal{margin:10px 0 0;padding:9px 12px;border-radius:10px;border:1px dashed rgba(241,196,106,.35);background:rgba(241,196,106,.06);color:rgba(236,233,226,.78);font:400 12.5px/1.5 Prompt,system-ui,sans-serif;text-align:left}' +
    'html:not([data-lang=th]) body{transition:opacity .15s}' +
    '.vc-lang{gap:5px !important;padding:6px 10px !important;color:#ece9e2}.vc-lang svg{width:14px;height:14px;opacity:.8}.vc-lang b{font-weight:700;letter-spacing:.04em}.vc-lang i{font-style:normal;opacity:.6;font-size:9px}' +
    '.vc-lmenu{position:fixed;z-index:2147482000;min-width:168px;padding:6px;border-radius:14px;background:#1b1c21;border:1px solid rgba(255,255,255,.1);box-shadow:0 20px 40px -14px rgba(0,0,0,.9);opacity:0;transform:translateY(-6px) scale(.98);transition:opacity .18s,transform .18s}' +
    '.vc-lmenu.is-in{opacity:1;transform:none}' +
    '.vc-lmenu button{display:flex;align-items:center;gap:10px;width:100%;padding:10px 11px;border:0;border-radius:10px;background:none;color:#ece9e2;font:500 14px/1.2 Prompt,system-ui,sans-serif;cursor:pointer;text-align:left}' +
    '.vc-lmenu button:hover{background:rgba(255,255,255,.06)}' +
    '.vc-lmenu button b{min-width:30px;padding:3px 0;border-radius:6px;text-align:center;font-size:11px;letter-spacing:.04em;background:rgba(255,255,255,.08)}' +
    '.vc-lmenu button.is-on b{background:linear-gradient(180deg,#f1c46a,#d6a447);color:#1c1408}' +
    '.vc-lmenu button.is-on::after{content:"✓";margin-left:auto;color:#f1c46a}' +
    '#dispPanel .vds-seg3{grid-template-columns:repeat(3,1fr) !important}' +
    '@media (max-width:480px){.vc-lang{margin:0 2px 0 auto !important;font-size:10.5px;padding:5px 7px !important;gap:3px !important}.vc-lang i{display:none}.vc-lang svg{width:13px !important;height:13px !important}html[data-lang=th] .vc-lang b{display:none}html[data-lang=th] .vc-lang{padding:7px !important}html[data-lang=th] .vc-lang svg{width:16px !important;height:16px !important;opacity:.9}}' +
    /* หัวข้อใหญ่หน้าแรก: ภาษาอังกฤษยาวกว่า ย่อให้พอดีจอ */
    'html[data-lang=en] #heroTitle{font-size:clamp(34px,9.6vw,92px) !important;line-height:1.02 !important;letter-spacing:-.02em}' +
    '@media (min-width:768px){html[data-lang=en] #heroTitle{font-size:clamp(44px,4.6vw,68px) !important}}' +
    /* ข้อความที่มาจาก CSS (::before/::after) */
    "html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .acct-menu::before{content:\"Settings\" !important}html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .wallet-card-num small::after{content:\"Credits\" !important}html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .pane[data-pane=\"services\"]::after{content:\"Shows the credits left on your account\" !important}html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .acct-info::after{content:\"✓ Account details\" !important}html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .wallet-total.has-credit .wallet-total-label::after{content:\"Ready\" !important}html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .wallet-rows dd::after{content:\"Checks available\" !important}html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .wallet-total::after{content:\"Total of all credit types\" !important}html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .cred-card .acct-info::after{content:\"✓ Logged in\" !important}html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authCard:has(#authLoggedIn:not([hidden])) .sheet-head h2::after{content:\"My account\" !important}html[data-lang=en][data-view=\"desk\"][data-desk=\"acct\"] #authLoggedIn .acct-info::after{content:\"Logged in\" !important}html[data-lang=en] #authLoggedIn .cred-card .acct-info::after{content:\"✓ Logged in\" !important}html[data-lang=en] .vsl-item::after{content:\"View contract ›\" !important}html[data-lang=en].vc-art[data-view=\"desk\"][data-desk=\"check\"] #checkCard .credit-chip:not(.is-zero) b::after{content:\" credits\" !important}html[data-lang=en] body[data-sheet=\"acct\"] #authCard .sheet-head .acct-label::after{content:\"Logged in\" !important}html[data-lang=en].vc-art[data-view=\"desk\"][data-desk=\"check\"] #checkCard:has(.ta-wrap:not(.vc-has)) #checkBtn:disabled::after{content:\"Paste a contract above, then press Check\" !important}html[data-lang=en].vc-art article.rpt.vc-m3 .ix-row.vc-swiping::after,html[data-lang=en].vc-art article.rpt.vc-m3 .ix-row.vc-sw-back::after{content:\"✓ Read\" !important}html[data-lang=en].vc-art article.rpt.vc-m > .gloss .gl-title p::after{content:\" · tap for the full explanation\" !important}html[data-lang=en].vc-art .vc-sum .vc-sum-hd .vc-sum-meta .vc-type-chg::before{content:\"Detected type · \" !important}html[data-lang=en] .hxs::before{content:\"Signature\" !important}html[data-lang=en] .vsl.fix-on .vsl-doc::before{content:\"Green text = suggested wording to request before signing · not legal advice\" !important}html[data-lang=en].vc-gin::before{content:\"Log in\" !important}html[data-lang=en] #resultCard .empty::after{content:\"Paste a contract on the left and press Check; results appear here\" !important}html[data-lang=en] #authLoggedIn .acct-menu::before{content:\"Settings\" !important}html[data-lang=en] #authLoggedIn .wallet-card-num small::after{content:\"Credits\" !important}html[data-lang=en] #authLoggedIn .pane[data-pane=\"services\"]::after{content:\"Shows the credits left on your account\" !important}html[data-lang=en] #authLoggedIn .acct-info::after{content:\"✓ Account details\" !important}html[data-lang=en] #authLoggedIn .wallet-total.has-credit .wallet-total-label::after{content:\"Ready\" !important}html[data-lang=en] #authLoggedIn .wallet-rows dd::after{content:\"Checks available\" !important}html[data-lang=en] #authLoggedIn .wallet-total::after{content:\"Total of all credit types\" !important}";
  (document.head || root).appendChild(css);
  if (LANG !== 'th') { root.classList.add('i18n-wait'); setTimeout(function () { root.classList.remove('i18n-wait'); }, 1500); }
  window.VCLang = {
    get: function () { return LANG; },
    set: function (l) {
      l = OKL[l] ? l : 'th'; if (l === LANG) return;
      notice(l, function () {
        try { localStorage.setItem('vc_lang', l); } catch (e) {}
        /* เปิดหน้าใหม่ด้วย ?lang= (ไม่ใช้ reload: บาง iPhone ไม่ยอมโหลดซ้ำ) */
        var q = location.search.replace(/[?&](lang=(en|th|zh)|_l=\d+)/g, '').replace(/^&/, '?');
        location.href = location.pathname + (q ? q + '&' : '?') + 'lang=' + l + '&_l=' + Date.now() + location.hash;
      });
    }
  };

  /* ---------- แจ้งก่อนเปลี่ยนภาษา: เป็นแค่การแปลเพื่อความสะดวก ฉบับภาษาไทยมีผลเหนือกว่า ใช้กฎหมายไทย ไม่ใช่คำปรึกษากฎหมาย ---------- */
  var NOTE_TH = 'ภาษาต่างประเทศบนเว็บนี้เป็นคำแปลเพื่อความสะดวกเท่านั้น หากความหมายไม่ตรงกัน ให้ถือข้อความภาษาไทยเป็นหลัก บริการนี้อยู่ภายใต้กฎหมายไทย และผลตรวจไม่ใช่คำปรึกษาทางกฎหมาย';
  var NOTE = {
    en: 'English is a convenience translation only. If the Thai and English versions differ, the Thai version prevails. This service is governed by the laws of Thailand, and results are not legal advice.',
    zh: '中文仅为方便阅读的翻译。如中文与泰文版本不一致，以泰文版本为准。本服务受泰国法律管辖，检查结果并非法律意见。'
  };
  var NOTE_EN = NOTE.en;
  var LN = { th: ['TH', 'ไทย', 'Thai'], en: ['EN', 'English', 'English'], zh: ['中', '中文', 'Chinese'] };
  var NI = {
    en: ['English is a convenience translation only', 'If versions differ, Thai prevails. Governed by Thai law', 'Results are not legal advice', 'Switch to English', 'Switch to Thai', 'Cancel', 'Switch', 'Switching…'],
    zh: ['中文仅为方便阅读的翻译', '如版本不一致，以泰文为准，适用泰国法律', '检查结果并非法律意见', '切换为中文', '切换为泰文', '取消', '切换', '正在切换…']
  };
  function notice(to, go) {
    var old = document.querySelector('.vc-lnote'); if (old) old.remove();
    var S = function (d) { return '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'; };
    var sec = to === 'th' ? (LANG === 'th' ? 'en' : LANG) : to, X = NI[sec];   /* ภาษาที่สองที่แสดงคู่กับภาษาไทย */
    var from = LN[LANG][0], dest = LN[to][0], fl = { en: 'ภาษาอังกฤษ', zh: 'ภาษาจีน' }[sec];
    var items = [
      [S('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.5 3.5 5.3 3.5 8.5s-1.1 6-3.5 8.5c-2.4-2.5-3.5-5.3-3.5-8.5s1.1-6 3.5-8.5z"/>'), fl + 'เป็นคำแปลเพื่อความสะดวกเท่านั้น', X[0]],
      [S('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="m9 14 2 2 4-4"/>'), 'ถ้าความหมายไม่ตรงกัน ถือภาษาไทยเป็นหลัก และใช้กฎหมายไทย', X[1]],
      [S('<path d="M12 4v16M7 20h10M5 7h14"/><path d="m5 7-2.5 6a2.5 2.5 0 0 0 5 0z"/><path d="m19 7-2.5 6a2.5 2.5 0 0 0 5 0z"/>'), 'ผลตรวจไม่ใช่คำปรึกษาทางกฎหมาย', X[2]]
    ];
    var tTitle = to === 'th' ? 'เปลี่ยนเป็นภาษาไทย' : 'เปลี่ยนเป็น' + fl, tSub = to === 'th' ? X[4] : X[3];
    var w = document.createElement('div');
    w.className = 'vc-lnote'; w.setAttribute('data-i18n-skip', ''); w.setAttribute('role', 'dialog'); w.setAttribute('aria-modal', 'true'); w.setAttribute('aria-labelledby', 'vcLnT');
    w.innerHTML = '<div class="vc-ln-card">' +
      '<i class="vc-ln-grab" aria-hidden="true"></i>' +
      '<div class="vc-ln-top"><span class="vc-ln-badge">' + S('<path d="M12 4v16M7 20h10M5 7h14"/><path d="m5 7-2.5 6a2.5 2.5 0 0 0 5 0z"/><path d="m19 7-2.5 6a2.5 2.5 0 0 0 5 0z"/>') + '</span>' +
        '<div class="vc-ln-sw" aria-hidden="true"><b class="is-from">' + from + '</b><i>' + S('<path d="M5 12h13M13 6l6 6-6 6"/>') + '</i><b class="is-to">' + dest + '</b></div></div>' +
      '<div class="vc-ln-title" id="vcLnT">' + tTitle + '<small>' + tSub + '</small></div>' +
      '<ul class="vc-ln-list">' + items.map(function (x) { return '<li><span class="vc-ln-ic">' + x[0] + '</span><span><b>' + x[1] + '</b><small>' + x[2] + '</small></span></li>'; }).join('') + '</ul>' +
      '<div class="vc-ln-acts"><button type="button" class="vc-ln-no">ยกเลิก · ' + X[5] + '</button>' +
      '<button type="button" class="vc-ln-ok" disabled><i class="vc-ln-fill" aria-hidden="true"></i><span>เปลี่ยนภาษา · ' + X[6] + '</span></button></div></div>';
    document.body.appendChild(w);
    requestAnimationFrame(function () { w.classList.add('is-in'); });
    var ok = w.querySelector('.vc-ln-ok'), gone = false;
    var close = function (then) {
      if (gone) return; gone = true; document.removeEventListener('keydown', esc);
      w.classList.remove('is-in'); w.classList.add('is-out');
      setTimeout(function () { w.remove(); if (then) then(); }, 260);
    };
    var esc = function (e) { if (e.key === 'Escape') close(); };
    document.addEventListener('keydown', esc);
    w.addEventListener('click', function (e) {
      if (e.target === w || e.target.closest('.vc-ln-no')) close();
      else if (e.target.closest('.vc-ln-ok') && !ok.disabled) { ok.querySelector('span').textContent = 'กำลังเปลี่ยน… · ' + X[7]; ok.disabled = true; go(); }
    });
    /* ให้อ่านก่อน 3 วินาที: แถบทองวิ่งเต็มปุ่ม แล้วปุ่มถึงกดได้ */
    setTimeout(function () { if (!gone) { ok.disabled = false; ok.classList.add('is-ready'); } }, 3000);
  }

  /* ---------- ปุ่มสลับภาษา (แสดงทั้งสองภาษา) ---------- */
  function addSwitch() {
    var tb = document.querySelector('.site-header .topbar');
    if (tb && !tb.querySelector('.vc-lang')) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'vc-lang';
      b.setAttribute('aria-label', 'ภาษา · Language · 语言'); b.setAttribute('aria-haspopup', 'menu');
      b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.5 3.5 5.3 3.5 8.5s-1.1 6-3.5 8.5c-2.4-2.5-3.5-5.3-3.5-8.5s1.1-6 3.5-8.5z"/></svg><b>' + LN[LANG][0] + '</b><i aria-hidden="true">▾</i>';
      b.setAttribute('data-i18n-skip', '');
      b.addEventListener('click', function (e) { e.stopPropagation(); menu(b); });
      var at = document.getElementById('authToggle');
      if (at && at.parentNode === tb) tb.insertBefore(b, at); else tb.appendChild(b);
    }
    var dp = document.getElementById('dispPanel');
    if (dp && !dp.querySelector('.vds-lang')) {
      var row = document.createElement('div');
      row.className = 'vds-blk vds-lang'; row.setAttribute('data-i18n-skip', '');
      row.innerHTML = '<p class="vds-h">ภาษา · Language · 语言</p><div class="seg vds-seg vds-seg3" role="group" aria-label="Language">' +
        ['th', 'en', 'zh'].map(function (k) { return '<button type="button" data-lang="' + k + '" class="' + (LANG === k ? 'is-on' : '') + '"><b>' + LN[k][1] + '</b><span>' + LN[k][2] + '</span></button>'; }).join('') + '</div>';
      row.addEventListener('click', function (e) { var x = e.target.closest('[data-lang]'); if (x && x.getAttribute('data-lang') !== LANG) VCLang.set(x.getAttribute('data-lang')); });
      dp.insertBefore(row, dp.firstChild);
    }
  }
  /* เมนูเลือกภาษาจากปุ่มบนแถบด้านบน */
  function menu(btn) {
    var old = document.querySelector('.vc-lmenu'); if (old) { old.remove(); return; }
    var mnu = document.createElement('div'); mnu.className = 'vc-lmenu'; mnu.setAttribute('role', 'menu'); mnu.setAttribute('data-i18n-skip', '');
    mnu.innerHTML = ['th', 'en', 'zh'].map(function (k) { return '<button type="button" role="menuitem" data-lang="' + k + '" class="' + (LANG === k ? 'is-on' : '') + '"><b>' + LN[k][0] + '</b>' + LN[k][1] + '</button>'; }).join('');
    document.body.appendChild(mnu);
    var r = btn.getBoundingClientRect();
    mnu.style.top = Math.round(r.bottom + 8) + 'px';
    mnu.style.left = Math.round(Math.max(8, Math.min(innerWidth - mnu.offsetWidth - 8, r.right - mnu.offsetWidth))) + 'px';
    requestAnimationFrame(function () { mnu.classList.add('is-in'); });
    var off = function (e) { if (e && mnu.contains(e.target)) return; mnu.remove(); document.removeEventListener('click', off, true); removeEventListener('scroll', off, true); };
    setTimeout(function () { document.addEventListener('click', off, true); addEventListener('scroll', off, true); }, 0);
    mnu.addEventListener('click', function (e) { var x = e.target.closest('[data-lang]'); if (!x) return; off(); VCLang.set(x.getAttribute('data-lang')); });
  }
  function boot(f) { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', f); else f(); }
  boot(function () {
    addSwitch();
    if ('MutationObserver' in window) {
      var t = 0;
      new MutationObserver(function () { if (t) return; t = setTimeout(function () { t = 0; addSwitch(); }, 300); }).observe(document.body, { childList: true, subtree: true });
    }
  });
})();
