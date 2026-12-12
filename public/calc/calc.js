/* Vellum Legal Calculator — หน้าจอ (อ่านเกณฑ์จาก VCalcRules · คำนวณด้วย VCalcEngine)
   · เส้นทาง: /calc/ = รายการเครื่องมือ · /calc/#severance = หน้าคำนวณ
   · ประวัติและผลที่บันทึก เก็บในเครื่องนี้ (localStorage) ไม่ส่งขึ้นเซิร์ฟเวอร์ */
(function () {
  'use strict';
  var R = window.VCalcRules, E = window.VCalcEngine;
  var app = document.getElementById('cxApp');
  // กันหน้าเด้งขึ้นเอง: ถ้าหน้าเลื่อนขึ้นเกิน 160px โดยไม่มีการเลื่อน/แตะ/กดปุ่มจากผู้ใช้ และไม่ใช่โค้ดหน้านี้สั่ง → คืนตำแหน่งเดิม
  (function () {
    var lastIn = 0, prog = 0, boot = Date.now(), held = false, anchorY = window.scrollY;
    function act() { lastIn = Date.now(); }
    // โหมดตรวจ: เปิด /calc/?dbg=1 → กล่องมุมจอบอกทุกการเลื่อนว่ามาจากอะไร (ถ่ายรูปส่งให้ผู้ดูแล)
    var dbg = /[?&]dbg=1/.test(location.search), dl = [], dbox = null, t0 = Date.now();
    function log(m) { if (!dbg) return; dl.push(((Date.now() - t0) / 1000).toFixed(1) + 's ' + m); if (dl.length > 16) dl.shift(); if (!dbox) { dbox = document.createElement('pre'); dbox.style.cssText = 'position:fixed;left:8px;bottom:8px;z-index:99999;margin:0;padding:8px 10px;max-width:46vw;font:12px/1.35 monospace;color:#0f0;background:rgba(0,0,0,.85);border:1px solid #0f0;border-radius:8px;pointer-events:none;white-space:pre-wrap'; document.body.appendChild(dbox); } dbox.textContent = 'calc v77 · dbg\n' + dl.join('\n'); }
    if (dbg) {
      window.addEventListener('wheel', function (e) { log('wheel dy=' + Math.round(e.deltaY) + ' dx=' + Math.round(e.deltaX) + ' mode=' + e.deltaMode + (e.ctrlKey ? ' ctrl' : '')); }, { passive: true, capture: true });
      window.addEventListener('keydown', function (e) { log('key ' + e.key); }, true);
      window.addEventListener('pointerdown', function (e) { log('pointerdown ' + e.pointerType + ' ' + ((e.target && e.target.className) || e.target.tagName || '')); }, true);
      window.addEventListener('focusin', function (e) { log('focus ' + (e.target.tagName || '') + ' ' + (e.target.className || '')); }, true);
      window.addEventListener('hashchange', function () { log('hash ' + location.hash); });
      var ly = window.scrollY; window.addEventListener('scroll', function () { var y = Math.round(window.scrollY); if (Math.abs(y - ly) > 40) { log('scroll ' + ly + '→' + y + (Date.now() - lastIn < 1200 ? ' (หลังผู้ใช้ทำ ' + (Date.now() - lastIn) + 'ms)' : ' (ไม่มีการกด/เลื่อน)') + (held ? ' held' : '')); ly = y; } }, { passive: true });
    }
    ['wheel', 'touchstart', 'touchmove', 'keydown', 'pointerdown', 'mousedown'].forEach(function (ev) { window.addEventListener(ev, act, { passive: true, capture: true }); });
    // ล้อเมาส์กระตุก (ล้อสึก/สกปรก ส่งสัญญาณ "ขึ้น" แทรกตอนเลื่อนลง): Chrome/Edge ยกเลิกได้แค่สัญญาณแรกของแต่ละรอบ
    // จึงให้หน้านี้เลื่อนเองเฉพาะ "ล้อเมาส์จริง" (ทีละ 120) · ทัชแพด/จอสัมผัส/กล่องที่เลื่อนในตัว ใช้ของเบราว์เซอร์ตามปกติ
    var wDir = 0, wPend = null, wPT = 0, wLast = 0, wTo = -1, wRaf = 0, rm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    function inner(el, d) {
      for (; el && el !== document.body && el !== document.documentElement; el = el.parentElement) {
        if (el.scrollHeight > el.clientHeight + 1) { var oy = getComputedStyle(el).overflowY; if ((oy === 'auto' || oy === 'scroll') && (d > 0 ? el.scrollTop + el.clientHeight < el.scrollHeight - 1 : el.scrollTop > 0)) return true; }
      }
      return false;
    }
    function wStep() {
      var y = window.scrollY, dlt = wTo - y;
      if (Math.abs(dlt) < 1) { sto.call(window, { top: wTo, behavior: 'instant' }); wRaf = 0; wTo = -1; return; }
      sto.call(window, { top: y + dlt * 0.22 + (dlt > 0 ? 0.5 : -0.5), behavior: 'instant' }); act(); wRaf = requestAnimationFrame(wStep);
    }
    window.addEventListener('wheel', function (e) {
      if (e.defaultPrevented || e.ctrlKey || e.shiftKey || !e.deltaY || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
      var wd = e.wheelDeltaY; if (!wd || Math.abs(wd) % 120 !== 0) return;   // ไม่ใช่ล้อเมาส์แบบเป็นจังหวะ → ปล่อยเบราว์เซอร์
      var d = e.deltaY > 0 ? 1 : -1; if (inner(e.target, d)) return;
      e.preventDefault();
      var px = e.deltaMode === 1 ? e.deltaY * 40 : e.deltaMode === 2 ? e.deltaY * innerHeight : e.deltaY;
      if (!wDir) wDir = d;
      var now = Date.now();
      if (d === wDir) { if (wPend) { clearTimeout(wPT); log('ทิ้งสัญญาณกระตุก ' + wPend.n + ' จังหวะ'); wPend = null; } wLast = now; wGo(px); return; }
      // กลับทิศ: ไม่เชื่อทันที · หมุนกลับต่อเนื่อง 3 จังหวะ = ตั้งใจจริง · มีจังหวะทิศเดิมแทรก = ล้อกระตุก ทิ้ง
      // หมุนกลับ 1–2 จังหวะแล้วหยุด: เชื่อเฉพาะเมื่อก่อนหน้านั้นหยุดหมุนไปแล้ว (เกิน 0.4 วิ) · ถ้ายังหมุนอยู่ = กระตุก ทิ้ง
      if (wPend && wPend.d === d) { wPend.n++; wPend.px += px; } else wPend = { d: d, px: px, n: 1, t0: now };
      clearTimeout(wPT);
      if (wPend.n >= 3) { var pa = wPend.px; wPend = null; wDir = d; wLast = now; wGo(pa); return; }
      wPT = setTimeout(function () { if (!wPend) return; var pp = wPend; wPend = null; if (pp.t0 - wLast > 400) { wDir = pp.d; wLast = Date.now(); wGo(pp.px); } else log('ทิ้งสัญญาณกระตุก ' + pp.n + ' จังหวะ (ระหว่างหมุน)'); }, 260);
    }, { passive: false, capture: true });
    function wGo(px) {
      var max = document.documentElement.scrollHeight - innerHeight;
      wTo = Math.max(0, Math.min(max, (wTo < 0 ? window.scrollY : wTo) + px)); act();
      if (rm) { sto.call(window, { top: wTo, behavior: 'instant' }); wTo = -1; return; }
      if (!wRaf) wRaf = requestAnimationFrame(wStep);
    }
    ['keydown', 'pointerdown', 'touchstart'].forEach(function (ev) { window.addEventListener(ev, function () { if (wRaf) { cancelAnimationFrame(wRaf); wRaf = 0; } wTo = -1; }, { passive: true, capture: true }); });
    window.addEventListener('pointerdown', function () { held = true; }, true);
    window.addEventListener('pointerup', function () { held = false; act(); }, true);
    window.addEventListener('hashchange', function () { prog = Date.now(); });
    window.addEventListener('popstate', function () { prog = Date.now(); });
    var sto = window.scrollTo; window.scrollTo = function () { prog = Date.now(); if (typeof log === 'function') log('เว็บสั่งเลื่อน (เปิดหน้า/เปลี่ยนหน้า)'); return sto.apply(window, arguments); };
    var siv = Element.prototype.scrollIntoView; Element.prototype.scrollIntoView = function () { prog = Date.now(); return siv.apply(this, arguments); };
    window.addEventListener('scroll', function () {
      var y = window.scrollY, now = Date.now();
      var ok = held || now - lastIn < 1200 || now - prog < 1500 || now - boot < 2000 || document.activeElement && /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName) && now - lastIn < 3000;
      if (ok || y >= anchorY - 160) { if (ok || y > anchorY) anchorY = y; return; }
      if (window.console) console.info('[calc] กันหน้าเด้งขึ้นเอง', Math.round(anchorY), '→', Math.round(y));
      log('กันเด้ง ' + Math.round(anchorY) + '→' + Math.round(y));
      sto.call(window, { top: anchorY, behavior: 'instant' });
    }, { passive: true });
  })();
  var LS = 'vcCalcHist1', MAXH = 30;
  var ICON = {
    severance: '<path d="M4 7h16v12H4z"/><path d="M9 7V5h6v2"/><path d="M4 12h16"/><path d="M11 12v2h2v-2"/>',
    notice: '<path d="M5 4h10l4 4v12H5z"/><path d="M14 4v5h5"/><path d="M8 13h6M8 16h4"/><circle cx="17.5" cy="17.5" r="3.2"/><path d="M17.5 16.2v1.5l1 .7"/>',
    overtime: '<circle cx="12" cy="13" r="7.5"/><path d="M12 9v4.2l2.6 1.6"/><path d="M9.5 3h5"/>',
    incomeTax: '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6M9 15.5h3"/>',
    interest: '<circle cx="8" cy="8" r="2.5"/><circle cx="16" cy="16" r="2.5"/><path d="M18 5 6 19"/>',
    withholding: '<path d="M4 6h16v12H4z"/><path d="M4 10h16"/><path d="M8 14h3"/><path d="M15 13l3 3M18 13l-3 3"/>',
    debt: '<path d="M5 5h14v14H5z"/><path d="M8.5 9h7M8.5 12.5h7M8.5 16h4"/><path d="M17 3v4M7 3v4"/>',
    courtFee: '<path d="M14.5 4.5l5 5-3 3-5-5z"/><path d="M12.5 9.5 5 17l2 2 7.5-7.5"/><path d="M4 21h9"/>'
  };
  var CAT_IC = {
    labor: '<path d="M4 8h16v11H4z"/><path d="M9 8V5.5h6V8"/>',
    tax: '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 9h6M9 13h4"/>',
    civil: '<path d="M12 4v16M6 8h12"/><path d="M6 8l-3 6a3 3 0 0 0 6 0zM18 8l-3 6a3 3 0 0 0 6 0z"/>',
    court: '<path d="M4 10h16L12 4z"/><path d="M6 10v8M10 10v8M14 10v8M18 10v8M3 20h18"/>'
  };

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  // สติกเกอร์วาดมือ (public/calc/stk) แทนไอคอนเส้น
  function stk(n, cls) { return '<img class="cx-stk' + (cls ? ' ' + cls : '') + '" src="/calc/stk/' + n + '.svg?v=2" alt="" draggable="false">'; }
  function svg(p, cls) { return '<svg class="' + (cls || '') + '" viewBox="0 0 24 24" aria-hidden="true">' + p + '</svg>'; }
  function tool(id) { for (var i = 0; i < R.tools.length; i++) if (R.tools[i].id === id) return R.tools[i]; return null; }
  function thDateISO(s) { var p = s.split('-'); return E.thDate(Date.UTC(+p[0], p[1] - 1, +p[2])); }
  function toast(msg) {
    var t = document.getElementById('cxToast'); t.textContent = msg; t.hidden = false;
    clearTimeout(toast._t); toast._t = setTimeout(function () { t.hidden = true; }, 2200);
  }
  function getH() { try { return JSON.parse(localStorage.getItem(LS) || '[]'); } catch (e) { return []; } }
  function setH(a) { try { localStorage.setItem(LS, JSON.stringify(a.slice(0, MAXH))); } catch (e) {} updHistN(); }
  function updHistN() { var n = getH().length, b = document.getElementById('cxHistN'); b.hidden = !n; b.textContent = n; }

  /* ---------- หน้าแรก (มือถือก่อน): หัว · สูตรตัวอย่าง · AI · ค้นหา · หมวด · ใช้ล่าสุด · ทุกเครื่องมือ ---------- */
  var curCat = 'all', homeSeen = false, q = '';
  var DEMO = { reason: 'dismissed', wageType: 'monthly', wage: '18000', tMode: 'length', years: '4', months: '0' };
  // คำค้นภาษาพูดของแต่ละเครื่องมือ (ใช้ค้นหาเท่านั้น ไม่เกี่ยวกับสูตร)
  var KW = {
    severance: 'เลิกจ้าง ไล่ออก ให้ออก ค่าชดเชย ออกจากงาน ตกงาน ปิดกิจการ เงินเดือน อายุงาน',
    notice: 'บอกกล่าวล่วงหน้า ให้ออกทันที ค่าตกใจ ไม่บอกล่วงหน้า ไล่ออก',
    overtime: 'โอที ot ล่วงเวลา วันหยุด ชั่วโมง ทำงานเกินเวลา ค่าแรง',
    incomeTax: 'ภาษี เงินเดือน ลดหย่อน ภงด ภ.ง.ด. ยื่นภาษี มนุษย์เงินเดือน',
    withholding: 'หัก ณ ที่จ่าย ภาษีหัก 3% 5% ค่าเช่า ค่าบริการ ฟรีแลนซ์ ใบ 50 ทวิ',
    interest: 'ดอกเบี้ย ผิดนัด กู้ยืม ยืมเงิน ไม่คืนเงิน เพดาน 15%',
    debt: 'หนี้ ผ่อน ยอดค้าง ตัดชำระ จ่ายหนี้ งวด เงินต้น',
    courtFee: 'ศาล ฟ้อง ค่าขึ้นศาล ฟ้องร้อง ค่าธรรมเนียม'
  };
  var CHECK = '<path d="M5 12.5l4 4L19 7"/>';
  function catShort(c) { return c.name.replace(/^กฎหมาย/, ''); }
  function cardHtml(t, i) {
    return '<a class="cx-card" href="#' + t.id + '" data-tool="' + t.id + '" style="--i:' + i + '"><span class="cx-ic is-stk">' + stk(t.id) + '</span><span class="cx-ct"><b>' + esc(t.name) + '</b><span>' + esc(t.desc) + '</span><em><i>' + svg(CHECK) + 'ตรวจหลักเกณฑ์แล้ว</i>' + thDateISO(t.verified) + '</em></span><span class="cx-go" aria-hidden="true"><small>เปิดเครื่องมือ</small>' + svg('<path d="M9.5 6 15.5 12l-6 6"/>') + '</span></a>';
  }
  function groupsHtml() {
    var n = 0;
    return R.cats.filter(function (c) { return curCat === 'all' || curCat === c.id; }).map(function (c) {
      var list = R.tools.filter(function (t) { return t.cat === c.id; });
      return '<section class="cx-grp" data-cat="' + c.id + '" style="--gi:' + (n ? 1 : 0) + '"><header class="cx-grp-h"><span class="cx-grp-ic" aria-hidden="true">' + stk(c.id) + '</span><h3>' + esc(c.name) + '</h3><small>อ้างอิง ' + esc(c.law) + '</small><em>' + list.length + ' เครื่องมือ</em></header><div class="cx-list">' +
        list.map(function (t) { return cardHtml(t, n++); }).join('') + '</div></section>';
    }).join('');
  }
  function norm(x) { return String(x || '').toLowerCase().replace(/\s+/g, ''); }
  function searchHits(term) {
    var words = term.toLowerCase().split(/\s+/).filter(Boolean).map(norm);
    return R.tools.map(function (t) {
      var name = norm(t.name + t.short), body = norm(t.desc + ' ' + (KW[t.id] || '') + ' ' + catName(t.cat)), sc = 0;
      for (var i = 0; i < words.length; i++) { var w = words[i]; if (name.indexOf(w) > -1) sc += 3; else if (body.indexOf(w) > -1) sc += 1; else return null; }
      return { t: t, sc: sc };
    }).filter(Boolean).sort(function (x, y) { return y.sc - x.sc; }).map(function (x) { return x.t; });
  }
  function catName(id) { var c = R.cats.filter(function (x) { return x.id === id; })[0]; return c ? c.name : ''; }
  function resultsHtml() {
    var hits = searchHits(q);
    if (!hits.length) return '<div class="cx-empty-s">' + svg('<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2M8.5 11h5"/>') + '<p><b>ไม่พบเครื่องมือที่ตรงกับ "' + esc(q) + '"</b>ลองคำอื่น เช่น เงินเดือน ดอกเบี้ย ภาษี หรือเล่าสถานการณ์ให้ AI ช่วยเลือก</p><button type="button" class="cx-act" data-to-ai>เล่าให้ AI ฟัง</button></div>';
    return '<p class="cx-hits">พบ ' + hits.length + ' เครื่องมือ</p><div class="cx-list">' + hits.map(cardHtml).join('') + '</div>';
  }
  function recentHtml() {
    var seen = {}, list = [];
    getH().forEach(function (x) { if (!seen[x.tool] && tool(x.tool)) { seen[x.tool] = 1; list.push(x); } });
    if (!list.length) return '';
    return '<section class="cx-recent" aria-labelledby="cxRecH"><h2 class="cx-sh" id="cxRecH">ใช้ล่าสุด</h2><div class="cx-rec-row">' + list.slice(0, 4).map(function (x) {
      var t = tool(x.tool);
      return '<a class="cx-rec" href="#' + t.id + '"><span class="cx-ic sm is-stk">' + stk(t.id) + '</span><span><b>' + esc(t.short) + '</b><small>' + (x.amount == null ? 'ไม่เข้าเงื่อนไข' : 'ล่าสุด ฿' + E.baht(x.amount).split('.')[0]) + '</small></span></a>';
    }).join('') + '</div></section>';
  }
  function catsHtml() {
    var all = R.tools.length, tiles = [{ id: 'all', name: 'ทั้งหมด', full: 'เครื่องมือทั้งหมด', n: all, ic: '<rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/>' }]
      .concat(R.cats.map(function (c) { return { id: c.id, name: catShort(c), full: c.name, n: R.tools.filter(function (t) { return t.cat === c.id; }).length, ic: CAT_IC[c.id] }; }));
    var odd = tiles.length % 2 === 1;
    return '<section class="cx-cats" aria-labelledby="cxCatH"><h2 class="cx-sh" id="cxCatH">หมวดกฎหมาย</h2><div class="cx-cat-g">' + tiles.map(function (x, i) {
      return '<button type="button" class="cx-cat' + (curCat === x.id ? ' is-on' : '') + (odd && i === 0 ? ' is-wide' : '') + '" data-cat="' + x.id + '" aria-pressed="' + (curCat === x.id) + '" aria-label="' + esc(x.full) + ' ' + x.n + ' เครื่องมือ"><span class="cx-cat-ic">' + stk(x.id === 'all' ? 'cat-all' : x.id) + '</span><span class="cx-cat-t"><b>' + esc(x.name) + '</b><small>' + x.n + ' เครื่องมือ</small></span></button>';
    }).join('') + '</div></section>';
  }
  // ฉากเอกสารลอย (CSS 3D ล้วน ไม่มีรูป/ไลบรารี) · คอมเท่านั้น · พักเมื่อพ้นจอ
  function ldHtml() {
    var lines = '<i class="ln w9"></i><i class="ln"></i><i class="ln w8"></i><i class="ln"></i><i class="ln w6"></i><i class="ln"></i><i class="ln w7"></i>';
    var P = [[8,22,2,0],[18,70,3,3],[30,12,2,6],[44,84,2,2],[62,8,3,8],[78,26,2,4],[90,60,3,1],[96,16,2,7],[70,92,2,5],[52,40,2,9],[24,48,2,11]];
    return '<div class="cx-ld" aria-hidden="true"><div class="cx-ld-amb"></div>' +
      '<div class="cx-ld-fx"><div class="cx-orb o1"><i class="rg"></i><i class="cm"></i></div><div class="cx-orb o2"><i class="rg"></i><i class="cm"></i></div>' +
      '<div class="cx-pt">' + P.map(function (q) { return '<i style="left:' + q[0] + '%;top:' + q[1] + '%;--d:' + q[2] + 'px;--t:' + q[3] + 's"></i>'; }).join('') + '</div></div>' +
      '<div class="cx-ld-fl"><div class="cx-ld-st">' +
      '<i class="cx-ld-sh"></i><i class="cx-ld-fb k3"></i><i class="cx-ld-fb k2"></i><div class="cx-ld-fb"><b></b></div>' +
      '<i class="cx-ld-r r1"></i><i class="cx-ld-r r2"></i><i class="cx-ld-r r3"></i><i class="cx-ld-r r4"></i><i class="cx-ld-r r5"></i>' +
      '<i class="cx-ld-gl"></i>' +
      '<div class="cx-ld-s s1">' + lines + '</div><div class="cx-ld-s s2">' + lines + '</div>' +
      '<div class="cx-ld-s s3"><small>พระราชบัญญัติคุ้มครองแรงงาน</small><strong>มาตรา ๑๑๘</strong>' + lines + '<span class="cx-ld-seal">§</span><i class="cx-ld-sn"></i></div>' +
      '<div class="cx-ld-cv"><b></b></div>' +
      '</div></div><p class="cx-ld-t">สิทธิของคุณ มีคำตอบ</p></div>';
  }
  // ความกว้างแถบเลื่อน (ให้พื้นหลังเต็มจอพอดี ไม่ล้นแนวนอน)
  function sbw() { document.documentElement.style.setProperty('--sbw', Math.max(0, innerWidth - document.documentElement.clientWidth) + 'px'); }
  window.addEventListener('resize', function () { sbw(); });
  function ldBind() {
    var el = app.querySelector('.cx-ld'); if (!el || !('IntersectionObserver' in window)) return;
    var io = new IntersectionObserver(function (es) { if (!app.contains(el)) { io.disconnect(); return; } el.classList.toggle('is-off', !es[0].isIntersecting); });
    io.observe(el);
  }
  function heroHtml() {
    var by = {}, nSec = 0; Object.keys(R.SEC).forEach(function (k) { var l = R.SEC[k].law; by[l] = (by[l] || 0) + 1; nSec++; });
    var laws = Object.keys(by).sort(function (a, b) { return by[b] - by[a]; }), top = laws.slice(0, 4), last = R.tools.map(function (t) { return t.verified; }).sort().pop();
    return '<section class="cx-hero"><div class="cx-hbg" aria-hidden="true"></div><div class="cx-hero-m">' + '<svg class="cx-hero-bp" viewBox="0 0 600 420" preserveAspectRatio="xMinYMid slice" aria-hidden="true"><path d="M-20 96H640M-20 300H640M24 -20V440"/><circle cx="470" cy="150" r="150"/><circle cx="470" cy="150" r="92" stroke-dasharray="2 6"/><path d="M470 -10V310M310 150H630" stroke-dasharray="1 7"/><path d="M18 96h12M24 90v12M18 300h12M24 294v12M464 150h12M470 144v12" class="k"/></svg>' + '<h1><span>คำนวณสิทธิ</span><wbr><span>ตามกฎหมาย</span></h1><p>ดูว่าได้เท่าไร คิดอย่างไร และมาตราไหนรองรับ</p>' +
      '<ul class="cx-prom"><li class="is-ok">' + svg(CHECK) + 'วิธีคิดทีละขั้น</li><li>' + svg('<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5zM20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5z"/>') + 'อ้างมาตราทางการ</li><li>' + svg('<rect x="5" y="10.5" width="14" height="9.5" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>') + 'ใช้ฟรี ประวัติอยู่ในเครื่องคุณ</li></ul></div>' +
      ldHtml() + '</section>';
  }

  /* ---------- ตัวอย่างสถานการณ์ (ตัวละครสมมุติ): เล่าเรื่องก่อน แล้วค่อยเปิดวิธีคิดทีละขั้น · ตัวเลขทุกตัวคำนวณสดด้วย engine ---------- */
  var EXAMPLES = [
    { tool: 'severance', end: 'ต้องได้อย่างน้อย 180 วัน ถ้าบริษัทให้น้อยกว่านี้ ผมร้องเรียนพนักงานตรวจแรงงานได้', fx: [['เริ่มงาน','1 มี.ค. 2564'],['เงินเดือน','18,000 บาท'],['วันสุดท้าย','15 พ.ค. 2568']], av: 'p-ton', th: 'factory', who: 'พี่ต้น', role: 'พนักงานโรงงาน', stk: 'o-exit',
      story: 'เริ่มงานวันที่ **1 มี.ค. 2564** เงินเดือน **18,000 บาท** ทำงานมา 4 ปีกว่า บริษัทแจ้งลดคน ให้ทำงานวันสุดท้าย **15 พ.ค. 2568** โดยพี่ต้นไม่ได้ทำผิดอะไร',
      q: 'พี่ต้นต้องได้ค่าชดเชยอย่างน้อยเท่าไร?',
      inp: { reason: 'dismissed', wageType: 'monthly', wage: '18000', tMode: 'dates', start: '2021-03-01', last: '2025-05-15' } },
    { tool: 'notice', end: 'ถึงถูกให้ออกทันที ฉันก็ยังได้ค่าจ้างส่วนที่เขาไม่ได้บอกล่วงหน้า', fx: [['เงินเดือน','22,000 บาท'],['จ่ายเงินเดือน','ทุกสิ้นเดือน'],['ให้หยุดตั้งแต่','11 มี.ค. 2569']], av: 'p-mind', th: 'sales', who: 'มายด์', role: 'พนักงานขาย', stk: 'notice',
      story: 'เงินเดือน **22,000 บาท** บริษัทจ่ายทุก**สิ้นเดือน** เย็นวันที่ 10 มี.ค. 2569 หัวหน้าบอกด้วยปากว่า "พรุ่งนี้ไม่ต้องมาแล้ว" ให้หยุดตั้งแต่ **11 มี.ค. 2569** ไม่มีหนังสือแจ้งล่วงหน้า',
      q: 'นายจ้างต้องจ่ายค่าจ้างแทนการบอกล่วงหน้าเท่าไร?',
      inp: { reason: 'dismissed', wage: '22000', payDay: 'end', leave: '2026-03-11', gave: 'no' } },
    { tool: 'overtime', end: 'เอาตัวเลขนี้ไปเทียบกับสลิปเงินเดือน ถ้าขาดก็ทวงได้', fx: [['เงินเดือน','15,000 บาท'],['โอทีวันทำงาน','20 ชม.'],['ทำงานวันหยุด','8 ชม.']], av: 'p-kong', th: 'tech', who: 'ก้อง', role: 'ช่างซ่อมบำรุง', stk: 'overtime',
      story: 'เงินเดือน **15,000 บาท** ทำงานปกติวันละ **8 ชม.** เดือนนี้อยู่ต่อหลังเลิกงานรวม **20 ชม.** และถูกเรียกมาทำวันอาทิตย์ซึ่งเป็นวันหยุดอีก **8 ชม.**',
      q: 'ก้องควรได้ค่าล่วงเวลาและค่าทำงานวันหยุดเท่าไร?',
      inp: { wageType: 'monthly', wage: '15000', hoursPerDay: '8', otWorkday: '20', holidayHours: '8', holidayPaid: 'yes' } },
    { tool: 'incomeTax', end: 'ยังมีเวลาวางแผนลดหย่อนก่อนสิ้นปี ภาษีจะลดลงได้อีก', fx: [['เงินเดือน','35,000 บาท'],['โบนัส','35,000 บาท'],['ประกันสังคม','9,000 บาท/ปี']], av: 'p-fon', th: 'acct', who: 'ฝน', role: 'นักบัญชี', stk: 'incomeTax',
      story: 'เงินเดือน **35,000 บาท** ทั้งปี ได้โบนัส 1 เดือน (**35,000 บาท**) จ่ายเงินสมทบประกันสังคมทั้งปี **9,000 บาท** ไม่มีค่าลดหย่อนอื่น',
      q: 'ปีนี้ฝนต้องเสียภาษีเงินได้ประมาณเท่าไร?',
      inp: { mode: 'salary', monthly: '35000', months: '12', bonus: '35000', otherDeduct: '9000' } },
    { tool: 'withholding', end: 'ขอหนังสือรับรองการหักภาษี (50 ทวิ) เก็บไว้ใช้ตอนยื่นภาษีปลายปี', fx: [['ค่าจ้าง','20,000 บาท'],['วันที่จ่าย','5 มิ.ย. 2569'],['ผู้จ่าย','บริษัท']], av: 'p-nan', th: 'design', who: 'แนน', role: 'ฟรีแลนซ์ออกแบบ', stk: 'withholding',
      story: 'บริษัทจ้างแนนออกแบบโลโก้ ค่าจ้าง **20,000 บาท** (ยังไม่รวม VAT) จ่ายวันที่ **5 มิ.ย. 2569** บริษัทไม่ได้ใช้ระบบ e-Withholding Tax',
      q: 'บริษัทต้องหักภาษีไว้เท่าไร แล้วแนนได้รับเท่าไร?',
      inp: { kind: 'service', payer: 'company', payee: 'person', amount: '20000', payDate: '2026-06-05', ewht: 'no' } },
    { tool: 'interest', end: 'เรียกดอกเบี้ยได้ตามอัตรานี้ จะเรียกเกินกว่านี้ไม่ได้', fx: [['เงินต้น','100,000 บาท'],['ครบกำหนดคืน','31 ม.ค. 2568'],['คิดถึงวันที่','1 ก.พ. 2569']], av: 'p-chai', th: 'coins', who: 'ลุงชัย', role: 'ให้เพื่อนยืมเงิน', stk: 'interest',
      story: 'ให้เพื่อนยืม **100,000 บาท** ตกลงคืนวันที่ **31 ม.ค. 2568** ไม่ได้คิดดอกเบี้ยกัน แต่เพื่อนไม่คืนตามนัด จนถึงวันที่ **1 ก.พ. 2569** ก็ยังไม่คืน',
      q: 'ลุงชัยเรียกดอกเบี้ยผิดนัดได้เท่าไร?',
      inp: { mode: 'default', principal: '100000', from: '2025-02-01', to: '2026-02-01' } },
    { tool: 'courtFee', end: 'ถ้าชนะคดี ศาลอาจสั่งให้อีกฝ่ายจ่ายค่าธรรมเนียมนี้คืน', fx: [['เงินต้น','100,000 บาท'],['ดอกเบี้ยค้าง','5,000 บาท'],['ทุนทรัพย์','105,000 บาท']], av: 'p-chai', th: 'court', who: 'ลุงชัย (ต่อ)', role: 'ตัดสินใจฟ้องศาล', stk: 'courtFee',
      story: 'ทวงแล้วเพื่อนยังไม่คืน ลุงชัยจะฟ้องเรียกเงินต้น **100,000 บาท** กับดอกเบี้ยที่ค้าง **5,000 บาท** รวมทุนทรัพย์ **105,000 บาท**',
      q: 'ลุงชัยต้องเตรียมค่าขึ้นศาลเท่าไร?',
      inp: { court: 'civil', kind: 'money', claim: '105000' } }
  ];
  // ทำให้ตัวเลขในขั้นตอนอ่านง่าย: ตัด .00 · ตัวเลขหนา · ผลลัพธ์หลัง = เป็นสีเด่น
  // สูตรแบบสมการมีคำอธิบายค่า: ชื่อตัวแปรอยู่บน ค่าจริงของกรณีนี้อยู่ใต้ (มีวงเล็บปีกกาบาง) · ถ้าโครงสร้างไม่ตรงกับบรรทัดคำนวณ แสดงแค่สูตร
  function fmtF(f, d) {
    var parts = String(f).split(/\s=\s/), lhs = parts.length > 1 ? parts.shift() : '', rhs = parts.join(' = ');
    var bits = rhs.split(/\s([÷×+\-−])\s/), ops = bits.filter(function (_, i) { return i % 2; }), vals = null, res = '';
    var m = String(d || '').replace(/(\d)\.00(?!\d)/g, '$1').match(/([\d,.]+(?:\s*[÷×+\-−]\s*[\d,.]+)+)\s*=\s*([\d,.]+)\s*(บาท\/วัน|บาท\/ชม\.|บาท|วัน|%)?/);
    if (m) {
      var ex = m[1].split(/\s*([÷×+\-−])\s*/), eo = ex.filter(function (_, i) { return i % 2; });
      if (eo.join() === ops.join()) { vals = ex.filter(function (_, i) { return !(i % 2); }); res = m[2] + (m[3] ? ' ' + m[3] : ''); }
    }
    function term(p, j) {
      p = p.trim(); var num = /^[\d,.%]+$/.test(p), v = vals && vals[j];
      if (num) return '<span class="fx-c"><b class="fx-n">' + esc(p) + '</b></span>';
      return '<span class="fx-c"><span class="fx-t">' + esc(p) + '</span>' + (v ? '<small class="fx-v">' + esc(v) + '</small>' : '') + '</span>';
    }
    var body = bits.map(function (p, i) { return i % 2 ? '<span class="fx-op">' + esc(p) + '</span>' : term(p, i / 2); }).join('');
    return '<span class="fx' + (vals ? ' has-v' : '') + '">' + (lhs ? '<span class="fx-g"><span class="fx-c"><span class="fx-l">' + esc(lhs) + '</span>' + '</span><span class="fx-eq">=</span></span>' : '') + '<span class="fx-g">' + body + '</span></span>';
  }
  function fmtStep(d) {
    var h = esc(String(d || '')).replace(/(\d)\.00(?!\d)/g, '$1');
    h = h.replace(/(=\s*)([\d,]+(?:\.\d+)?)(\s*(?:บาท\/วัน|บาท\/ชม\.|บาท|วัน)?)/g, '$1<em class="cx-exr">$2$3</em>');
    h = h.replace(/(^|[\s(→:])([\d][\d,]*(?:\.\d+)?)(?![^<]*<\/em>)/g, '$1<span class="cx-nm">$2</span>');
    return h.replace(/\n/g, '<br>');
  }
  function richTxt(s) { return esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>'); }
  function exStamp(r) {
    var s = r.sec && R.SEC[r.sec[0]]; if (!s || !/^\d/.test(s.no)) return '';
    return '<span class="cx-ex-stamp" aria-hidden="true">' + stk('stamp', 'cx-ex-stmp') + '<small>มาตรา</small><b>' + esc(s.no.split(' ')[0]) + '</b></span>';
  }
  // แถบความแม่นยำ: มาตราหลัก · จำนวนขั้น · สูตร (คำนวณจริงจาก engine ไม่ใช่ข้อความตายตัว)
  function lawShort(l) { return l.replace(/ พ\.ศ\. \d+/, '').replace('ประมวลกฎหมายวิธีพิจารณาความแพ่ง', 'ป.วิ.พ.').replace('ประมวลกฎหมายแพ่งและพาณิชย์', 'ป.พ.พ.').replace('พระราชบัญญัติ', 'พ.ร.บ.'); }
  function prHtml(x) {
    var r; try { r = E.run(x.tool, x.inp); } catch (e) { return ''; }
    if (!r || r.ask || r.error || !r.steps) return '';
    var s0 = r.sec && R.SEC[r.sec[0]], ref = !s0 ? '' : s0.no === '—' ? lawShort(s0.law) : /^ตาราง/.test(s0.no) ? s0.no + ' ' + lawShort(s0.law) : 'ม.' + s0.no.split(' ')[0] + ' ' + lawShort(s0.law);
    return '<div class="cx-ex-pr">' + (ref ? '<span><small>คิดตาม</small><b>' + esc(ref) + '</b></span>' : '') + '<span><small>วิธีคิด</small><b>' + r.steps.length + ' ขั้นตอน</b></span>' +
      (r.formula ? '<span class="is-f"><small>สูตร</small><b>' + esc(r.formula) + '</b></span>' : '') + '</div>';
  }
  function exStoryHtml(x, i) {
    var t = tool(x.tool);
    return '<div class="cx-ex-v is-story"><div class="cx-ex-who"><span class="cx-ex-pic">' + stk(x.av, 'cx-ex-face') + stk(x.stk, 'cx-ex-badge') + '</span><span><b>' + esc(x.who) + '</b><small>' + esc(x.role) + '</small></span></div>' + '<span class="cx-ex-tag">' + stk(x.tool) + esc(t.short) + '</span>' +
      '<button type="button" class="cx-ex-q" data-ex-start="' + i + '"><span>' + esc(x.q) + '</span><i aria-hidden="true">' + svg('<path d="M9.5 5.5 16 12l-6.5 6.5"/>') + '</i></button>' +
      '<p class="cx-ex-story">' + richTxt(x.story) + '</p>' +
      (x.fx ? '<dl class="cx-ex-fx">' + x.fx.map(function (f) { return '<div><dt>' + esc(f[0]) + '</dt><dd>' + esc(f[1]) + '</dd></div>'; }).join('') + '</dl>' : '') +
      prHtml(x) +
      stk(x.stk, 'cx-ex-wm') +
      '<div class="cx-ex-acts"><button type="button" class="cx-ex-go" data-ex-start="' + i + '"><span>ดูวิธีคิดทีละขั้น</span>' + svg('<path d="M8 5.5v13l10-6.5z"/>') + '</button>' +
      '<button type="button" class="cx-ex-ai" data-ex-ai="' + i + '" title="เติมเรื่องนี้ลงช่องของผู้ช่วย AI (ยังไม่ส่ง)" aria-label="ให้ AI ช่วยกรอกเรื่องนี้ (เติมข้อความให้ตรวจก่อน ยังไม่ส่ง)">' + stk('spark') + '<span>ให้ AI ช่วยกรอก</span></button></div></div>';
  }

  function exHtml() {
    return '<section class="cx-ex" aria-labelledby="cxExH"><div class="cx-ex-h"><div><h2 class="cx-sh" id="cxExH">ตัวอย่างสถานการณ์</h2><small>ตัวละครสมมุติ แต่คิดตามกฎหมายจริงทุกขั้น · ปัดดูเรื่องอื่น</small></div>' +
      '<span class="cx-ex-nav"><button type="button" data-ex-nav="-1" aria-label="เรื่องก่อนหน้า">' + svg('<path d="M14.5 5.5 8 12l6.5 6.5"/>') + '</button><button type="button" data-ex-nav="1" aria-label="เรื่องถัดไป">' + svg('<path d="M9.5 5.5 16 12l-6.5 6.5"/>') + '</button></span></div>' +
      '<div class="cx-ex-track">' + EXAMPLES.map(function (x, i) { return '<article class="cx-ex-card" data-th="' + (x.th || '') + '" data-ex="' + i + '" aria-label="ตัวอย่างที่ ' + (i + 1) + ' ' + esc(x.who) + '">' + exStoryHtml(x, i) + '</article>'; }).join('') + '</div>' +
      '<p class="cx-ex-cnt" aria-live="polite"><b>1</b> / ' + EXAMPLES.length + '</p><div class="cx-ex-dots" aria-hidden="true">' + EXAMPLES.map(function (x, i) { return '<i' + (i ? '' : ' class="is-on"') + '></i>'; }).join('') + '</div></section>';
  }
  // ส่งเรื่องตัวอย่างไปช่องผู้ช่วย AI: เติมข้อความเท่านั้น ไม่ส่งเอง ให้ผู้ใช้ตรวจ/แก้ก่อน (โควตาไม่ถูกใช้)
  function bindExAi(card) {
    var b = card.querySelector('[data-ex-ai]'); if (!b) return;
    b.onclick = function () {
      var x = EXAMPLES[+b.dataset.exAi], ta = app.querySelector('#cxAiT'), box = app.querySelector('.cx-ai'); if (!x || !ta || !box) return;
      var txt = (x.who.replace(/ \(.*\)/, '') + ' ' + x.role + ': ' + x.story.replace(/\*\*/g, '') + ' ' + x.q).slice(0, 600);
      ta.value = aiDraft = txt; ta.dispatchEvent(new Event('input', { bubbles: true }));
      var r = box.getBoundingClientRect(); if (r.top < 70 || r.bottom > innerHeight) box.scrollIntoView({ behavior: 'smooth', block: 'center' });
      box.classList.remove('is-fed'); void box.offsetWidth; box.classList.add('is-fed');
      setTimeout(function () { ta.focus({ preventScroll: true }); ta.setSelectionRange(ta.value.length, ta.value.length); }, 380);
      toast('เติมเรื่องลงช่องผู้ช่วยแล้ว ตรวจหรือแก้ แล้วกด "ให้ AI ช่วยกรอก"');
    };
  }
  function bindEx() {
    var sec = app.querySelector('.cx-ex'); if (!sec) return;
    var track = sec.querySelector('.cx-ex-track'), dots = sec.querySelectorAll('.cx-ex-dots i');
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    function idx() { var c = track.querySelector('.cx-ex-card'); if (!c) return 0; var w = c.offsetWidth + 12; return Math.max(0, Math.min(EXAMPLES.length - 1, Math.round(track.scrollLeft / w))); }
    // เปลี่ยนเรื่อง · คอม: ใบเดิมเลื่อนออก+จาง แล้วใบใหม่เลื่อนเข้าตามทิศ (ไม่ไถยาวผ่านทุกใบ) · มือถือ: เลื่อนปกติให้ปัดได้
    var swapping = false;
    function wideEx() { return window.matchMedia && matchMedia('(min-width: 1024px)').matches; }
    function go(i, dir) {
      var cards = track.querySelectorAll('.cx-ex-card'), c = cards[i], k0 = idx(), cur = cards[k0]; if (!c) return;
      var left = c.offsetLeft - track.offsetLeft;
      if (reduce || !wideEx()) { track.scrollTo({ left: left, behavior: reduce ? 'auto' : 'smooth' }); return; }
      if (cur === c || swapping) return;
      swapping = true; sec.style.setProperty('--dir', dir || (i > k0 ? 1 : -1));
      cur.classList.add('is-leave');
      setTimeout(function () {
        track.style.scrollSnapType = 'none'; track.scrollLeft = left; void track.offsetWidth; track.style.scrollSnapType = '';
        cur.classList.remove('is-leave');
        c.classList.remove('is-enter'); void c.offsetWidth; c.classList.add('is-enter');
        setTimeout(function () { c.classList.remove('is-enter'); swapping = false; }, 620);
      }, 210);
    }
    // ให้การ์ดหน้าเรื่องสูงเท่ากันทุกใบ (วัดใบที่สูงสุด แล้วตั้งความสูงขั้นต่ำให้ทุกใบ)
    var storyH = 0;
    function eq() {
      var vs = track.querySelectorAll('.cx-ex-v.is-story'); if (!vs.length) return;
      vs.forEach(function (v) { v.style.minHeight = ''; });
      var m = 0; vs.forEach(function (v) { m = Math.max(m, v.offsetHeight); });
      var ai = document.querySelector('.cx-ai'); if (ai && window.innerWidth >= 1024) m = Math.max(m, ai.offsetHeight - 2); // คอม: การ์ดตัวอย่างสูงเท่ากล่อง AI
      if (track.querySelectorAll('.cx-ex-v.is-story').length === EXAMPLES.length || m > storyH) storyH = m;
      vs.forEach(function (v) { v.style.minHeight = storyH + 'px'; });
    }
    eq(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(eq);
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { if (app.contains(track)) { storyH = 0; eq(); } }, 150); });
    // คอลัมน์ขวา (คอม/โน๊ตบุ๊ค): แผง "มาตราที่ใช้ในเรื่องนี้" ใต้การ์ด AI · เปลี่ยนตามเรื่องที่เปิด · ตัวบทจาก R.SEC (อ้างฉบับกฤษฎีกา)
    var aiEl = app.querySelector('.cx-ai'), side = null, law = null, lawK = -1;
    if (aiEl && !aiEl.parentNode.classList.contains('cx-side')) { side = document.createElement('div'); side.className = 'cx-side'; aiEl.parentNode.insertBefore(side, aiEl); side.appendChild(aiEl); }
    else if (aiEl) side = aiEl.parentNode;
    if (side) { law = document.createElement('aside'); law.className = 'cx-law'; law.setAttribute('aria-live', 'polite'); side.appendChild(law); }
    function lawHide() { if (law) { law.hidden = true; lawK = -1; } }
    lawHide();
    function lawSide(k) {
      if (!law || k === lawK) return; lawK = k;
      var x = EXAMPLES[k], r; try { r = E.run(x.tool, x.inp); } catch (e) { r = null; }
      var ids = (r && r.sec) || [];
      if (!ids.length) { law.hidden = true; return; }
      law.hidden = false;
      var ctx = ((r.steps || []).map(function (s) { return s.d; }).join(' ') + ' ' + (r.used || []).map(function (u) { return u[1]; }).join(' ')).replace(/,/g, '');
      law.innerHTML = '<div class="cx-law-h">' + stk('stamp', 'cx-law-ic') + '<span><b>มาตราที่ใช้ในเรื่องนี้</b><small>' + esc(x.who) + ' · ' + esc(tool(x.tool).short) + '</small></span><em>' + ids.length + ' มาตรา</em></div>' +
        lawSecs(ids, ctx, x.who) +
        '<p class="cx-law-f">ตัวบทย่อจากฉบับของสำนักงานคณะกรรมการกฤษฎีกา · กดลิงก์เพื่ออ่านฉบับเต็ม</p>';
      law.classList.remove('is-sw'); void law.offsetWidth; law.classList.add('is-sw');
    }
    function mark(k) { track.querySelectorAll('.cx-ex-card').forEach(function (c, j) { c.classList.toggle('is-act', j === k); }); var cn = sec.querySelector('.cx-ex-cnt b'); if (cn) cn.textContent = k + 1; var ac = track.querySelectorAll('.cx-ex-card')[k]; if (ac && ac.classList.contains('is-open')) lawSide(k); else lawHide(); }
    mark(0);
    var tm; track.addEventListener('scroll', function () { clearTimeout(tm); tm = setTimeout(function () { var k = idx(); dots.forEach(function (d, j) { d.classList.toggle('is-on', j === k); }); mark(k); var tr = track.getBoundingClientRect(); track.querySelectorAll('.cx-ex-card.is-open').forEach(function (c) { var cr = c.getBoundingClientRect(); if (c._reset && Math.min(cr.right, tr.right) - Math.max(cr.left, tr.left) < cr.width * 0.4) c._reset(); }); arm(); }, 90); }, { passive: true });
    // คอม: เลื่อนเรื่องถัดไปเองทุก 6.5 วิ · หยุดเมื่อชี้เมาส์ เปิดวิธีคิด ใช้คีย์บอร์ด เลื่อนพ้นจอ สลับแท็บ หรือเครื่องร้อน
    var autoMQ = window.matchMedia && matchMedia('(min-width: 1024px) and (hover: hover)'), AUTO = 6500, at = 0, inView = true, hover = false;
    function canAuto() { return !!(autoMQ && autoMQ.matches) && !reduce && inView && !hover && !document.hidden && app.contains(track) && !track.querySelector('.cx-ex-card.is-open') && !sec.querySelector(':focus-visible') && !document.documentElement.classList.contains('vc-cool'); }
    function arm() {
      clearTimeout(at); sec.classList.remove('is-auto');
      if (!canAuto()) return;
      void sec.offsetWidth; sec.classList.add('is-auto');
      at = setTimeout(function () { if (!canAuto()) return arm(); var k = idx(); go(k + 1 >= EXAMPLES.length ? 0 : k + 1, 1); }, AUTO);
    }
    sec.addEventListener('mouseenter', function () { hover = true; arm(); });
    sec.addEventListener('mouseleave', function () { hover = false; arm(); });
    sec.addEventListener('focusin', function () { setTimeout(arm, 0); });
    sec.addEventListener('focusout', function () { setTimeout(arm, 0); });
    document.addEventListener('visibilitychange', function () { if (app.contains(track)) arm(); });
    if (autoMQ && autoMQ.addEventListener) autoMQ.addEventListener('change', function () { if (app.contains(track)) arm(); });
    if ('IntersectionObserver' in window) { var io = new IntersectionObserver(function (es) { if (!app.contains(track)) { io.disconnect(); return; } inView = es[0].isIntersecting; arm(); }, { threshold: 0.5 }); io.observe(track); }
    function step(d) { var n = EXAMPLES.length, k = idx() + d; if (wideEx()) k = (k + n) % n; else k = Math.max(0, Math.min(n - 1, k)); go(k, d); }
    sec.querySelectorAll('[data-ex-nav]').forEach(function (b) { b.onclick = function () { step(+b.dataset.exNav); }; });
    sec.addEventListener('keydown', function (e) { if ((e.key === 'ArrowRight' || e.key === 'ArrowLeft') && !/^(INPUT|TEXTAREA)$/.test(e.target.tagName)) { e.preventDefault(); step(e.key === 'ArrowRight' ? 1 : -1); } });
    var dotsEl = sec.querySelector('.cx-ex-dots'); if (dotsEl) dotsEl.addEventListener('click', function (e) { var d = e.target.closest('i'); if (!d) return; var j = [].indexOf.call(dotsEl.children, d); if (j >= 0) go(j); });
    // ช่วงเฉลยคำตอบ: ตราประทับลง → กระดาษสีสติกเกอร์ปลิวเบา ๆ ครั้งเดียว (ปิดเมื่อลดภาพเคลื่อนไหว/เครื่องร้อน)
    function celebrate(ans) {
      var root = document.documentElement;
      ans.classList.add('is-cele'); // ตั้งลดภาพเคลื่อนไหว: CSS จะเหลือแค่ค่อย ๆ ปรากฏ ไม่ขยับ
      if (reduce || root.classList.contains('vc-cool')) return; // กระดาษสีงดเฉพาะเมื่อลดภาพเคลื่อนไหว หรือเครื่องร้อนจัด
      var C = ['var(--ac)', '#ffd23f', '#fff6ea', '#6fd3b0', '#ff963f', '#9cc8ff'], box = document.createElement('div'); box.className = 'cx-cf'; box.setAttribute('aria-hidden', 'true');
      for (var i = 0; i < 20; i++) {
        var a = (-175 + i * (170 / 19)) * Math.PI / 180, d = 100 + (i * 37 % 90), sh = i % 3;
        box.insertAdjacentHTML('beforeend', '<i class="s' + sh + '" style="--x:' + Math.round(Math.cos(a) * d) + 'px;--y:' + Math.round(Math.sin(a) * d * .8 + 40) + 'px;--r:' + ((i * 53) % 360 - 180) + 'deg;--c:' + C[i % C.length] + ';--dl:' + (i % 4) * 30 + 'ms"></i>');
      }
      ans.appendChild(box);
      try { if (navigator.vibrate) navigator.vibrate(12); } catch (e) {}
      setTimeout(function () { box.remove(); }, 2200);
    }
    function countUp(el, to) {
      var t0 = null, dur = reduce ? 600 : 950; (function f(ts) { if (!t0) t0 = ts; var p = Math.min(1, (ts - t0) / dur), e = 1 - Math.pow(1 - p, 4); el.textContent = E.baht(Math.round(to * e)).split('.')[0]; if (p < 1) requestAnimationFrame(f); })(performance.now());
    }
    function start(card, i) {
      var x = EXAMPLES[i], t = tool(x.tool), r = E.run(x.tool, x.inp); if (!r || r.ok === false) return;
      var steps = r.steps || [], k = 0;
      card.innerHTML = '<div class="cx-ex-v is-steps"><div class="cx-ex-sh">' + stk(x.av, 'cx-ex-av sm') + '<span><b>' + esc(x.who) + '</b><small>' + esc(t.short) + ' · วิธีคิดทีละขั้น</small></span><button type="button" class="cx-ex-back" aria-label="กลับไปอ่านเรื่อง">' + svg('<path d="M4 12a8 8 0 1 0 2.3-5.7M4 4v4.5h4.5"/>') + '</button></div>' +
        '<div class="cx-ex-prog"><i style="width:0"></i></div><small class="cx-ex-pt"></small><ol class="cx-ex-steps"></ol><div class="cx-ex-ans" hidden></div>' +
        '<div class="cx-ex-ctl"><button type="button" class="cx-ex-skip">ข้ามไปดูคำตอบ</button><button type="button" class="cx-ex-next"><span>ขั้นแรก</span>' + svg('<path d="M9.5 5.5 16 12l-6.5 6.5"/>') + '</button></div></div>';
      card.classList.add('is-open'); lawSide(i);
      var ol = card.querySelector('.cx-ex-steps'), next = card.querySelector('.cx-ex-next'), skip = card.querySelector('.cx-ex-skip'), bar = card.querySelector('.cx-ex-prog i'), pt = card.querySelector('.cx-ex-pt'), ans = card.querySelector('.cx-ex-ans');
      function addStep() {
        var st = steps[k], li = document.createElement('li');
        li.innerHTML = '<span class="cx-ex-n">' + stk('n-mark', 'cx-ex-nm') + stk('n-mark-on', 'cx-ex-nm is-on') + '<i>' + ('0' + (k + 1)).slice(-2) + '</i></span><div><b>' + esc(st.t) + '</b><p>' + fmtStep(st.d) + '</p>' + (st.f ? '<code class="is-fx"><i>สูตร</i>' + fmtF(st.f, st.d) + '</code>' : '') + '</div>';
        ol.appendChild(li); k++;
        // ตัวเลขไหลเข้าสูตร: ค่าใต้วงเล็บปีกกาลอยจากตัวเลขเดียวกันในบรรทัดคำนวณลงไปวางที่ของมัน ทีละตัว
        if (reduce || !li.animate) li.querySelectorAll('.fx-v').forEach(function (v) { v.classList.add('is-in'); });
        else li.querySelectorAll('.fx-v').forEach(function (v, j) {
          var src = [].find.call(li.querySelectorAll('p .cx-nm, p .cx-exr'), function (n) { return n.textContent.replace(/[^\d,.]/g, '') === v.textContent.replace(/[^\d,.]/g, ''); });
          v.style.opacity = '0';
          setTimeout(function () {
            var to = v.getBoundingClientRect(), fr = src ? src.getBoundingClientRect() : null;
            var dx = fr ? (fr.left + fr.width / 2) - (to.left + to.width / 2) : 0, dy = fr ? (fr.top + fr.height / 2) - (to.top + to.height / 2) : -14;
            v.style.opacity = '';
            if (src) src.animate([{ color: 'var(--ac)', textShadow: '0 0 10px var(--ac)' }, { color: '', textShadow: 'none' }], { duration: 700, easing: 'ease-out' });
            v.animate([{ transform: 'translate(' + dx + 'px,' + dy + 'px) scale(1.25)', opacity: .2 }, { transform: 'translate(' + dx * .35 + 'px,' + dy * .35 + 'px) scale(1.15)', opacity: 1, offset: .55 }, { transform: 'none', opacity: 1 }], { duration: 650, easing: 'cubic-bezier(.3,.7,.3,1)', fill: 'backwards' });
            v.classList.add('is-in');
          }, 450 + j * 220);
        });
        bar.style.width = Math.round(k / (steps.length + 1) * 100) + '%'; pt.textContent = 'ขั้นที่ ' + k + ' จาก ' + steps.length;
        next.querySelector('span').textContent = k < steps.length ? 'ขั้นต่อไป' : 'ดูคำตอบ';
      }
      function finish() {
        while (k < steps.length) addStep();
        bar.style.width = '100%'; pt.textContent = 'ครบ ' + steps.length + ' ขั้นแล้ว'; pt.classList.add('is-done');
        ans.hidden = false;
        ans.innerHTML = exStamp(r) + '<small>' + esc(r.headline) + '</small><b><span data-cu>0</span><em>' + (r.unit || 'บาท') + '</em></b><ul class="cx-ex-sub">' + String(r.sub || '').replace(/(\d)\.00(?!\d)/g, '$1').split(' · ').filter(Boolean).map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul>' + (x.end ? '<div class="cx-ex-say">' + stk(x.av, 'cx-ex-av sm') + '<span><b>' + esc(x.who.replace(/ \(.*\)/, '')) + '</b>' + esc(x.end) + '</span></div>' : '') +
          '<div class="cx-ex-ab"><button type="button" class="cx-ex-try">' + stk(x.tool) + '<span>ลองกับตัวเลขของคุณ</span>' + svg('<path d="M9.5 5.5 16 12l-6.5 6.5"/>') + '</button><button type="button" class="cx-ex-again">' + svg('<path d="M4 12a8 8 0 1 0 2.3-5.7M4 4v4.5h4.5"/>') + 'อ่านเรื่องอีกครั้ง</button></div>';
        countUp(ans.querySelector('[data-cu]'), r.amount);
        celebrate(ans);
        card.querySelector('.cx-ex-ctl').hidden = true;
        ans.querySelector('.cx-ex-try').onclick = function () { history.pushState(null, '', '#' + x.tool); open(x.tool, JSON.parse(JSON.stringify(x.inp)), true); };
        ans.querySelector('.cx-ex-again').onclick = reset;
      }
      function reset() { card._reset = null; card.classList.remove('is-open'); lawHide(); card.innerHTML = exStoryHtml(x, i); var v = card.querySelector('.cx-ex-v'); if (storyH) v.style.minHeight = storyH + 'px'; card.querySelectorAll('[data-ex-start]').forEach(function (b) { b.onclick = function () { start(card, i); }; }); bindExAi(card); arm(); }
      card._reset = reset; arm();
      next.onclick = function () { if (k < steps.length) addStep(); else finish(); };
      skip.onclick = finish;
      card.querySelector('.cx-ex-back').onclick = reset;
      addStep();
    }
    sec.querySelectorAll('[data-ex-start]').forEach(function (b) { b.onclick = function () { var c = b.closest('.cx-ex-card'); start(c, +c.dataset.ex); }; });
    sec.querySelectorAll('.cx-ex-card').forEach(bindExAi);
  }
  // เผยส่วนต่าง ๆ เมื่อเลื่อนมาถึง (ครั้งเดียว · ปิดเมื่อผู้ใช้ตั้งลดภาพเคลื่อนไหว)
  function reveal() {
    if (!('IntersectionObserver' in window) || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
    var els = app.querySelectorAll('.cx-sit, .cx-browse, .cx-how'); if (!els.length) return;
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { if (el.getBoundingClientRect().top < innerHeight) return; el.classList.add('cx-rv'); io.observe(el); });
  }
  function howHtml() {
    var S = [['cat-all', 'เลือกเรื่องที่ต้องการตรวจสอบ', 'เริ่มจากสถานการณ์ที่ตรงกับคุณ หรือเลือกเครื่องมือตามหมวดกฎหมาย', 'sit', 'ดูสถานการณ์'],
      ['ai', 'กรอกข้อมูลหรือให้ AI ช่วย', 'กรอกเองทีละช่อง หรือเล่าเรื่องให้ผู้ช่วยเลือกเครื่องมือและเติมตัวเลขให้', 'ai', 'เล่าให้ผู้ช่วยฟัง'],
      ['calc', 'รับผลคำนวณพร้อมหลักกฎหมาย', 'เห็นยอดเงิน วิธีคิดทีละขั้น มาตราที่รองรับ และสิ่งที่ควรทำต่อ', 'all', 'ดูเครื่องมือทั้งหมด']];
    // ภาพย่อแต่ละขั้น (คอม) · ใช้ข้อมูลจริงจากตัวอย่างแรก + สถานการณ์จริง
    var A = [], x0 = EXAMPLES[0], r0 = null; try { r0 = E.run(x0.tool, x0.inp); } catch (e) {}
    A[0] = '<div class="ha-g">' + R.situations.slice(0, 4).map(function (z, j) { return '<span class="ha-t' + (j === 0 ? ' is-on' : '') + '">' + stk(z.stk) + '<b>' + esc(z.t.split(' / ')[0].split(' ')[0]) + '</b></span>'; }).join('') + '</div><svg class="ha-cur" viewBox="0 0 24 24"><path d="M5 3l14 8-6 1.5L10 19z"/></svg>';
    A[1] = '<div class="ha-c"><p class="ha-u">บริษัทเลิกจ้าง ทำงานมา 4 ปีกว่า เงินเดือน 18,000</p><p class="ha-a"><span class="ha-dots"><i></i><i></i><i></i></span><span class="ha-r">' + stk('ai') + 'ใช้เครื่องมือ “' + esc(tool(x0.tool).short) + '”</span></p></div>';
    if (r0) A[2] = '<div class="ha-rc"><small>' + esc(tool(x0.tool).short) + ' · ' + esc(x0.who) + '</small><b><span>฿</span>' + E.baht(r0.amount).split('.')[0] + '</b><span class="ha-ln"><i></i><i></i><i></i></span>' + (r0.sec && R.SEC[r0.sec[0]] ? '<em>ม. ' + esc(R.SEC[r0.sec[0]].no) + '</em>' : '') + '</div>';
    return '<section class="cx-how" aria-labelledby="cxHowH"><p class="cx-eb">ใช้งานง่ายใน 3 ขั้น</p><h2 id="cxHowH">กฎหมายที่ซับซ้อน <span>เริ่มต้นได้ง่ายกว่าที่คิด</span></h2><ol>' + S.map(function (x, i) {
      return '<li>' + (A[i] ? '<div class="cx-how-art" aria-hidden="true">' + A[i] + '</div>' : '') + '<span class="cx-how-n">ขั้นที่ ' + (i + 1) + '</span><span class="cx-how-ic">' + stk(x[0]) + '</span><b>' + x[1] + '</b><p>' + x[2] + '</p><button type="button" data-how="' + x[3] + '">' + x[4] + svg('<path d="M9.5 5.5 16 12l-6.5 6.5"/>') + '</button></li>';
    }).join('') + '</ol></section>';
  }
  function bindHow() {
    app.querySelectorAll('[data-how]').forEach(function (b) {
      b.onclick = function () {
        var k = b.dataset.how, el = k === 'sit' ? app.querySelector('.cx-sit') : k === 'ai' ? app.querySelector('.cx-ai') : app.querySelector('.cx-browse');
        if (!el) return; el.scrollIntoView({ behavior: 'smooth', block: k === 'ai' ? 'center' : 'start' });
        if (k === 'ai') setTimeout(function () { var ta = app.querySelector('#cxAiT'); if (ta) ta.focus({ preventScroll: true }); }, 450);
      };
    });
  }
  function home() {
    document.title = 'คำนวณสิทธิตามกฎหมาย · Vellum';
    journey = null; setCrumb(null);
    app.innerHTML = '<div class="cx-home' + (homeSeen ? '' : ' is-intro') + '">' + heroHtml() + sitHtml() + aiBoxHtml() + exHtml() + howHtml() +
      '<div class="cx-browse"><form class="cx-search" role="search" novalidate><label class="cx-sr" for="cxQ">ค้นหาเครื่องมือ</label>' + svg('<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/>') +
      '<input id="cxQ" type="search" enterkeyhint="search" autocomplete="off" placeholder="ค้นหา เช่น เงินเดือน ถูกเลิกจ้าง ดอกเบี้ย" value="' + esc(q) + '"><kbd class="cx-kbd" aria-hidden="true"' + (q ? ' hidden' : '') + '>/</kbd><button type="button" class="cx-q-x" aria-label="ล้างคำค้น"' + (q ? '' : ' hidden') + '>×</button></form>' +
      '<div class="cx-browse-b"></div></div>' +
      '<p class="cx-soon">เครื่องมือจะเพิ่มทีละเรื่อง เฉพาะเรื่องที่ตรวจสูตรกับแหล่งทางการแล้ว</p></div>';
    homeSeen = true;
    var body = app.querySelector('.cx-browse-b'), inp = app.querySelector('#cxQ'), x = app.querySelector('.cx-q-x');
    function paint(swap) {
      body.innerHTML = q.trim() ? '<section class="cx-res-s">' + resultsHtml() + '</section>' : catsHtml() + recentHtml() + '<section class="cx-all" aria-labelledby="cxAllH"><h2 class="cx-sh" id="cxAllH">' + (curCat === 'all' ? 'เครื่องมือทั้งหมด' : 'เครื่องมือในหมวดนี้') + '</h2><div class="cx-groups' + (swap ? ' is-swap' : '') + '">' + groupsHtml() + '</div></section>';
      body.querySelectorAll('[data-cat]').forEach(function (b) {
        b.onclick = function () {
          if (curCat === b.dataset.cat) return;
          curCat = b.dataset.cat; paint(true);
          var h = body.querySelector('.cx-all'); if (h && h.getBoundingClientRect().top > innerHeight * .7) h.scrollIntoView({ behavior: 'smooth', block: 'start' });
        };
      });
      var toAi = body.querySelector('[data-to-ai]');
      if (toAi) toAi.onclick = function () { var ta = app.querySelector('#cxAiT'); if (!ta.value.trim()) { ta.value = aiDraft = q; app.querySelector('.cx-ai-n b').textContent = q.length; } app.querySelector('.cx-ai').scrollIntoView({ behavior: 'smooth', block: 'start' }); setTimeout(function () { ta.focus({ preventScroll: true }); }, 350); };
    }
    paint(false);
    var kb = app.querySelector('.cx-kbd');
    inp.addEventListener('input', function () { q = inp.value; x.hidden = !q; if (kb) kb.hidden = !!q; paint(false); });
    if (!window._cxSlash) { window._cxSlash = 1; document.addEventListener('keydown', function (e) { var i2 = document.getElementById('cxQ'); if (e.key !== '/' || !i2 || /^(INPUT|TEXTAREA|SELECT)$/.test((document.activeElement || {}).tagName || '')) return; e.preventDefault(); i2.focus(); i2.scrollIntoView({ behavior: 'smooth', block: 'center' }); }); }
    app.querySelector('.cx-search').addEventListener('submit', function (e) { e.preventDefault(); inp.blur(); });
    x.onclick = function () { q = ''; inp.value = ''; x.hidden = true; if (kb) kb.hidden = false; paint(false); inp.focus(); };
    app.querySelectorAll('[data-sit]').forEach(function (a) {
      a.onclick = function (e) { e.preventDefault(); startJourney(a.dataset.sit); };
    });
    bindEx();
    bindAiBox();
    reveal(); ldBind(); sbw(); bindHow();
    window.scrollTo(0, 0);
  }

  /* ---------- เกิดอะไรขึ้นกับคุณ → เส้นทางหลายเครื่องมือ ---------- */
  var journey = null;
  function sit(id) { for (var i = 0; i < R.situations.length; i++) if (R.situations[i].id === id) return R.situations[i]; return null; }
  function sitHtml() {
    var HU = [24, 205, 268, 45, 160, 330, 190, 12];
    return '<section class="cx-sit" aria-labelledby="cxSitH"><div class="cx-sit-hd"><div><p class="cx-eb">เริ่มจากเรื่องของคุณ</p><h2 class="cx-sh" id="cxSitH">เกิดอะไรขึ้นกับคุณ?</h2></div><p class="cx-sit-sub">แตะสถานการณ์ที่ใกล้เคียงที่สุด แล้วเราจะพาไปคำนวณทีละเรื่องจนครบ</p></div><div class="cx-sit-g">' + R.situations.map(function (x, i) {
      var eg = ''; if (i === 0) { var xe = EXAMPLES.filter(function (e) { return e.tool === x.tools[0]; })[0]; if (xe) { try { var re = E.run(xe.tool, xe.inp); eg = '<span class="cx-st-eg"><small>ตัวอย่างในเว็บ</small><span>' + esc(xe.who) + ' ทำงาน 4 ปีกว่า เงินเดือน 18,000</span><b>อย่างน้อย ฿' + E.baht(re.amount).split('.')[0] + '</b></span>'; } catch (e) {} } }
      var tl = x.tools.map(function (id) { var t = tool(id); return t ? '<i>' + esc(t.short) + '</i>' : ''; }).join('');
      return '<a class="cx-st' + (i === 0 ? ' is-ft' : '') + (i === R.situations.length - 1 && R.situations.length % 4 === 0 ? ' is-wd' : '') + '" href="#' + x.tools[0] + '" data-sit="' + x.id + '" style="--h:' + HU[i % HU.length] + '"><span class="cx-st-bg" aria-hidden="true">' + stk(x.stk) + '</span>' + (i === 0 ? '<span class="cx-st-pop">แนะนำ</span>' : '') + '<span class="cx-st-ic">' + stk(x.stk) + '</span><span class="cx-st-tx"><b>' + esc(x.t) + '</b><small>' + esc(x.s) + '</small></span><span class="cx-st-tl">' + tl + '</span>' + eg + '<em class="cx-st-go"><small>' + (i === 0 ? 'เริ่มคำนวณ' : x.tools.length > 1 ? 'พาไปครบ ' + x.tools.length + ' เรื่อง' : 'เริ่มเลย') + '</small>' + svg('<path d="M5 12h14M13 6l6 6-6 6"/>') + '</em></a>';
    }).join('') + '</div></section>';
  }
  function startJourney(id) {
    var x = sit(id); if (!x) return;
    journey = { sid: id, tools: x.tools.slice(), i: 0 };
    history.pushState(null, '', '#' + x.tools[0]);
    open(x.tools[0], x.preset || null);
  }
  function optOk(f, v) { return !f.opts || f.opts.some(function (o) { return o[0] === v; }); }
  // ส่งค่าที่กรอกแล้วไปเครื่องมือถัดไป (เฉพาะช่องที่มีความหมายเดียวกัน)
  function carry(fromId, toId, inp, res) {
    var to = tool(toId), out = {}, x = journey && sit(journey.sid);
    if (x && x.preset) Object.keys(x.preset).forEach(function (k) { out[k] = x.preset[k]; });
    to.fields.forEach(function (f) {
      if (f.type === 'rows' || inp[f.k] == null || inp[f.k] === '') return;
      if (f.k === 'wage' && fromId === 'severance' && inp.wageType !== 'monthly') return;
      if (optOk(f, inp[f.k])) out[f.k] = inp[f.k];
    });
    if (fromId === 'notice' && toId === 'severance' && inp.wage) out.wageType = 'monthly';
    if (toId === 'courtFee' && res && !res.blocked && res.amount > 0) {
      var claim = fromId === 'interest' ? (Number(String(inp.principal || 0).replace(/,/g, '')) + res.amount) : res.amount;
      out.court = 'civil'; out.kind = 'money'; out.claim = String(Math.round(claim * 100) / 100);
    }
    return out;
  }
  function goJourney(i) {
    if (!journey || i < 0 || i >= journey.tools.length) return;
    var from = state.id, to = journey.tools[i], inp = state.resInp || visibleInp();
    var pre = carry(from, to, inp, state.res);
    journey.i = i;
    history.pushState(null, '', '#' + to);
    open(to, pre);
  }
  function journeyHtml() {
    if (!journey) return '';
    var x = sit(journey.sid);
    return '<nav class="cx-jr" aria-label="ขั้นตอนในเรื่องนี้"><div class="cx-jr-h"><small>เรื่องของคุณ</small><b>' + esc(x.t) + '</b><button type="button" class="cx-jr-x" aria-label="ออกจากเส้นทางนี้">×</button></div><ol>' +
      journey.tools.map(function (id, i) { var t = tool(id); return '<li class="' + (i === journey.i ? 'is-on' : i < journey.i ? 'is-done' : '') + '"><button type="button" data-jr="' + i + '"' + (i === journey.i ? ' aria-current="step"' : '') + '><i>' + (i < journey.i ? '✓' : i + 1) + '</i><span>' + esc(t.short) + '</span></button></li>'; }).join('') + '</ol></nav>';
  }
  function bindJourney() {
    var n = app.querySelector('.cx-jr'); if (!n) return;
    n.querySelector('.cx-jr-x').onclick = function () { journey = null; n.remove(); var j = app.querySelector('.cx-jnext'); if (j) j.remove(); };
    n.querySelectorAll('[data-jr]').forEach(function (b) { b.onclick = function () { var i = +b.dataset.jr; if (i !== journey.i) goJourney(i); }; });
  }

  /* ---------- ทำอะไรต่อ (ขั้นตอน · เอกสาร · หน่วยงาน) ---------- */
  var RELATED = { severance: ['notice'], notice: ['severance'], interest: ['debt', 'courtFee'], debt: ['courtFee', 'interest'] };
  var DOCS = 'vcCalcDocs1';
  function getDocs() { try { return JSON.parse(localStorage.getItem(DOCS) || '{}'); } catch (e) { return {}; } }
  function libQ(s) { return '/library?q=' + encodeURIComponent((s.law.replace(/ พ\.ศ\. \d+/, '')) + (s.no !== '—' && !/^ตาราง/.test(s.no) ? ' มาตรา ' + s.no.split(' ')[0].split('–')[0] : '')); }
  function nextHtml(t, r) {
    var n = R.next[t.id], out = '';
    if (journey && journey.i < journey.tools.length - 1) {
      var nt = tool(journey.tools[journey.i + 1]);
      out += '<button type="button" class="cx-jnext" data-jnext>' + stk(nt.id) + '<span><small>ขั้นต่อไปในเรื่องนี้ (' + (journey.i + 2) + '/' + journey.tools.length + ')</small><b>' + esc(nt.name) + '</b><em>ใช้ข้อมูลที่กรอกไว้ให้ ไม่ต้องกรอกซ้ำ</em></span>' + svg('<path d="M9.5 6 15.5 12l-6 6"/>') + '</button>';
    } else if (!journey && RELATED[t.id]) {
      out += '<div class="cx-rel"><span>คำนวณต่อ</span>' + RELATED[t.id].map(function (id) { var x = tool(id); return '<button type="button" data-rel="' + id + '">' + stk(id) + esc(x.short) + '</button>'; }).join('') + '</div>';
    }
    if (!n) return out;
    var srcs = [], seen = {};
    n.steps.forEach(function (st) { (st.src || []).concat((st.sec || []).reduce(function (a, k) { return a.concat(R.SEC[k] ? R.SEC[k].src || [] : []); }, [])).forEach(function (x) { if (!seen[x]) { seen[x] = 1; srcs.push(R.SRC[x]); } }); });
    var done = getDocs()[t.id] || [];
    out += '<section class="cx-blk cx-next" aria-labelledby="cxNextH"><h3 id="cxNextH">' + stk('spark') + 'ทำอะไรต่อ</h3><p class="cx-blkh">ขั้นตอนตามกฎหมายและหน่วยงานที่ช่วยได้</p>' +
      '<ol class="cx-nx">' + n.steps.map(function (st) {
        return '<li><b>' + esc(st.t) + '</b><p>' + esc(st.d) + '</p>' + ((st.sec || []).length ? '<span class="cx-nsec">' + st.sec.map(function (k) { var s = R.SEC[k]; return s ? '<a href="' + esc(libQ(s)) + '">' + (s.no === '—' ? esc(s.law) : 'ม.' + esc(s.no)) + ' <small>' + esc(s.law.replace(/ พ\.ศ\. \d+/, '').replace('พระราชบัญญัติ', 'พ.ร.บ.')) + '</small></a>' : ''; }).join('') + '</span>' : '') + '</li>';
      }).join('') + '</ol>' +
      (n.docs && n.docs.length ? '<div class="cx-docs"><h4>เอกสารที่ควรเตรียม <small data-docn></small></h4><ul>' + n.docs.map(function (d, i) { return '<li><label><input type="checkbox" data-doc="' + i + '"' + (done[i] ? ' checked' : '') + '><span>' + esc(d) + '</span></label></li>'; }).join('') + '</ul></div>' : '') +
      '<div class="cx-calls"><h4>ติดต่อขอความช่วยเหลือ</h4><div>' + n.call.map(function (k) { var c = R.CALL[k]; return c.tel ? '<a class="cx-call" href="tel:' + c.tel + '"><b>' + c.tel + '</b><span>' + esc(c.n) + '</span></a>' : '<a class="cx-call is-web" href="' + esc(c.url) + '" target="_blank" rel="noopener"><b>' + esc(c.label) + '</b><span>' + esc(c.n) + '</span></a>'; }).join('') + '</div></div>' +
      '<details class="cx-nsrc"><summary>ที่มาของข้อมูลส่วนนี้ · ตรวจล่าสุด ' + thDateISO(R.nextVerified) + '</summary><ul>' + srcs.map(function (o) { return '<li><a href="' + esc(o.url) + '" target="_blank" rel="noopener">' + esc(o.name) + ' ↗</a></li>'; }).join('') + '</ul></details></section>';
    return out;
  }
  function bindNext(out, t) {
    var j = out.querySelector('[data-jnext]'); if (j) j.onclick = function () { goJourney(journey.i + 1); };
    out.querySelectorAll('[data-rel]').forEach(function (b) { b.onclick = function () { var to = b.dataset.rel, pre = carry(state.id, to, state.resInp || visibleInp(), state.res); history.pushState(null, '', '#' + to); open(to, pre); }; });
    var box = out.querySelector('.cx-docs'); if (!box) return;
    var cnt = box.querySelector('[data-docn]');
    function paint() { var c = box.querySelectorAll('[data-doc]'), k = 0; c.forEach(function (x) { if (x.checked) k++; }); cnt.textContent = k + '/' + c.length; }
    box.querySelectorAll('[data-doc]').forEach(function (c) { c.onchange = function () { var all = getDocs(), a = all[t.id] || []; a[+c.dataset.doc] = c.checked; all[t.id] = a; try { localStorage.setItem(DOCS, JSON.stringify(all)); } catch (e) {} paint(); }; });
    paint();
  }

  /* ---------- AI: เล่าสถานการณ์ → กรอกช่องให้ (ฟรีจำกัดครั้งต่อวัน · AI ไม่คำนวณ) ---------- */
  var aiLeft = null, aiDraft = '';
  function api(path, body) {
    return fetch('/api/calc/' + path, body ? { method: 'POST', headers: { 'content-type': 'application/json' }, credentials: 'same-origin', body: JSON.stringify(body) } : { credentials: 'same-origin' })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok) { var e = new Error((j.error || 'ระบบ AI ไม่พร้อมในตอนนี้ ลองใหม่ภายหลัง') + (j.code ? ' · รหัส ' + j.code : '')); e.left = j.left; throw e; } return j; }); });
  }
  // คำตอบสำเร็จรูปของข้อความตัวอย่าง (ปุ่ม "ลองตัวอย่าง"): ไม่เรียก AI ไม่หักโควตา · ค่าทุกช่องคัดจากข้อความตัวอย่างตรงตัว
  var AI_FIXED = {
    'ได้เงินเดือน 18,000 บาท ทำงานมา 4 ปี เพิ่งถูกเลิกจ้างโดยไม่มีความผิด ได้ค่าชดเชยเท่าไร': { tool: 'severance',
      fields: { reason: 'dismissed', wageType: 'monthly', wage: '18000', tMode: 'length', years: '4' },
      quotes: { reason: 'ถูกเลิกจ้างโดยไม่มีความผิด', wageType: 'ได้เงินเดือน 18,000 บาท', wage: '18,000 บาท', tMode: 'ทำงานมา 4 ปี', years: 'ทำงานมา 4 ปี' }, question: '' },
    'เงินเดือน 15,000 บาท เดือนนี้ทำโอทีวันทำงาน 10 ชั่วโมง ต้องได้ค่าล่วงเวลาเท่าไร': { tool: 'overtime',
      fields: { wageType: 'monthly', wage: '15000', otWorkday: '10' },
      quotes: { wageType: 'เงินเดือน 15,000 บาท', wage: '15,000 บาท', otWorkday: 'ทำโอทีวันทำงาน 10 ชั่วโมง' }, question: 'ปกติทำงานวันละกี่ชั่วโมง? (ถ้า 8 ชั่วโมง ไม่ต้องแก้)' },
    'เงินเดือน 50,000 บาท ทั้งปีไม่มีรายได้อื่น ต้องเสียภาษีเงินได้ปีละเท่าไร': { tool: 'incomeTax',
      fields: { mode: 'salary', monthly: '50000', months: '12', bonus: '0' },
      quotes: { mode: 'เงินเดือน 50,000 บาท', monthly: '50,000 บาท', months: 'ทั้งปี', bonus: 'ไม่มีรายได้อื่น' }, question: 'มีค่าลดหย่อนอื่นนอกจากส่วนตัวไหม เช่น ประกันสังคม ประกันชีวิต? (ถ้าไม่มี เว้นว่างได้)' },
    'จะฟ้องเรียกเงินคืน 1,000,000 บาท ต้องเสียค่าขึ้นศาลเท่าไร': { tool: 'courtFee',
      fields: { kind: 'money', claim: '1000000' },
      quotes: { kind: 'ฟ้องเรียกเงินคืน', claim: '1,000,000 บาท' }, question: 'เป็นคดีประเภทไหน: คดีแพ่งทั่วไป คดีแรงงาน หรือผู้บริโภคฟ้องผู้ขาย?' }
  };
  // ฉากรอ AI (กลางจอ): เรดาร์สแกนกระดาษเรื่องที่เล่า · ตัวเลขจริงจากข้อความลอยออกมาทีละตัว · สถานะเปลี่ยนเป็นขั้น
  var aiLd = null, aiLdT = 0;
  function aiLoadShow(text) {
    aiLoadHide(true);
    var toks = (String(text).match(/\d[\d,]*(?:\.\d+)?\s?(?:บาท|ปี|เดือน|วัน|ชั่วโมง|ชม\.?|%|เท่า)?/g) || []).map(function (x) { return x.trim(); }).filter(function (x, i, a) { return x.length > 1 && a.indexOf(x) === i; }).slice(0, 5);
    var POS = [[14, 22], [80, 18], [88, 64], [10, 70], [50, 92]];
    var ST = ['กำลังอ่านเรื่องที่คุณเล่า', 'ค้นหาตัวเลขและวันที่ในข้อความ', 'เทียบกับเครื่องมือตามกฎหมาย', 'เตรียมกรอกช่องให้'];
    aiLd = document.createElement('div'); aiLd.className = 'cx-aild'; aiLd.setAttribute('role', 'status'); aiLd.setAttribute('aria-live', 'polite');
    aiLd.innerHTML = '<div class="aild-card"><div class="aild-radar" aria-hidden="true"><i class="r1"></i><i class="r2"></i><i class="r3"></i><i class="sweep"></i>' +
      '<svg class="aild-doc" viewBox="0 0 64 80"><path d="M8 4h36l14 14v54a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4V8a4 4 0 0 1 4-4z" fill="#fbf4e3"/><path d="M44 4v14h14" fill="#e9d9b4"/><g fill="#2a2112" fill-opacity=".18"><rect x="12" y="26" width="34" height="4" rx="2"/><rect x="12" y="36" width="40" height="4" rx="2"/><rect x="12" y="46" width="28" height="4" rx="2"/><rect x="12" y="56" width="36" height="4" rx="2"/></g><rect class="aild-beam" x="6" y="20" width="52" height="3" rx="1.5" fill="#ffb067"/></svg>' +
      toks.map(function (t, i) { return '<span class="aild-tok" style="left:' + POS[i][0] + '%;top:' + POS[i][1] + '%;--d:' + (0.5 + i * 0.55) + 's">' + esc(t) + '</span>'; }).join('') + '</div>' +
      '<b class="aild-t">ผู้ช่วย AI กำลังทำงาน</b><p class="aild-s"><span>' + ST[0] + '</span><i></i><i></i><i></i></p><div class="aild-bar"><i></i></div><small class="aild-n">AI แค่อ่านและกรอกช่อง · ตัวเลขคิดตามสูตรกฎหมายในเครื่องคำนวณ</small></div>';
    document.body.appendChild(aiLd);
    requestAnimationFrame(function () { if (aiLd) aiLd.classList.add('is-in'); });
    var k = 0; aiLdT = setInterval(function () { if (!aiLd) return; k = Math.min(k + 1, ST.length - 1); var sp = aiLd.querySelector('.aild-s span'); sp.classList.remove('is-sw'); void sp.offsetWidth; sp.textContent = ST[k]; sp.classList.add('is-sw'); }, 1100);
  }
  function aiLoadHide(now) {
    clearInterval(aiLdT); var el = aiLd; aiLd = null; if (!el) return;
    if (now) { el.remove(); return; }
    el.classList.remove('is-in'); el.classList.add('is-out'); setTimeout(function () { el.remove(); }, 320);
  }
  function leftTxt() { return aiLeft == null ? '' : aiLeft > 0 ? 'วันนี้ใช้ได้อีก ' + aiLeft + ' ครั้ง' : 'วันนี้ใช้ครบแล้ว พรุ่งนี้ใช้ได้อีก'; }
  function paintLeft() { app.querySelectorAll('[data-ai-left]').forEach(function (x) { x.textContent = leftTxt(); }); app.querySelectorAll('[data-ai-pill]').forEach(function (x) { x.textContent = pillTxt(); x.classList.toggle('is-out', aiLeft === 0); }); }
  var AI_EX = [
    ['ถูกเลิกจ้าง', 'ได้เงินเดือน 18,000 บาท ทำงานมา 4 ปี เพิ่งถูกเลิกจ้างโดยไม่มีความผิด ได้ค่าชดเชยเท่าไร'],
    ['ค่าโอที', 'เงินเดือน 15,000 บาท เดือนนี้ทำโอทีวันทำงาน 10 ชั่วโมง ต้องได้ค่าล่วงเวลาเท่าไร'],
    ['ภาษีเงินเดือน', 'เงินเดือน 50,000 บาท ทั้งปีไม่มีรายได้อื่น ต้องเสียภาษีเงินได้ปีละเท่าไร'],
    ['ค่าขึ้นศาล', 'จะฟ้องเรียกเงินคืน 1,000,000 บาท ต้องเสียค่าขึ้นศาลเท่าไร']
  ];
  function pillTxt() { return aiLeft == null ? 'ใช้ฟรี' : aiLeft > 0 ? 'ฟรี · เหลือ ' + aiLeft : 'วันนี้ครบแล้ว'; }
  var AI_EX_STK = ['severance', 'overtime', 'incomeTax', 'courtFee'];
  function aiBoxHtml() {
    return '<section class="cx-ai" aria-labelledby="cxAiH"><div class="cx-ai-glow" aria-hidden="true"></div>' +
      '<div class="cx-ai-h"><span class="cx-ai-ic" aria-hidden="true">' + stk('ai') + '</span><div class="cx-ai-ht"><h2 id="cxAiH">ผู้ช่วย AI กรอกให้</h2><span class="cx-ai-on"><i></i>พร้อมช่วย</span></div><span class="cx-ai-pill" data-ai-pill>' + pillTxt() + '</span></div>' +
      '<p class="cx-ai-bub">เล่าสั้น ๆ ว่าเกิดอะไรขึ้น เงินเดือนเท่าไร ทำงานกี่ปี เดี๋ยวผมเลือกเครื่องมือและกรอกตัวเลขให้</p>' +
      '<ol class="cx-ai-how" aria-label="ผู้ช่วยทำงานอย่างไร"><li><i>1</i>คุณเล่าเรื่อง</li><li><i>2</i>AI เลือกเครื่องมือและกรอกตัวเลขที่พบ</li><li><i>3</i>คุณตรวจแล้วกดคำนวณเอง</li></ol>' +
      '<form class="cx-ai-f" novalidate><div class="cx-ai-ring"><div class="cx-ai-box"><label class="cx-sr" for="cxAiT">เล่าสถานการณ์ของคุณ</label><textarea id="cxAiT" maxlength="600" rows="2" placeholder="พิมพ์เรื่องของคุณที่นี่…">' + esc(aiDraft) + '</textarea>' +
      '<div class="cx-ai-row"><span class="cx-ai-n" aria-label="จำนวนตัวอักษร"><b>' + aiDraft.length + '</b>/600</span><button type="submit" class="cx-ai-go">' + stk('spark') + '<span>ให้ AI ช่วยกรอก</span></button></div></div></div>' +
      '<div class="cx-ai-ex"><span>ลองตัวอย่าง</span><div>' + AI_EX.map(function (x, i) { return '<button type="button" data-ex="' + i + '">' + stk(AI_EX_STK[i]) + esc(x[0]) + '</button>'; }).join('') + '</div></div>' +
      '<ul class="cx-ai-trust"><li>' + svg('<rect x="5" y="10.5" width="14" height="9.5" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>') + 'ใช้เฉพาะที่คุณพิมพ์</li><li>' + svg('<path d="M5 12.5l4 4L19 7"/>') + 'ไม่เดาตัวเลข</li><li>' + svg('<circle cx="12" cy="12" r="8.5"/><path d="M12 8v4.5M12 16v.01"/>') + 'ไม่ใช่คำปรึกษากฎหมาย</li></ul>' +
      '<div class="cx-ai-out" aria-live="polite"></div></form></section>';
  }
  function bindAiBox() {
    var f = app.querySelector('.cx-ai-f'); if (!f) return;
    var ta = f.querySelector('textarea'), n = f.querySelector('.cx-ai-n b'), out = f.querySelector('.cx-ai-out'), go = f.querySelector('.cx-ai-go');
    var how = app.querySelector('.cx-ai-how');
    function stp() { if (how) how.dataset.st = f.closest('.cx-ai').classList.contains('is-busy') ? '2' : ta.value.trim().length >= 8 ? '2' : '1'; }
    stp();
    new MutationObserver(stp).observe(f.closest('.cx-ai'), { attributes: true, attributeFilter: ['class'] });
    ta.addEventListener('input', function () { aiDraft = ta.value; n.textContent = ta.value.length; out.innerHTML = ''; stp(); });
    f.querySelectorAll('[data-ex]').forEach(function (b) { b.onclick = function () {
      ta.value = aiDraft = AI_EX[+b.dataset.ex][1]; n.textContent = ta.value.length; out.innerHTML = ''; stp();
      var box = f.querySelector('.cx-ai-box'); box.classList.remove('is-fill'); box.offsetWidth; box.classList.add('is-fill');
      ta.focus({ preventScroll: true }); ta.setSelectionRange(ta.value.length, ta.value.length);
    }; });
    if (aiLeft == null) api('quota').then(function (j) { aiLeft = j.left; paintLeft(); }, function () {});
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var text = ta.value.trim();
      if (text.length < 8) { out.innerHTML = '<p class="cx-ai-msg">เล่าให้ละเอียดขึ้นอีกนิด เช่น เงินเดือน ระยะเวลาทำงาน และเกิดอะไรขึ้น</p>'; ta.focus(); return; }
      go.disabled = true; go.classList.add('is-busy'); f.closest('.cx-ai').classList.add('is-busy'); go.querySelector('span').textContent = 'กำลังอ่านข้อความ…'; out.innerHTML = '<div class="cx-ai-think" role="status"><span aria-hidden="true"><i></i><i></i><i></i></span>กำลังอ่านเรื่องของคุณ แล้วเลือกเครื่องมือที่ตรงที่สุด</div>';
      aiLoadShow(text);
      var fx = AI_FIXED[text.replace(/\s+/g, ' ')];
      (fx ? new Promise(function (ok) { setTimeout(function () { ok(Object.assign({ left: aiLeft, fixed: true }, fx)); }, 1700); }) : api('parse', { text: text })).then(function (j) {
        aiLoadHide();
        if (j.left != null) aiLeft = j.left; paintLeft();
        if (!j.tool) {
          out.innerHTML = '<p class="cx-ai-msg">ยังไม่มีเครื่องมือที่ตรงกับเรื่องนี้' + (j.unsupported ? ' (' + esc(j.unsupported) + ')' : '') + ' ลองเลือกจากรายการด้านล่าง หรือเล่าใหม่ให้ชัดว่าต้องการคำนวณอะไร</p>';
          return;
        }
        var t = tool(j.tool), preset = {}, keys = Object.keys(j.fields || {});
        keys.forEach(function (k) { preset[k] = j.fields[k]; });
        // ช่องที่ AI กรอก ถ้าแสดงเฉพาะบางโหมด ให้เปิดโหมดนั้น (เช่น ใส่ "ทำงานมา 4 ปี" → โหมดจำนวนปี)
        keys.forEach(function (k) { var fd = t.fields.filter(function (x) { return x.k === k; })[0]; if (fd && fd.showIf && !(fd.showIf[0] in j.fields)) preset[fd.showIf[0]] = fd.showIf[1]; });
        history.pushState(null, '', '#' + t.id);
        open(t.id, preset, false, { quotes: j.quotes || {}, question: j.question || '', keys: keys, fixed: !!j.fixed, cached: !!j.cached, text: text });
      }, function (err) {
        aiLoadHide();
        if (err.left != null) { aiLeft = err.left; paintLeft(); }
        out.innerHTML = '<p class="cx-ai-msg is-err">' + esc(err.message) + '</p>';
      }).then(function () { go.disabled = false; go.classList.remove('is-busy'); var cd = f.closest('.cx-ai'); if (cd) cd.classList.remove('is-busy'); go.querySelector('span').textContent = 'ให้ AI ช่วยกรอก'; });
    });
  }
  function labelOf(t, k) { var f = t.fields.filter(function (x) { return x.k === k; })[0]; return f ? f.label : k; }
  function valOf(t, k, v) {
    var f = t.fields.filter(function (x) { return x.k === k; })[0]; if (!f) return v;
    if (f.opts) { var o = f.opts.filter(function (x) { return x[0] === v; })[0]; return o ? o[1] : v; }
    if (f.type === 'date') return thDateISO(v);
    var u = unitOf(f, state.inp); return Number(v).toLocaleString('en-US', { maximumFractionDigits: 2 }) + (u ? ' ' + u : '');
  }
  // กล่อง "AI กรอกให้": ซ้าย = เรื่องที่ผู้ใช้เล่า ไฮไลต์ส่วนที่ AI ดึงไป (มีเลขกำกับ) · ขวา = ช่องที่กรอก เลขตรงกับไฮไลต์
  var AIB_HU = [28, 205, 160, 265, 330, 45, 190, 12];
  function aiBannerHtml(t, ai) {
    var CK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4 4L19 7"/></svg>';
    var ks = ai.keys.filter(function (k) { return ai.quotes[k]; }), txt = String(ai.text || ''), spans = [], numOf = {};
    ks.map(function (k) { return ai.quotes[k]; }).filter(function (q, i, a) { return a.indexOf(q) === i; }).sort(function (a, b) { return b.length - a.length; }).forEach(function (q) {
      var at = txt.indexOf(q);
      if (at < 0) return;
      var inside = spans.filter(function (sp) { return at >= sp.a && at + q.length <= sp.b; })[0];
      if (inside) { numOf[q] = inside; return; }
      if (spans.some(function (sp) { return at < sp.b && at + q.length > sp.a; })) return;
      spans.push({ a: at, b: at + q.length, n: 0 });
      numOf[q] = spans[spans.length - 1];
    });
    spans.sort(function (x, y) { return x.a - y.a; }).forEach(function (sp, i) { sp.n = i + 1; });
    Object.keys(numOf).forEach(function (q) { if (typeof numOf[q] === 'object') numOf[q] = numOf[q].n; });
    var story = '', pos = 0;
    spans.forEach(function (sp) { story += esc(txt.slice(pos, sp.a)) + '<mark data-n="' + sp.n + '" style="--h:' + AIB_HU[(sp.n - 1) % 8] + '">' + esc(txt.slice(sp.a, sp.b)) + '</mark>'; pos = sp.b; });
    story += esc(txt.slice(pos));
    var rows = ks.slice().sort(function (x, y) { return (numOf[ai.quotes[x]] || 99) - (numOf[ai.quotes[y]] || 99); }).map(function (k, i) {
      var n = numOf[ai.quotes[k]] || 0;
      return '<li style="--i:' + i + ';--h:' + (n ? AIB_HU[(n - 1) % 8] : 40) + '" data-n="' + n + '"><span class="aib-n" aria-hidden="true"></span><div class="aib-v"><small>' + esc(labelOf(t, k)) + '</small><b>' + esc(valOf(t, k, state.inp[k])) + '</b><q>' + esc(ai.quotes[k]) + '</q></div>' +
        '<button type="button" class="aib-ed" data-aib-k="' + k + '" aria-label="แก้ ' + esc(labelOf(t, k)) + '"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg><span>แก้ไข</span></button></li>';
    }).join('');
    return '<section class="cx-aib">' +
      '<div class="aib-hd"><span class="aib-av" aria-hidden="true">' + stk('ai') + '</span><div class="aib-ht"><small>ผู้ช่วย AI · อ่านเรื่องของคุณแล้ว</small><b>' + (rows ? 'กรอกให้แล้ว <em>' + ks.length + '</em> ช่อง' : 'เลือกเครื่องมือนี้ให้แล้ว') + '</b><p>' + (rows ? 'ทุกค่าดึงจากข้อความที่คุณพิมพ์ สีเดียวกัน = มาจากประโยคเดียวกัน ช่องไหนผิดกดแก้ไขได้' : 'แต่ยังไม่พบตัวเลขในข้อความ กรอกต่อทางด้านล่างได้เลย') + '</p></div>' +
      '<div class="aib-tags">' + (ai.fixed || ai.cached ? '<span class="aib-free">' + (ai.fixed ? 'คำตอบตัวอย่าง' : 'ใช้ผลเดิม') + ' · ไม่ใช้โควตา</span>' : '') +
      '<ol class="aib-st" aria-label="ขั้นตอน"><li class="is-done">' + CK + '<span>เล่าเรื่อง</span></li><li class="is-done">' + CK + '<span>AI กรอก</span></li><li class="is-cur"><i>3</i><span>ตรวจแล้วกดคำนวณ</span></li></ol></div></div>' +
      (rows ? '<div class="aib-body"><div class="aib-left">' + (txt ? '<figure class="aib-story"><figcaption><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7h4v4c0 3-1.5 5-4 6M14 7h4v4c0 3-1.5 5-4 6"/></svg>สิ่งที่คุณเล่า</figcaption><p>' + story + '</p><small>ส่วนที่ไฮไลต์ = ข้อมูลที่ AI ใช้ · ส่วนอื่นไม่ถูกนำไปใช้</small></figure>' : '') +
        '<div class="aib-tool"><span class="aib-tool-ic">' + stk(t.id) + '</span><div><small>เครื่องมือที่ AI เลือกให้</small><b>' + esc(t.name) + '</b></div><span class="aib-tool-ok">' + CK + 'ตรงกับเรื่อง</span></div></div>' +
        '<div class="aib-side"><p class="aib-lt">ช่องที่กรอกให้</p><ul class="aib-l">' + rows + '</ul></div></div>' : '') +
      (ai.question ? '<div class="aib-q"><span class="aib-qi" aria-hidden="true">?</span><div><small>ยังขาดอีกนิด</small><p>' + esc(ai.question) + '</p></div></div>' : '') +
      '<div class="aib-ft"><span>' + CK + 'AI ไม่คำนวณ ตัวเลขคิดตามสูตรกฎหมายในเครื่องคำนวณ</span><button type="button" class="aib-go" data-aib-go>ตรวจแล้ว ไปกดคำนวณ<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg></button></div></section>';
  }



  /* ---------- หน้าคำนวณ ---------- */
  var state = { id: null, inp: {}, res: null };
  function fieldVisible(f, inp) {
    if (f.showIf && inp[f.showIf[0]] !== f.showIf[1]) return false;
    if (f.hideIf && inp[f.hideIf[0]] === f.hideIf[1]) return false;
    if (f.showIfNum && !(Number(String(inp[f.showIfNum] || '').replace(/,/g, '')) > 0)) return false;
    return true;
  }
  function unitOf(f, inp) { return f.unitBy ? f.unit[inp[f.unitBy]] || '' : (f.unit || ''); }
  var OPT_STK = {
    'reason:dismissed': 'o-exit', 'reason:retire': 'o-retire', 'reason:fixedterm': 'o-contract', 'reason:misconduct': 'o-warn', 'reason:resign': 'o-resign',
    'kind:service': 'o-wrench', 'kind:professional': 'o-badge', 'kind:rent': 'o-house', 'kind:advertising': 'o-mega', 'kind:promotion': 'o-gift', 'kind:transport': 'o-truck',
    'mode:default': 'o-hourglass', 'mode:contract': 'o-sign', 'mode:unspecified': 'o-qcoin',
    'court:civil': 'civil', 'court:labor': 'labor', 'court:consumer': 'o-bag',
    'kind:money': 'o-coins', 'kind:mortgage': 'o-house', 'kind:arbDom': 'o-hands', 'kind:arbFor': 'o-globe', 'kind:nonmoney': 'o-scroll'
  };
  function optH(k, v) { var H = R.optHelp || {}; return H[state.id + '.' + k + '.' + v] || H['*.' + k + '.' + v] || null; }
  var gdOpen = {};
  function gdHtml(f) {
    var g = (R.fieldGuide || {})[state.id + '.' + f.k]; if (!g) return '';
    var pics = window.VCGuidePics || {}, key = state.id + '.' + f.k;
    var GI = { 'is-w': 'g-what', 'is-f': 'g-where', 'is-e': 'g-ex', 'is-x': 'o-warn' };
    var row = function (cls, ic, t, v) { return v ? '<div class="cx-gd-r ' + cls + '"><span class="cx-gd-i">' + stk(GI[cls]) + '</span><div><b>' + t + '</b><p>' + esc(v) + '</p></div></div>' : ''; };
    return '<details class="cx-gd" data-gd="' + key + '"' + (gdOpen[key] ? ' open' : '') + '><summary>' + stk('g-q') + '<span>ไม่แน่ใจ? ดูวิธีกรอก</span><i aria-hidden="true"></i></summary><div class="cx-gd-b">' +
      (g.pic && pics[g.pic] ? '<div class="cx-gd-pic">' + pics[g.pic] + '</div>' : '') +
      row('is-w', '<path d="M5 5.5A1.5 1.5 0 0 1 6.5 4H18v16H6.5A1.5 1.5 0 0 1 5 18.5z"/><path d="M9 8.5h5M9 12h5"/>', 'คืออะไร', g.w) +
      row('is-f', '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.2-4.2"/>', 'ดูได้จากไหน', g.f) +
      row('is-e', '<path d="M5 12.5l4 4L19 7"/>', 'ตัวอย่าง', g.e) +
      row('is-x', '<path d="M12 4.5L21 19.5H3z"/><path d="M12 10v4M12 17v.01"/>', 'ระวัง', g.x) + '</div></details>';
  }
  function leadHtml(f, u) {
    var n = f.type === 'date' ? 'i-cal' : f.type === 'money' ? 'i-cash' : /ชั่วโมง|ชม/.test(u || '') ? 'i-clock' : /ปี|เดือน|วัน/.test(u || '') ? 'o-hourglass' : /%/.test(u || '') ? 'i-pct' : 'i-num';
    return '<span class="cx-lead" aria-hidden="true">' + stk(n) + '</span>';
  }
  function oxHtml(h) { return h ? '<span class="cx-ox"><span><b>หมายถึง</b>' + esc(h.m) + '</span><span><b>ผลคือ</b>' + esc(h.r) + '</span></span>' : ''; }
  function fieldHtml(f, inp) {
    var v = inp[f.k] == null ? '' : inp[f.k], id = 'f_' + f.k, h = '';
    var lab = '<label class="cx-lab" for="' + id + '">' + esc(f.label) + (f.opt ? ' <small>ไม่บังคับ</small>' : '') + '</label>';
    var help = (f.help ? '<p class="cx-help">' + esc(f.help) + '</p>' : '') + (f.opts ? '' : gdHtml(f));
    if (f.type === 'choice') {
      h = '<fieldset class="cx-f cx-f-choice" data-k="' + f.k + '"><legend class="cx-lab">' + esc(f.label) + '</legend>' + help + (f.opts.some(function (o) { return optH(f.k, o[0]); }) ? '<p class="cx-ohint">' + stk('g-info') + 'แตะข้อที่ตรงกับคุณ จะมีคำอธิบายว่าหมายถึงอะไร</p>' : '') + '<div class="cx-opts">' +
        f.opts.map(function (o) { var sk = OPT_STK[f.k + ':' + o[0]]; return '<label class="cx-opt' + (sk ? ' has-stk' : '') + '"><input type="radio" name="' + f.k + '" value="' + o[0] + '"' + (v === o[0] ? ' checked' : '') + '><span>' + (sk ? stk(sk) : '') + '<em>' + esc(o[1]) + '</em>' + oxHtml(optH(f.k, o[0])) + '</span></label>'; }).join('') + '</div><p class="cx-err" hidden></p></fieldset>';
    } else if (f.type === 'seg') {
      h = '<fieldset class="cx-f" data-k="' + f.k + '"><legend class="cx-lab">' + esc(f.label) + '</legend>' + help + '<div class="cx-seg" role="radiogroup">' +
        f.opts.map(function (o) { return '<label><input type="radio" name="' + f.k + '" value="' + o[0] + '"' + (v === o[0] ? ' checked' : '') + '><span>' + esc(o[1]) + '</span></label>'; }).join('') + '</div>' + (function () { var sh = v ? optH(f.k, v) : null; return sh ? '<p class="cx-sx">' + stk('g-info') + '<span><b>' + esc(sh.m) + '</b> ' + esc(sh.r) + '</span></p>' : ''; })() + '<p class="cx-err" hidden></p></fieldset>';
    } else if (f.type === 'payday') {
      var opts = '<option value="end"' + (v === 'end' ? ' selected' : '') + '>ทุกสิ้นเดือน</option>';
      for (var i = 1; i <= 28; i++) opts += '<option value="' + i + '"' + (String(v) === String(i) ? ' selected' : '') + '>ทุกวันที่ ' + i + '</option>';
      h = '<div class="cx-f" data-k="' + f.k + '">' + lab + help + '<div class="cx-in"><select id="' + id + '" name="' + f.k + '">' + opts + '</select></div><p class="cx-err" hidden></p></div>';
    } else if (f.type === 'rows') {
      var rows = Array.isArray(v) && v.length ? v : [];
      h = '<fieldset class="cx-f cx-f-rows" data-k="' + f.k + '"><legend class="cx-lab">' + esc(f.label) + (f.opt ? ' <small>ไม่บังคับ</small>' : '') + '</legend>' + help + '<ol class="cx-rows">' +
        rows.map(function (r, i) { return '<li data-i="' + i + '"><span class="cx-rn">' + (i + 1) + '</span><div class="cx-in is-date"><input type="date" data-row="date" value="' + esc(r.date || '') + '" aria-label="วันที่ชำระงวด ' + (i + 1) + '"></div><div class="cx-in"><input type="text" inputmode="decimal" data-row="amount" placeholder="0" value="' + esc(r.amount || '') + '" aria-label="จำนวนเงินงวด ' + (i + 1) + '"><span class="cx-u">บาท</span></div><button type="button" class="cx-rdel" data-rdel="' + i + '" aria-label="ลบงวด ' + (i + 1) + '">×</button></li>'; }).join('') +
        '</ol>' + (rows.length < 24 ? '<button type="button" class="cx-radd" data-radd>+ เพิ่มงวดที่ชำระ</button>' : '') + '<p class="cx-err" hidden></p></fieldset>';
    } else {
      var type = f.type === 'date' ? 'date' : 'text', mode = f.type === 'money' || f.type === 'num' ? ' inputmode="decimal" autocomplete="off"' : '';
      var u = unitOf(f, inp);
      h = '<div class="cx-f" data-k="' + f.k + '">' + lab + help + '<div class="cx-in' + (f.type === 'date' ? ' is-date' : '') + '">' + leadHtml(f, u) + '<input id="' + id + '" name="' + f.k + '" type="' + type + '"' + mode + ' value="' + esc(v) + '"' + (f.type === 'date' ? ' max="2100-12-31" min="1950-01-01"' : ' placeholder="0"') + '>' + (f.type === 'date' ? '<span class="cx-dshow' + (v ? '' : ' is-empty') + '" data-dshow aria-hidden="true">' + (v ? thDateISO(v) : 'เลือกวันที่') + '</span>' : '') + (u ? '<span class="cx-u">' + esc(u) + '</span>' : '') + '</div><p class="cx-err" hidden></p></div>';
    }
    return h;
  }
  // ดูอายุงานและขั้นค่าชดเชยระหว่างกรอก (ใช้กติกาเดียวกับ engine)
  function paintLive() {
    var box = app.querySelector('[data-live]'); if (!box) return;
    if (state.id !== 'severance') { box.hidden = true; return; }
    var inp = state.inp, T = E._t, t = null;
    if (inp.tMode === 'length') { var y = Number(inp.years) || 0, m = Number(inp.months) || 0; if (y > 0 || m > 0) t = { y: y, m: m, d: 0, days: y * 365 + m * 30, approx: true }; }
    else { var a = T.d(inp.start), b = T.d(inp.last); if (a && b && b >= a) t = T.tenure(a, b); }
    if (!t) { box.hidden = true; return; }
    var tiers = R.labor.severance.tiers, tier = null, nx = null;
    for (var i = tiers.length - 1; i >= 0; i--) { var tr = tiers[i]; if (tr.minYears ? t.y >= tr.minYears : t.days >= tr.minDays) { tier = tr; nx = tiers[i + 1] || null; break; } }
    if (!tier) nx = tiers[0];
    box.hidden = false;
    box.innerHTML = '<span class="cx-live-k">' + svg('<path d="M7 3.5h10M7 20.5h10M8 3.5c0 5 8 5 8 8.5s-8 3.5-8 8.5M16 3.5c0 5-8 5-8 8.5s8 3.5 8 8.5"/>') + 'อายุงานของคุณ</span><b>' + t.y + ' ปี ' + t.m + ' เดือน' + (t.approx ? '' : ' ' + t.d + ' วัน') + '</b>' +
      (tier ? '<span class="cx-live-t">เข้าขั้นค่าชดเชย <em>' + tier.days + ' วัน</em> ของค่าจ้าง</span>' : '<span class="cx-live-t">ยังทำงานไม่ครบ 120 วัน จึงยังไม่มีสิทธิได้ค่าชดเชย</span>') +
      (nx ? '<small>ขั้นถัดไป: ' + esc(nx.label.split(' แต่')[0]) + ' → ' + nx.days + ' วัน</small>' : '');
  }
  function paintProg() {
    var t = tool(state.id), inp = state.inp, need = 0, got = 0;
    t.fields.forEach(function (f) {
      if (f.opt || !fieldVisible(f, inp)) return; need++;
      var v = inp[f.k];
      if (Array.isArray(v) ? v.some(function (r) { return r.date && r.amount; }) : v != null && String(v).trim() !== '') got++;
    });
    t.fields.forEach(function (f) {
      var w = app.querySelector('.cx-f[data-k="' + f.k + '"]'); if (!w) return;
      var v = inp[f.k], ok = Array.isArray(v) ? v.some(function (r) { return r.date && r.amount; }) : v != null && String(v).trim() !== '';
      w.classList.toggle('is-done', ok);
      var ds = w.querySelector('[data-dshow]'); if (ds) { ds.textContent = ok ? thDateISO(v) : 'เลือกวันที่'; ds.classList.toggle('is-empty', !ok); }
    });
    paintLive();
    // ตัวบอกขั้น (คอม) + รายการ "ต้องกรอก" ในช่องผลลัพธ์ ติ๊กตามที่กรอกจริง
    var vis = t.fields.filter(function (f) { return !f.opt && fieldVisible(f, inp); }), cur = -1;
    var isOk = function (f) { var v = inp[f.k]; return Array.isArray(v) ? v.some(function (r) { return r.date && r.amount; }) : v != null && String(v).trim() !== ''; };
    vis.forEach(function (f, i) { if (cur < 0 && !isOk(f)) cur = i; });
    var segs = app.querySelector('[data-segs]');
    if (segs) segs.innerHTML = vis.map(function (f, i) { var ok = isOk(f); return '<li class="' + (ok ? 'is-done' : i === cur ? 'is-cur' : '') + '"><button type="button" data-seg="' + f.k + '" title="' + esc(f.label) + '">' + (ok ? svg('<path d="M5 12.5l4 4L19 7"/>') : i + 1) + '</button></li>'; }).join('');
    needVis = vis; needOk = isOk; paintNeed();
    var el = app.querySelector('[data-prog]'), bar = app.querySelector('.cx-prog i'); if (!el) return;
    el.textContent = got >= need ? 'ครบแล้ว กดคำนวณได้เลย' : 'กรอกแล้ว ' + got + '/' + need;
    el.classList.toggle('is-ok', got >= need);
    bar.style.width = (need ? Math.round(got / need * 100) : 100) + '%';
  }
  function renderForm() {
    var t = tool(state.id), inp = state.inp;
    var box = app.querySelector('.cx-form-fields');
    box.innerHTML = t.fields.filter(function (f) { return fieldVisible(f, inp); }).map(function (f) { return fieldHtml(f, inp); }).join('');
    box.querySelectorAll('.cx-f-rows').forEach(function (fs) {
      var k = fs.dataset.k; if (!Array.isArray(inp[k])) inp[k] = [];
      var add = fs.querySelector('[data-radd]');
      if (add) add.onclick = function () { inp[k].push({ date: '', amount: '' }); var y = window.scrollY; renderForm(); window.scrollTo(0, y); var li = app.querySelectorAll('.cx-f-rows[data-k="' + k + '"] li'); var last = li[li.length - 1]; if (last) last.querySelector('input').focus(); if (state.res) markStale(); };
      fs.querySelectorAll('[data-rdel]').forEach(function (b) { b.onclick = function () { inp[k].splice(+b.dataset.rdel, 1); var y = window.scrollY; renderForm(); window.scrollTo(0, y); if (state.res) markStale(); }; });
      fs.querySelectorAll('[data-row]').forEach(function (el) {
        var i = +el.closest('li').dataset.i;
        el.addEventListener('input', function () { inp[k][i][el.dataset.row] = el.value; fs.classList.remove('is-bad'); fs.querySelector('.cx-err').hidden = true; if (state.res) markStale(); });
        if (el.dataset.row === 'amount') el.addEventListener('blur', function () { var n = Number(String(el.value).replace(/,/g, '')); if (el.value !== '' && isFinite(n) && n >= 1000) { el.value = n.toLocaleString('en-US', { maximumFractionDigits: 2 }); inp[k][i].amount = el.value; } });
      });
    });
    box.querySelectorAll('input:not([data-row]),select').forEach(function (el) {
      var ev = el.type === 'radio' || el.tagName === 'SELECT' ? 'change' : 'input';
      el.addEventListener(ev, function () {
        inp[el.name] = el.value;
        var f = t.fields.filter(function (x) { return x.k === el.name; })[0];
        var wrap = el.closest('.cx-f'); if (wrap) { wrap.classList.remove('is-bad'); var er = wrap.querySelector('.cx-err'); if (er) er.hidden = true; }
        if (ev === 'change' || t.fields.some(function (x) { return x.showIfNum === el.name || x.unitBy === el.name; })) {
          var y = window.scrollY, focus = el.type === 'radio' ? null : el.name; renderForm(); window.scrollTo(0, y);
          if (focus) { var n = app.querySelector('[name="' + focus + '"]'); if (n && n.type !== 'radio') { n.focus(); try { var L = n.value.length; n.setSelectionRange(L, L); } catch (e) {} } }
        }
        if (state.res) markStale();
      });
      if (el.inputMode === 'decimal') el.addEventListener('blur', function () {
        var n = Number(String(el.value).replace(/,/g, ''));
        if (el.value !== '' && isFinite(n) && n >= 1000) { el.value = n.toLocaleString('en-US', { maximumFractionDigits: 2 }); inp[el.name] = el.value; }
      });
    });
    box.querySelectorAll('.cx-gd').forEach(function (d) { d.addEventListener('toggle', function () { gdOpen[d.dataset.gd] = d.open; }); });
    paintProg();
  }
  function markStale() { var r = app.querySelector('.cx-res'); if (r && !r.classList.contains('is-stale')) { r.classList.add('is-stale'); var s = document.createElement('p'); s.className = 'cx-stale'; s.textContent = 'คุณแก้ตัวเลขแล้ว กด "คำนวณ" อีกครั้งเพื่ออัปเดตผล'; r.prepend(s); } }

  function open(id, preset, presetRes, ai) {
    var t = tool(id); if (!t) return home();
    document.title = t.name + ' · คำนวณสิทธิตามกฎหมาย · Vellum';
    var inp = {};
    t.fields.forEach(function (f) { if (f.def != null) inp[f.k] = f.def; });
    if (preset) Object.keys(preset).forEach(function (k) { inp[k] = Array.isArray(preset[k]) ? preset[k].map(function (r) { return { date: r.date, amount: r.amount }; }) : preset[k]; });
    state = { id: id, inp: inp, res: null, ai: ai || null };
    if (journey) { var ji = journey.tools.indexOf(id); if (ji < 0) journey = null; else journey.i = ji; }
    if (cmp && cmp.tool !== id) cmp = null;
    var cat = R.cats.filter(function (c) { return c.id === t.cat; })[0];
    app.innerHTML =
      '<a class="cx-back" href="#">' + svg('<path d="M14.5 5.5 8 12l6.5 6.5"/>') + 'เครื่องมือทั้งหมด</a>' + journeyHtml() +
      '<section class="cx-head"><div class="cx-head-art" aria-hidden="true"><span class="cx-head-glow"></span>' + stk(id, 'cx-head-main') + stk('spark', 'cx-head-s1') + stk(t.cat, 'cx-head-s2') + '</div>' +
      '<div class="cx-head-t"><small>' + esc(cat.name) + '</small><h1>' + esc(t.name) + '</h1><p>' + esc(t.desc) + '</p><ul class="cx-head-meta"><li>' + svg('<path d="M5 12.5l4 4L19 7"/>') + 'ตรวจหลักเกณฑ์ ' + thDateISO(t.verified) + '</li><li>' + svg('<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5zM20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5z"/>') + esc(cat.law) + '</li></ul></div></section>' +
      (ai ? aiBannerHtml(t, ai) : '') + cmpBarHtml() +
      '<form class="cx-form" novalidate><div class="cx-form-h"><b>กรอกข้อมูลของคุณ</b><small data-prog></small><ol class="cx-segs" data-segs aria-hidden="true"></ol><span class="cx-prog" aria-hidden="true"><i></i></span></div><div class="cx-form-fields"></div><div class="cx-live" data-live hidden></div><div class="cx-calc-w"><button type="submit" class="cx-calc">' + stk('calc') + '<span><b>คำนวณ</b><small>ดูผลพร้อมวิธีคิดทีละขั้น</small></span>' + svg('<path d="M9.5 6 15.5 12l-6 6"/>') + '</button></div><p class="cx-formnote">ข้อมูลที่กรอกอยู่ในเครื่องนี้เท่านั้น</p></form>' +
      '<div class="cx-out">' + idleHtml(t) + '</div>';
    renderForm();
    setCrumb(t, cat);
    app.querySelector('[data-segs]').addEventListener('click', function (e) { var b = e.target.closest('[data-seg]'); if (!b) return; var w = app.querySelector('.cx-f[data-k="' + b.dataset.seg + '"]'); if (w) { w.scrollIntoView({ behavior: 'smooth', block: 'center' }); var x = w.querySelector('input:not([type=radio]),select'); if (x) setTimeout(function () { x.focus({ preventScroll: true }); }, 350); } });
    app.querySelector('.cx-form').addEventListener('submit', function (e) { e.preventDefault(); calc(true); });
    app.querySelector('.cx-form').addEventListener('input', paintProg); app.querySelector('.cx-form').addEventListener('change', paintProg);
    var aib = app.querySelector('.cx-aib');
    var stp = aib && aib.querySelector('.aib-story p');
    if (stp && stp.scrollHeight > stp.clientHeight + 4) { stp.parentNode.classList.add('is-long'); stp.addEventListener('scroll', function () { stp.parentNode.classList.toggle('is-end', stp.scrollTop + stp.clientHeight >= stp.scrollHeight - 4); }, { passive: true }); }
    if (aib) ['mouseover', 'focusin'].forEach(function (ev) { aib.addEventListener(ev, function (e) {
      var h = e.target.closest('[data-n]'), n = h ? h.dataset.n : '';
      aib.querySelectorAll('[data-n]').forEach(function (x) { x.classList.toggle('is-hot', !!n && n !== '0' && x.dataset.n === n); });
      // ข้อความยาว: ชี้ช่องไหน เลื่อนกระดาษไปที่ประโยคต้นทางให้เห็นเอง
      if (stp && h && h.tagName === 'LI' && n && n !== '0' && stp.scrollHeight > stp.clientHeight + 4) { var mk = stp.querySelector('mark[data-n="' + n + '"]'); if (mk) { var y = mk.offsetTop - stp.offsetTop - stp.clientHeight / 2 + mk.offsetHeight / 2; stp.scrollTo({ top: Math.max(0, y), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); } }
    }); });
    if (aib) aib.addEventListener('mouseleave', function () { aib.querySelectorAll('.is-hot').forEach(function (x) { x.classList.remove('is-hot'); }); });
    if (aib) aib.addEventListener('click', function (e) {
      var go = e.target.closest('[data-aib-go]'), ed = e.target.closest('[data-aib-k]'), sm = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
      if (go) { var c = app.querySelector('.cx-calc'); if (c) { c.scrollIntoView({ behavior: sm, block: 'center' }); setTimeout(function () { c.focus({ preventScroll: true }); }, 400); } return; }
      if (ed) { var w = app.querySelector('.cx-f[data-k="' + ed.dataset.aibK + '"]'); if (!w) return; w.scrollIntoView({ behavior: sm, block: 'center' }); w.classList.remove('is-ping'); void w.offsetWidth; w.classList.add('is-ping'); var x = w.querySelector('input:not([type=radio]),select,input[type=radio]'); if (x) setTimeout(function () { x.focus({ preventScroll: true }); }, 380); }
    });
    // คอม: โฟกัสช่องไหน ฝั่งขวาไฮไลต์ + อธิบายช่องนั้น · แตะรายการฝั่งขวา พาไปที่ช่อง
    idleK = null;
    app.querySelector('.cx-form').addEventListener('focusin', function (e) { var w = e.target.closest('.cx-f'); if (w && w.dataset.k !== idleK) { idleK = w.dataset.k; paintNeed(); } });
    var idl = app.querySelector('.cx-idle');
    if (idl) idl.addEventListener('click', function (e) { var pb = e.target.closest('[data-pre]'); if (pb) { var pp = (PRESETS[state.id] || [])[+pb.dataset.pre]; if (pp) { open(state.id, JSON.parse(JSON.stringify(pp[2])), true); toast('ตัวอย่าง: ' + pp[0] + ' · ไม่เสียเครดิต'); } return; } });
    if (idl) idl.addEventListener('click', function (e) { var b = e.target.closest('[data-need-k]'); if (!b) return; var w = app.querySelector('.cx-f[data-k="' + b.dataset.needK + '"]'); if (!w) return; idleK = b.dataset.needK; paintNeed(); w.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' }); w.classList.remove('is-ping'); void w.offsetWidth; w.classList.add('is-ping'); var x = w.querySelector('input:not([type=radio]),select,input[type=radio]'); if (x) setTimeout(function () { x.focus({ preventScroll: true }); }, 380); });
    window.scrollTo(0, 0);
    bindCmpBar(); bindJourney();
    if (presetRes) calc(false);
    else if (ai) {   // ช่องที่ยังขาด ทำเครื่องหมายให้เห็นเลย (ไม่คำนวณจนกว่าผู้ใช้จะตรวจและกด)
      var miss = E.run(id, visibleInp()); if (miss.ask) flagAsk(miss.ask, 'ยังไม่พบในข้อความ กรอกเพิ่ม');
      app.querySelectorAll('.cx-f').forEach(function (w) { if (ai.keys.indexOf(w.dataset.k) > -1) w.classList.add('is-ai'); });
    }
  }
  // คอม: ช่องผลลัพธ์ก่อนกดคำนวณ (มือถือซ่อนไว้) · บอกว่าจะได้อะไร + เอกสารที่เตรียมได้เลย
  // คอม: ช่องผลลัพธ์ก่อนกดคำนวณ (มือถือซ่อนไว้) · ไม่มีตัวเลขปลอม · บอกว่าต้องกรอกอะไร (ติ๊กตามที่กรอก) + เอกสารที่เตรียมได้เลย
  // ช่องผลลัพธ์ (คอม): อธิบาย "ทำไมต้องกรอก" ทีละช่อง + "เอกสารนี้ใช้ทำอะไร"
  var WHY = {
    'severance.reason': 'ค่าชดเชยได้เมื่อนายจ้างเป็นฝ่ายเลิกจ้าง (รวมเกษียณ) ถ้าลาออกเอง หรือถูกเลิกจ้างเพราะทำผิดร้ายแรงตาม ม.119 จะไม่ได้',
    'severance.wageType': 'ค่าชดเชยกฎหมายกำหนดเป็น "จำนวนวัน" ระบบจึงต้องแปลงค่าจ้างของคุณเป็นค่าจ้างต่อวันก่อน',
    'severance.wage': 'เป็นฐานของสูตร ค่าจ้างต่อวัน × จำนวนวันตามอายุงาน ใช้อัตราสุดท้ายก่อนออก',
    'severance.tMode': 'เลือกว่าจะให้ระบบนับอายุงานจากวันที่จริง (แม่นที่สุด) หรือกรอกจำนวนปีเอง',
    'severance.start': 'อายุงานนับจากวันนี้ อายุงานเป็นตัวตัดสินว่าได้ขั้นไหน ตั้งแต่ 30 ถึง 400 วัน',
    'severance.last': 'วันสิ้นสุดอายุงาน ต่างกันแค่วันเดียวก็อาจข้ามขั้นค่าชดเชยได้',
    'severance.years': 'ใช้หาขั้นค่าชดเชยตามอายุงาน', 'severance.months': 'ช่วยให้รู้ว่าใกล้ข้ามขั้นถัดไปหรือยัง',
    'notice.reason': 'ค่าบอกกล่าวล่วงหน้าเกิดเมื่อนายจ้างเลิกจ้างโดยไม่บอกล่วงหน้าตามกฎหมาย ถ้าลาออกเองหรือทำผิดร้ายแรงจะไม่ได้',
    'notice.wage': 'เงินแทนการบอกกล่าวคิดจากค่าจ้างอัตราสุดท้าย',
    'notice.payDay': 'กฎหมายให้บอกล่วงหน้าก่อนวันจ่ายค่าจ้างงวดหนึ่ง เพื่อให้มีผลงวดถัดไป ระบบจึงต้องรู้รอบจ่ายเงิน',
    'notice.leave': 'ใช้นับว่าระยะบอกล่วงหน้าขาดไปกี่วัน',
    'notice.gave': 'ถ้านายจ้างบอกเป็นหนังสือแล้วบางส่วน ระบบจะหักช่วงที่บอกไว้แล้วออก',
    'notice.noticeDate': 'ใช้นับว่าบอกล่วงหน้ามาแล้วกี่วัน',
    'overtime.wageType': 'ใช้แปลงค่าจ้างเป็นค่าจ้างต่อชั่วโมง ซึ่งเป็นฐานของ OT ทุกแบบ (ม.68)',
    'overtime.wage': 'ฐานคำนวณค่าจ้างต่อชั่วโมง ใส่ค่าจ้างปกติก่อนรวม OT',
    'overtime.hoursPerDay': 'ใช้หารค่าจ้างให้เป็นรายชั่วโมง',
    'overtime.otWorkday': 'ล่วงเวลาในวันทำงาน ได้ไม่น้อยกว่า 1.5 เท่า (ม.61)',
    'overtime.holidayHours': 'ทำงานในวันหยุด ได้เพิ่ม 1 หรือ 2 เท่า แล้วแต่สิทธิค่าจ้างวันหยุด (ม.62)',
    'overtime.holidayPaid': 'เป็นตัวตัดสินว่าทำงานวันหยุดได้เพิ่ม 1 เท่า หรือ 2 เท่า',
    'overtime.otHoliday': 'ล่วงเวลาในวันหยุด ได้ไม่น้อยกว่า 3 เท่า (ม.63)',
    'incomeTax.mode': 'เริ่มจากเงินเดือน หรือข้ามไปใช้เงินได้สุทธิถ้าคิดไว้แล้ว',
    'incomeTax.monthly': 'รวมเป็นเงินได้ทั้งปี แล้วหักค่าใช้จ่าย 50% ไม่เกิน 100,000 บาท',
    'incomeTax.months': 'บางคนได้ไม่ครบ 12 เดือน เช่น เพิ่งเริ่มงาน',
    'incomeTax.bonus': 'เป็นเงินได้ที่ต้องรวมคิดภาษีด้วย',
    'incomeTax.otherDeduct': 'ลดหย่อนมาก เงินได้สุทธิน้อยลง ภาษีก็น้อยลง',
    'incomeTax.net': 'นำเข้าตารางอัตราภาษีขั้นบันได 5–35% ได้ทันที',
    'withholding.kind': 'เงินได้แต่ละประเภทมีอัตราหักไม่เท่ากัน',
    'withholding.payer': 'หน้าที่หักภาษีและอัตราขึ้นกับว่าผู้จ่ายเป็นบุคคลหรือนิติบุคคล',
    'withholding.payee': 'ผู้รับเป็นบุคคลหรือนิติบุคคล อัตราหักอาจต่างกัน',
    'withholding.amount': 'ยอดก่อน VAT ใช้คูณกับอัตราหัก',
    'withholding.payDate': 'ใช้หากำหนดยื่นแบบ และตรวจว่าอยู่ในช่วงอัตราลดหรือไม่',
    'withholding.ewht': 'ถ้าจ่ายผ่าน e-Withholding Tax ในช่วงที่กำหนด บางประเภทใช้อัตราที่ลดลง',
    'interest.mode': 'ดอกเบี้ยตามสัญญากับดอกเบี้ยผิดนัดตามกฎหมาย คิดคนละแบบ',
    'interest.principal': 'ดอกเบี้ยคิดจากเงินต้น', 'interest.rate': 'อัตราต่อปีตามที่ตกลงกันไว้',
    'interest.lender': 'ผู้ให้กู้ทั่วไปกับสถาบันการเงินอยู่ใต้เพดานดอกเบี้ยคนละแบบ',
    'interest.from': 'ดอกเบี้ยคิดตามจำนวนวันจริง เริ่มจากวันนี้', 'interest.to': 'วันสุดท้ายที่นับดอกเบี้ย',
    'debt.mode': 'ดอกเบี้ยตามสัญญากับดอกเบี้ยผิดนัดตามกฎหมาย คิดคนละแบบ',
    'debt.principal': 'ยอดตั้งต้นก่อนมีการผ่อน', 'debt.rate': 'อัตราต่อปีตามที่ตกลงกันไว้',
    'debt.lender': 'ผู้ให้กู้ทั่วไปกับสถาบันการเงินอยู่ใต้เพดานดอกเบี้ยคนละแบบ',
    'debt.from': 'ดอกเบี้ยเริ่มเดินจากวันนี้', 'debt.asOf': 'ระบบคิดยอดคงค้าง ณ วันที่เลือก',
    'debt.payments': 'เงินที่ชำระแต่ละงวดหักค่าใช้จ่ายก่อน แล้วดอกเบี้ย แล้วจึงเงินต้น (ป.พ.พ. ม.329)',
    'debt.costs': 'ถูกหักจากเงินที่ชำระก่อนดอกเบี้ยและเงินต้น',
    'courtFee.court': 'ศาลและประเภทคดีต่างกัน ค่าขึ้นศาลต่างกัน และบางคดีได้รับยกเว้น',
    'courtFee.kind': 'คำฟ้องมีทุนทรัพย์กับไม่มีทุนทรัพย์ คิดค่าขึ้นศาลคนละแบบ',
    'courtFee.claim': 'ค่าขึ้นศาลคิดเป็นร้อยละของจำนวนเงินที่ฟ้อง ตามตาราง 1'
  };
  var DOC_WHY = {
    'บัตรประชาชน': 'ยืนยันตัวตนตอนยื่นคำร้อง ขึ้นทะเบียน หรือยื่นฟ้อง',
    'หนังสือเลิกจ้าง หรือข้อความ/แชตที่นายจ้างแจ้งให้ออก': 'พิสูจน์ว่านายจ้างเป็นฝ่ายให้ออก และให้มีผลวันไหน',
    'สลิปเงินเดือน หรือ statement บัญชีที่รับเงินเดือน': 'ยืนยันค่าจ้างอัตราสุดท้าย ซึ่งเป็นฐานของการคำนวณ',
    'สัญญาจ้าง หรือหลักฐานวันเริ่มงาน': 'ยืนยันวันเริ่มงาน เพื่อนับอายุงานให้ได้ขั้นที่ถูกต้อง',
    'สมุดบัญชีธนาคาร (ใช้รับเงินว่างงาน)': 'ใช้ตอนขึ้นทะเบียนว่างงาน ให้ประกันสังคมโอนเงินทดแทน',
    'สลิปเงินเดือนย้อนหลัง': 'เทียบว่าได้ค่า OT ไปแล้วเท่าไร และยังขาดอีกเท่าไร',
    'ใบลงเวลาหรือรูปบัตรตอก': 'หลักฐานชั่วโมงที่ทำงานจริง',
    'แชต/อีเมลที่สั่งให้ทำงานนอกเวลา': 'พิสูจน์ว่านายจ้างสั่งหรือรู้ว่าคุณทำงานล่วงเวลา',
    'สัญญาจ้างหรือข้อบังคับเรื่องเวลาทำงาน': 'บอกเวลาทำงานปกติ ใช้แยกว่าชั่วโมงไหนเป็น OT',
    'หนังสือรับรองการหักภาษี ณ ที่จ่าย (50 ทวิ)': 'บอกเงินได้ทั้งปีและภาษีที่ถูกหักไว้แล้ว ใช้กรอกแบบและขอคืนภาษี',
    'หนังสือรับรองการหักภาษี ณ ที่จ่าย': 'ผู้รับเงินใช้เป็นเครดิตภาษีตอนยื่นภาษีสิ้นปี',
    'หลักฐานเงินสมทบประกันสังคม': 'ใช้หักลดหย่อนได้ตามที่จ่ายจริง',
    'หลักฐานเบี้ยประกัน / กองทุนที่ใช้ลดหย่อน': 'ใช้หักลดหย่อน ทำให้ภาษีลดลง',
    'ใบเสร็จรับเงินบริจาค': 'ใช้หักลดหย่อนเงินบริจาค',
    'ใบแจ้งหนี้หรือสัญญาจ้างงาน': 'ยืนยันประเภทงานและยอดก่อน VAT ที่ใช้คำนวณ',
    'หลักฐานการโอนเงิน': 'ยืนยันวันที่จ่ายและยอดที่จ่ายจริง',
    'หลักฐานการกู้ยืมที่ผู้ยืมลงชื่อ': 'ยืมเกิน 2,000 บาท ต้องมีหลักฐานเป็นหนังสือจึงฟ้องร้องได้ (ม.653)',
    'สลิปโอนเงิน / statement': 'พิสูจน์ว่าให้เงินไปจริง และวันที่เริ่มนับ',
    'สำเนาหนังสือทวงถามและใบตอบรับ': 'พิสูจน์วันที่ลูกหนี้ได้รับคำเตือน ซึ่งเป็นวันเริ่มผิดนัด',
    'แชตหรือข้อความที่คุยเรื่องหนี้': 'ใช้ประกอบว่ามีหนี้อยู่จริงและลูกหนี้รับรู้',
    'หลักฐานหนี้หรือสัญญา': 'ใช้กำหนดจำนวนเงินที่ฟ้อง (ทุนทรัพย์)',
    'หลักฐานการทวงถาม': 'แสดงว่าทวงถามแล้วแต่ไม่ได้รับชำระ'
  };
  var GET = [['ยอดเงินตามกฎหมาย', 'ตัวเลขที่ควรได้หรือต้องจ่าย เอาไปคุยกับอีกฝ่ายได้ทันที'], ['วิธีคิดทีละขั้น', 'ทุกตัวเลขมาจากไหน ตรวจตามได้ และคัดลอกไปแนบได้'], ['มาตราที่รองรับ', 'ตัวบทย่อจากฉบับกฤษฎีกา พร้อมลิงก์อ่านฉบับเต็ม'], ['ทำอะไรต่อ และติดต่อใคร', 'ขั้นตอนถัดไป และหน่วยงานที่ช่วยได้']];
  var idleK = null, needVis = [], needOk = null;
  function paintNeed() {
    var pg = app.querySelector('[data-pg]');
    if (pg && needOk) { var tot = needVis.length, dn = needVis.filter(needOk).length, C = 2 * Math.PI * 17;
      pg.innerHTML = '<svg viewBox="0 0 44 44"><circle cx="22" cy="22" r="17"/><circle class="on" cx="22" cy="22" r="17" stroke-dasharray="' + C.toFixed(1) + '" stroke-dashoffset="' + (C * (1 - (tot ? dn / tot : 0))).toFixed(1) + '"/></svg><b>' + dn + '<small>/' + tot + '</small></b><span><strong>' + (dn >= tot ? 'ข้อมูลครบแล้ว' : 'กรอกแล้ว ' + dn + ' จาก ' + tot + ' ช่อง') + '</strong><small>' + (dn >= tot ? 'กด “คำนวณ” ทางซ้ายได้เลย' : 'เหลืออีก ' + (tot - dn) + ' ช่อง แล้วกด “คำนวณ”') + '</small></span>';
      pg.classList.toggle('is-ok', dn >= tot); }
    var nd = app.querySelector('[data-need]'); if (!nd) return;
    var t = tool(state.id);
    nd.innerHTML = needVis.map(function (f, i) {
      var ok = needOk(f), cur = f.k === idleK, g = (R.fieldGuide || {})[t.id + '.' + f.k], w = WHY[t.id + '.' + f.k];
      return '<li class="' + (ok ? 'is-done' : '') + (cur ? ' is-cur' : '') + '"><button type="button" data-need-k="' + f.k + '"><i>' + (ok ? '' : i + 1) + '</i><span><b>' + esc(f.label) + '</b>' + (w ? '<small>' + esc(w) + '</small>' : '') +
        (cur && g ? '<em>' + (g.f ? '<span><u>ดูได้จาก</u>' + esc(g.f) + '</span>' : '') + (g.e ? '<span><u>ตัวอย่าง</u>' + esc(g.e) + '</span>' : '') + '</em>' : '') + '</span></button></li>';
    }).join('');
  }
  var IDLE_PIC = { severance: 'timeline', notice: 'notice', overtime: 'hours', incomeTax: 'taxflow', interest: 'loan', withholding: 'invoice', debt: 'payments', courtFee: 'claim' };
  // ตัวอย่างพร้อมใช้ในช่องผลลัพธ์ (คอม): กดแล้วกรอก+คำนวณด้วยสูตรในเครื่อง ไม่เรียก AI ไม่เสียเครดิต · ค่าทั้งหมดตรวจกับ engine แล้ว
  var PRESETS = {
    severance: [
      ['ทำงาน 8 เดือน ถูกเลิกจ้าง', 'พนักงานใหม่ เงินเดือน 12,000', { reason: 'dismissed', wageType: 'monthly', wage: '12000', tMode: 'length', years: '0', months: '8' }],
      ['ทำงาน 2 ปี บริษัทปิดกิจการ', 'เงินเดือน 25,000', { reason: 'dismissed', wageType: 'monthly', wage: '25000', tMode: 'length', years: '2', months: '0' }],
      ['ลูกจ้างรายวัน ทำงาน 7 ปี', 'ค่าแรงวันละ 400', { reason: 'dismissed', wageType: 'daily', wage: '400', tMode: 'length', years: '7', months: '0' }],
      ['เกษียณหลังทำงาน 22 ปี', 'เงินเดือน 40,000', { reason: 'retire', wageType: 'monthly', wage: '40000', tMode: 'length', years: '22', months: '0' }]
    ],
    notice: [
      ['ถูกให้ออกทันที ไม่บอกล่วงหน้า', 'เงินเดือน 20,000 จ่ายสิ้นเดือน', { reason: 'dismissed', wage: '20000', payDay: 'end', leave: '2026-03-10', gave: 'no' }],
      ['บอกล่วงหน้าแค่ 10 วัน', 'เงินเดือน 30,000', { reason: 'dismissed', wage: '30000', payDay: 'end', leave: '2026-05-20', gave: 'yes', noticeDate: '2026-05-10' }],
      ['ให้ออกกลางเดือน', 'เงินเดือน 15,000', { reason: 'dismissed', wage: '15000', payDay: 'end', leave: '2026-07-15', gave: 'no' }]
    ],
    overtime: [
      ['OT วันทำงาน 15 ชม.', 'เงินเดือน 18,000 ทำงานวันละ 8 ชม.', { wageType: 'monthly', wage: '18000', hoursPerDay: '8', otWorkday: '15' }],
      ['ทำงานวันหยุด 16 ชม.', 'เงินเดือน 20,000 วันหยุดได้ค่าจ้างอยู่แล้ว', { wageType: 'monthly', wage: '20000', hoursPerDay: '8', holidayHours: '16', holidayPaid: 'yes' }],
      ['รายวัน OT + วันหยุด', 'ค่าแรงวันละ 380', { wageType: 'daily', wage: '380', hoursPerDay: '8', otWorkday: '10', holidayHours: '8', holidayPaid: 'no', otHoliday: '3' }]
    ],
    incomeTax: [
      ['เงินเดือน 25,000 ทั้งปี', 'ไม่มีรายได้อื่น', { mode: 'salary', monthly: '25000', months: '12' }],
      ['เงินเดือน 60,000 + โบนัส', 'โบนัส 120,000 ลดหย่อนเพิ่ม 60,000', { mode: 'salary', monthly: '60000', months: '12', bonus: '120000', otherDeduct: '60000' }],
      ['เริ่มงานกลางปี เงินเดือนสูง', 'เงินเดือน 80,000 ได้ 6 เดือน', { mode: 'salary', monthly: '80000', months: '6' }]
    ],
    withholding: [
      ['บริษัทจ้างฟรีแลนซ์ทำเว็บ', 'ค่าบริการ 30,000', { kind: 'service', payer: 'company', payee: 'person', amount: '30000', payDate: '2026-08-05', ewht: 'no' }],
      ['บริษัทเช่าบ้านทำออฟฟิศ', 'ค่าเช่า 15,000', { kind: 'rent', payer: 'company', payee: 'person', amount: '15000', payDate: '2026-08-01', ewht: 'no' }],
      ['จ้างบริษัทโฆษณา', 'ค่าโฆษณา 50,000', { kind: 'advertising', payer: 'company', payee: 'company', amount: '50000', payDate: '2026-08-10', ewht: 'no' }]
    ],
    interest: [
      ['ให้ยืม 50,000 ไม่คืน 1 ปี', 'ดอกเบี้ยผิดนัดตามกฎหมาย', { mode: 'default', principal: '50000', from: '2025-06-01', to: '2026-06-01' }],
      ['กู้ตามสัญญา 12% ต่อปี', 'เงินต้น 200,000 · 6 เดือน', { mode: 'contract', principal: '200000', rate: '12', lender: 'person', from: '2026-01-01', to: '2026-07-01' }],
      ['ไม่ได้ตกลงดอกเบี้ยไว้', 'เงินต้น 30,000 · 2 ปี', { mode: 'unspecified', principal: '30000', from: '2024-03-01', to: '2026-03-01' }]
    ],
    debt: [
      ['กู้ 100,000 ผ่อนมา 3 งวด', 'ดอกเบี้ย 10% ต่อปี', { mode: 'contract', principal: '100000', rate: '10', lender: 'person', from: '2026-01-01', payments: [{ date: '2026-02-01', amount: '10000' }, { date: '2026-03-01', amount: '10000' }, { date: '2026-04-01', amount: '10000' }], asOf: '2026-05-01' }],
      ['ยืมเพื่อน ไม่จ่ายเลย', 'เงินต้น 40,000 ผิดนัด 1 ปี', { mode: 'default', principal: '40000', from: '2025-05-01', asOf: '2026-05-01' }]
    ],
    courtFee: [
      ['ฟ้องเรียกเงิน 300,000', 'คดีแพ่งทั่วไป', { court: 'civil', kind: 'money', claim: '300000' }],
      ['ฟ้องเรียก 80 ล้าน', 'คดีแพ่งทั่วไป ทุนทรัพย์สูง', { court: 'civil', kind: 'money', claim: '80000000' }],
      ['ลูกจ้างฟ้องนายจ้าง', 'คดีแรงงาน 150,000', { court: 'labor', kind: 'money', claim: '150000' }]
    ]
  };

  var IDLE_HUE = { severance: 28, notice: 205, overtime: 265, incomeTax: 160, withholding: 330, interest: 45, debt: 190, courtFee: 12 };
  // ภาพช่องผลลัพธ์ (วาดเอง ไม่ใช้ภาพ AI): ใบผลคำนวณ + ตราประทับมาตราจริงของเครื่องมือ + สติกเกอร์เครื่องมือ · ยอดเงินเป็นแถบเบลอ ไม่มีตัวเลขปลอม
  function idleArt(t) {
    var xe = EXAMPLES.filter(function (e) { return e.tool === t.id; })[0], no = '', lb = 'มาตรา';
    if (xe) { try { var r = E.run(xe.tool, xe.inp), k = r.sec && r.sec[0]; if (k && R.SEC[k]) { var sn = R.SEC[k].no; if (/^\d/.test(sn)) no = sn.split(' ')[0]; else if (/^ตาราง\s?\S+/.test(sn)) { lb = 'ตาราง'; no = sn.replace(/^ตาราง\s?/, '').split(' ')[0]; } } } catch (e) {} }
    var rows = [0, 1, 2].map(function (i) { var y = 128 + i * 15; return '<rect x="74" y="' + y + '" width="' + [96, 78, 88][i] + '" height="5" rx="2.5" fill="#2a2112" fill-opacity=".14"/><rect x="' + (186 - [26, 34, 22][i]) + '" y="' + y + '" width="' + [26, 34, 22][i] + '" height="5" rx="2.5" fill="#2a2112" fill-opacity=".22"/>'; }).join('');
    return '<svg viewBox="0 0 300 200" xmlns="http://www.w3.org/2000/svg" style="stroke:none">' +
      '<defs><radialGradient id="ia-g" cx="50%" cy="40%" r="65%"><stop offset="0" style="stop-color:hsl(var(--h) 90% 62%);stop-opacity:.3"/><stop offset="1" style="stop-color:hsl(var(--h) 90% 62%);stop-opacity:0"/></radialGradient>' +
      '<linearGradient id="ia-p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#f1e4c6"/></linearGradient>' +
      '<linearGradient id="ia-s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd98a"/><stop offset="1" stop-color="#c8862e"/></linearGradient></defs>' +
      '<rect width="300" height="200" fill="url(#ia-g)"/>' +
      '<g fill="none" stroke="#e8c98c" stroke-opacity=".12"><circle cx="150" cy="100" r="70"/><circle cx="150" cy="100" r="92"/></g>' +
      '<g transform="rotate(6 205 100)"><rect x="118" y="34" width="150" height="132" rx="12" fill="#1a2550" stroke="#8fa3e0" stroke-opacity=".28"/><rect x="134" y="54" width="70" height="5" rx="2.5" fill="#8fa3e0" fill-opacity=".3"/><rect x="134" y="68" width="110" height="5" rx="2.5" fill="#8fa3e0" fill-opacity=".18"/><rect x="134" y="80" width="92" height="5" rx="2.5" fill="#8fa3e0" fill-opacity=".18"/></g>' +
      '<g transform="rotate(-4 130 105)"><path d="M58 28h144a10 10 0 0 1 10 10v128l-9-6-9 6-9-6-9 6-9-6-9 6-9-6-9 6-9-6-9 6-9-6-9 6-9-6-9 6-9-6-9 6V38a10 10 0 0 1 10-10z" fill="url(#ia-p)" stroke="#fff" stroke-opacity=".6"/>' +
      '<rect x="120" y="44" width="62" height="6" rx="3" fill="#9a7a3c" fill-opacity=".55"/><rect x="120" y="56" width="40" height="4" rx="2" fill="#9a7a3c" fill-opacity=".3"/>' +
      '<text x="74" y="96" font-family="IBM Plex Sans Thai,sans-serif" font-size="26" font-weight="700" fill="#2a2112">฿</text>' +
      '<rect class="ia-amt" x="96" y="76" width="88" height="22" rx="7" fill="#2a2112" fill-opacity=".16"/>' +
      '<rect x="74" y="108" width="112" height="1.5" fill="#2a2112" fill-opacity=".14"/>' + rows + '</g>' +
      '<g class="ia-seal" transform="translate(196 128) rotate(-12)"><circle r="26" fill="url(#ia-s)"/><circle r="21" fill="none" stroke="#fff6de" stroke-opacity=".7" stroke-dasharray="2 3"/>' +
      '<text y="-4" text-anchor="middle" font-family="IBM Plex Sans Thai,sans-serif" font-size="8" font-weight="600" fill="#4a2c08">' + (no ? lb : 'กฎหมาย') + '</text><text y="10" text-anchor="middle" font-family="IBM Plex Sans Thai,sans-serif" font-size="' + (no.length > 4 ? 11 : 14) + '" font-weight="700" fill="#3a2206">' + esc(no || '§') + '</text></g>' +
      '<g fill="#ffe7a8"><path class="ia-sp" d="M246 40l2.5 6.5L255 49l-6.5 2.5L246 58l-2.5-6.5L237 49l6.5-2.5z"/><path class="ia-sp s2" d="M40 150l1.8 4.7 4.7 1.8-4.7 1.8L40 163l-1.8-4.7-4.7-1.8 4.7-1.8z"/><circle class="ia-sp s3" cx="262" cy="160" r="2.4"/></g>' +
      '</svg><span class="ia-stk">' + stk(t.id) + '</span>';
  }
  function presetHtml(t) {
    var ps = PRESETS[t.id]; if (!ps || !ps.length) return '';
    return '<div class="cx-idle-pre"><p class="cx-idle-t">ลองดูตัวอย่างก่อน <span class="cx-free">ไม่เสียเครดิต</span></p><ul>' + ps.map(function (p, i) {
      var r = null; try { r = E.run(t.id, p[2]); } catch (e) {}
      var amt = !r ? '' : r.blocked ? 'ยกเว้นค่าธรรมเนียม' : r.amount != null ? '฿' + E.baht(r.amount).replace(/\.00$/, '') : '';
      return '<li><button type="button" data-pre="' + i + '"><span class="pre-t"><b>' + esc(p[0]) + '</b><small>' + esc(p[1]) + '</small></span>' + (amt ? '<em>' + amt + '</em>' : '') + '<i aria-hidden="true">›</i></button></li>';
    }).join('') + '</ul><small class="cx-idle-pre-n">กดแล้วระบบกรอกตัวเลขตัวอย่างและคำนวณให้ทันที แก้เป็นตัวเลขของคุณต่อได้</small></div>';
  }
  function idleHtml(t) {
    var n = R.next && R.next[t.id], docs = n && n.docs ? n.docs.slice(0, 5) : [], pics = window.VCGuidePics || {}, pic = pics[IDLE_PIC[t.id]];
    var CK = svg('<path d="M5 12.5l4 4L19 7"/>');
    return '<aside class="cx-idle" aria-label="ผลลัพธ์จะแสดงตรงนี้"><div class="cx-idle-top"><span class="cx-idle-lbl">ผลการคำนวณ</span><span class="cx-idle-st"><i></i>รอข้อมูล</span></div>' +
      '<div class="cx-idle-hero"><div class="cx-idle-art" aria-hidden="true" style="--h:' + (IDLE_HUE[t.id] || 24) + '">' + idleArt(t) + '</div>' +
      '<div class="cx-idle-h"><b>ผลลัพธ์จะแสดงตรงนี้</b><small>กรอกข้อมูลทางซ้ายให้ครบ แล้วกด “คำนวณ” ระบบจะคิดให้ทีละขั้นพร้อมมาตราที่รองรับ</small></div></div>' +
      '<div class="cx-idle-pg" data-pg></div>' + presetHtml(t) +
      '<div class="cx-idle-cols"><div><p class="cx-idle-t">ต้องกรอก <small>แตะเพื่อไปที่ช่อง</small></p><ul class="cx-idle-need" data-need></ul></div>' +
      '<div><p class="cx-idle-t">หลังกดคำนวณ คุณจะเห็น</p><ul class="cx-idle-get">' + GET.map(function (x) { return '<li>' + CK + '<span><b>' + x[0] + '</b><small>' + x[1] + '</small></span></li>'; }).join('') + '</ul></div></div>' +
      (docs.length ? '<div class="cx-idle-docs"><p class="cx-idle-t">ระหว่างนี้ เตรียมเอกสารไว้ได้เลย <small>และแต่ละอย่างใช้ทำอะไร</small></p><ul>' + docs.map(function (d) { return '<li>' + stk('g-info') + '<span><b>' + esc(d) + '</b>' + (DOC_WHY[d] ? '<small>' + esc(DOC_WHY[d]) + '</small>' : '') + '</span></li>'; }).join('') + '</ul></div>' : '') +
      '</aside>';
  }
  function setCrumb(t, cat) {
    var c = document.getElementById('cxCrumb'), sv = document.getElementById('cxSvst'); if (!c) return;
    if (!t) { c.hidden = true; c.innerHTML = ''; if (sv) sv.hidden = true; return; }
    c.innerHTML = '<a href="#">เครื่องมือทั้งหมด</a><i aria-hidden="true">/</i><span>' + esc(catShort(cat)) + '</span><i aria-hidden="true">/</i><b aria-current="page">' + esc(t.short || t.name) + '</b>';
    c.hidden = false; setSv(false);
  }
  function setSv(saved) {
    var sv = document.getElementById('cxSvst'); if (!sv) return;
    sv.hidden = false; sv.classList.toggle('is-ok', !!saved);
    sv.innerHTML = saved ? svg('<path d="M5 12.5l4 4L19 7"/>') + 'บันทึกในประวัติแล้ว' : svg('<rect x="5" y="10.5" width="14" height="9.5" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>') + 'ข้อมูลอยู่ในเครื่องนี้';
  }
  function visibleInp() {
    var t = tool(state.id), inp = {};
    t.fields.forEach(function (f) { if (fieldVisible(f, state.inp) && state.inp[f.k] != null) inp[f.k] = Array.isArray(state.inp[f.k]) ? state.inp[f.k].map(function (r) { return { date: r.date, amount: r.amount }; }) : state.inp[f.k]; });
    return inp;
  }
  function flagAsk(keys, msg) {
    var t = tool(state.id), first = null;
    keys.forEach(function (k) {
      var w = app.querySelector('.cx-f[data-k="' + k + '"]'); if (!w) return;
      w.classList.add('is-bad'); var er = w.querySelector('.cx-err'); er.hidden = false;
      var f = t.fields.filter(function (x) { return x.k === k; })[0];
      er.textContent = msg || (f.type === 'rows' ? 'ใส่ทั้งวันที่และจำนวนเงินให้ครบทุกงวด หรือลบงวดที่ว่างออก' : (state.id === 'overtime' && k === 'otWorkday') ? 'กรอกจำนวนชั่วโมงอย่างน้อย 1 ช่อง (ล่วงเวลา หรือทำงานวันหยุด)' : f.type === 'date' ? 'เลือกวันที่' : f.type === 'choice' || f.type === 'seg' ? 'เลือกหนึ่งข้อ' : 'กรอกตัวเลขที่มากกว่า 0');
      if (!first) first = w;
    });
    return first;
  }

  function calc(record) {
    var t = tool(state.id), inp = visibleInp();
    var res = E.run(state.id, inp), out = app.querySelector('.cx-out');
    app.querySelectorAll('.cx-f.is-bad').forEach(function (x) { x.classList.remove('is-bad'); var er = x.querySelector('.cx-err'); if (er) er.hidden = true; });
    if (res.ask) {
      var first = flagAsk(res.ask);
      out.innerHTML = '<div class="cx-need">' + stk('o-warn', 'cx-need-s') + '<p><b>ยังขาดข้อมูล ' + res.ask.length + ' ช่อง</b>ระบบไม่เดาตัวเลขแทนคุณ กรอกช่องที่ทำเครื่องหมายไว้ก่อน</p></div>';
      if (first) { first.scrollIntoView({ behavior: 'smooth', block: 'center' }); var inEl = first.querySelector('input,select'); if (inEl && inEl.type !== 'radio') setTimeout(function () { inEl.focus({ preventScroll: true }); }, 350); }
      return;
    }
    if (res.error) { out.innerHTML = '<div class="cx-need is-err">' + svg('<circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5v.01"/>') + '<p><b>ตรวจข้อมูลอีกครั้ง</b>' + esc(res.error) + '</p></div>'; return; }
    state.res = res; state.resInp = inp;
    out.innerHTML = (res.blocked ? blockedHtml(res, t) : resultHtml(res, t));
    if (cmp && JSON.stringify(cmp.inp) !== JSON.stringify(inp)) { var cs = out.querySelector('.cx-sum'); cs.insertAdjacentHTML('afterend', cmpHtml(cmp, res, inp, t)); }
    bindResult(out, res, t);
    if (record) {
      var h = getH().filter(function (x) { return !(x.tool === state.id && JSON.stringify(x.inp) === JSON.stringify(inp)); });
      h.unshift({ id: Date.now().toString(36), tool: state.id, inp: inp, at: Date.now(), amount: res.blocked ? null : res.amount, unit: res.unit, head: res.blocked ? 'คำนวณไม่ได้ตามเงื่อนไขกฎหมาย' : res.headline, saved: false });
      setH(h); state.hid = h[0].id; setSv(true);
      cuAmt(out, res);
      if (wide()) { out.scrollTop = 0; if (out.getBoundingClientRect().top < 60) out.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
      else setTimeout(function () { var c = out.querySelector('.cx-res'); if (c) c.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 30);
    }
  }

  function wide() { return window.matchMedia && matchMedia('(min-width: 1024px)').matches; }
  // ตัวเลขผลลัพธ์ไล่ขึ้นนุ่ม ๆ (ค่าสุดท้ายตรงกับผลคำนวณเสมอ)
  function cuAmt(out, r) {
    var p = out.querySelector('.cx-amt'); if (!p || r.blocked || !(r.amount > 0)) return;
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var node = null; p.childNodes.forEach(function (n) { if (n.nodeType === 3 && /\d/.test(n.nodeValue)) node = n; }); if (!node) return;
    var fin = node.nodeValue, to = Math.floor(r.amount), t0 = null, dur = 650;
    (function f(ts) { if (!t0) t0 = ts; var q = Math.min(1, (ts - t0) / dur), e = 1 - Math.pow(1 - q, 3); node.nodeValue = q < 1 ? E.baht(Math.round(to * e)).split('.')[0] : fin; if (q < 1) requestAnimationFrame(f); })(performance.now());
  }
  function secHtml(ids) {
    return ids.map(function (k) {
      var s = R.SEC[k]; if (!s) return '';
      var q = encodeURIComponent((s.law.replace(/ พ\.ศ\. \d+/, '')) + (s.no !== '—' && !/^ตาราง/.test(s.no) ? ' มาตรา ' + s.no.split(' ')[0] : ''));
      var src = (s.src || []).map(function (x) { var o = R.SRC[x]; return '<a href="' + esc(o.url) + '" target="_blank" rel="noopener">' + esc(o.name) + ' ↗</a>'; }).join('');
      return '<details class="cx-sec"><summary><span class="cx-secno">' + (s.no === '—' ? (s.law.indexOf('คำสั่ง') === 0 ? 'คำสั่ง' : 'พ.ร.ก.') : /^ตาราง/.test(s.no) ? esc(s.no) : 'ม. ' + esc(s.no)) + '</span><span class="cx-secg"><b>' + esc(s.gist) + '</b><small>' + esc(s.law) + '</small></span><i aria-hidden="true"></i></summary>' +
        '<div class="cx-sect"><p>' + esc(s.text) + '</p><div class="cx-secl"><a class="cx-lib" href="/library?q=' + q + '">อ่านตัวบทในคลังกฎหมาย Vellum</a>' + src + '</div></div></details>';
    }).join('');
  }
  // แผงมาตรา (คอม): ไฮไลต์ตัวเลข/เงื่อนไข · แยกข้อเป็นรายการ · ติดป้าย "เคสนี้" ที่ข้อที่ตรงกับตัวอย่าง
  var LW_U = '(?:วัน|ชั่วโมง|เท่าครึ่ง|เท่า|บาท|%)';
  var LW_N = new RegExp('(ร้อยละ\\s?[\\d.]+|[\\d][\\d,.]*(?:\\s?[–-]\\s?[\\d][\\d,.]*)?\\s?' + LW_U + '|(?:หนึ่ง|สอง|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ|ร้อย|พัน)+(?:เท่าครึ่ง|เท่า|วัน|บาท))', 'g');
  var LW_D = /([\d][\d,.]*\s?(?:ปี|เดือน)|(?:หนึ่ง|สอง|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ)+(?:ปี|เดือน))/g;
  var LW_K = /(ไม่น้อยกว่า|ไม่เกิน|ภายใน|ไม่ต้อง|ห้าม|ยกเว้น)/g;
  function lwMark(h) {
    return h.replace(/&quot;([^&]{1,24})&quot;/g, '<dfn>$1</dfn>').replace(/\(([^()]{12,})\)/g, '<span class="lw-note">$1</span>')
      .replace(LW_N, '<span class="lw-n">$1</span>').replace(LW_D, '<span class="lw-d">$1</span>').replace(LW_K, '<span class="lw-k">$1</span>');
  }
  function lwHit(item, ctx) {
    var m = item.replace(/,/g, '').match(/\d+(?:\.\d+)?\s?(?:วัน|เท่าครึ่ง|เท่า|บาท)/g) || [];
    return m.some(function (t) { var n = t.match(/[\d.]+/)[0], u = t.replace(/[\d.\s]/g, ''); return new RegExp('(^|[^\\d.])' + n.replace('.', '\\.') + '\\s?' + u).test(ctx); });
  }
  // ข้อที่ลงท้ายด้วยจำนวน (เช่น "ครบ 3 ปีแต่ไม่ครบ 6 ปี 180 วัน") → แถวตาราง: กรณี | อัตรา + แถบสัดส่วน
  function lwRow(it) {
    var m = it.match(/^(.*?)\s*(?:(ร้อยละ)\s?([\d.]+)|(\d[\d,.]*)\s?(วัน|บาท|เท่าครึ่ง|เท่า))\s*(?:\((.*)\))?$/);
    if (!m || !m[1] || m[1].length > 90) return null;
    var cond = m[1], sub = '', k = cond.indexOf('ไม่น้อยกว่า');
    if (k > 0) { sub = cond.slice(k).trim(); cond = cond.slice(0, k).trim(); }
    cond = cond.replace(/^ครบ\s?(.+?)\s?แต่ไม่ครบ\s?(.+)$/, '$1 – ไม่ถึง $2').replace(/^ครบ\s?(.+?)ขึ้นไป$/, '$1 ขึ้นไป').replace(/^เงินได้สุทธิ\s?/, '');
    var v = m[2] ? m[3] : m[4], u = m[2] ? '%' : m[5];
    return { cond: cond, sub: sub, v: v, u: u, n: parseFloat(v.replace(/,/g, '')), note: m[6] || '' };
  }
  function lawSecs(ids, ctx, who) {
    return ids.map(function (k, i) {
      var s = R.SEC[k]; if (!s) return '';
      var q = encodeURIComponent((s.law.replace(/ พ\.ศ\. \d+/, '')) + (s.no !== '—' && !/^ตาราง/.test(s.no) ? ' มาตรา ' + s.no.split(' ')[0] : ''));
      var no = s.no === '—' ? (s.law.indexOf('คำสั่ง') === 0 ? 'คำสั่ง' : 'พ.ร.ก.') : esc(s.no.replace(/^ตาราง\s?/, ''));
      var t = esc(s.text), lead = '', items = t.split(' · ');
      if (items.length < 2) items = t.split(/\s(?=\(\d+\)\s)/);
      if (items.length > 1) { var c = items[0].indexOf(':'); if (c > 0 && c < items[0].length - 1) { lead = items[0].slice(0, c + 1); items[0] = items[0].slice(c + 1).trim(); } else if (!/^\(\d+\)/.test(items[0]) && !lwRow(items[0])) lead = items.shift(); }
      var hits = items.map(function (it) { return lwHit(it, ctx); }), nh = hits.filter(Boolean).length, any = false;
      var rows = items.map(lwRow), nr = rows.filter(Boolean).length, tag = '<em class="lw-me">' + (who ? 'เคส' + esc(who) : 'เคสนี้') + '</em>';
      var body = lead ? '<p class="lw-lead">' + lwMark(lead) + '</p>' : '';
      var us = {}; rows.forEach(function (r) { if (r) us[r.u] = 1; });
      if (items.length > 2 && nr >= 3 && nr >= items.length - 1 && Object.keys(us).length === 1) {
        var mx = Math.max.apply(null, rows.filter(Boolean).map(function (r) { return r.n; })), sub = (rows.filter(function (r) { return r && r.sub; })[0] || {}).sub || '', rest = [];
        body += '<div class="lw-tb" role="table"><div class="lw-th" role="row"><span role="columnheader">กรณี</span><span role="columnheader">' + (sub ? lwMark(sub.replace(/^ไม่น้อยกว่า/, 'ขั้นต่ำ · ')) : 'อัตรา') + '</span></div>' +
          items.map(function (it, j) {
            var r = rows[j]; if (!r) { rest.push(it); return ''; }
            var on = hits[j] && nh <= 2; any = any || on;
            return '<div class="lw-tr' + (on ? ' is-hit' : '') + '" role="row" style="--w:' + Math.max(6, Math.round(r.n / mx * 100)) + '%"><span class="lw-c" role="cell">' + lwMark(r.cond) + (r.note ? '<small>' + r.note + '</small>' : '') + (on ? tag : '') + '</span><span class="lw-v" role="cell"><b>' + r.v + '</b><small>' + r.u + '</small></span><i class="lw-bar" aria-hidden="true"></i></div>';
          }).join('') + '</div>';
        if (rest.length) body += '<ul class="lw-l">' + rest.map(function (it) { return '<li>' + lwMark(it) + '</li>'; }).join('') + '</ul>';
      } else if (items.length > 1) {
        body += '<ul class="lw-l">' + items.map(function (it, j) { var on = hits[j] && nh <= 2; any = any || on; var cm = it.match(/^(\(\d+\)(?:\s?\([ก-ฮ]\))?)\s*/); return '<li' + (on ? ' class="is-hit"' : '') + (cm ? ' data-n="' + cm[1].replace(/\s/g, '') + '"' + (cm[1].length > 4 ? ' class="is-w"' : '') : '') + '>' + lwMark(cm ? it.slice(cm[0].length) : it) + (on ? tag : '') + '</li>'; }).join('') + '</ul>';
      } else body = '<p class="lw-lead">' + lwMark(t) + '</p>';
      var src = (s.src || []).map(function (x) { var o = R.SRC[x]; return '<a class="lw-src" href="' + esc(o.url) + '" target="_blank" rel="noopener"><span>' + esc(o.name) + '</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>'; }).join('');
      return '<details class="lw-s' + (any ? ' has-hit' : '') + '" style="--i:' + i + '"' + (i === 0 || any ? ' open' : '') + '><summary><span class="lw-no"><small>' + (/^\d/.test(s.no) ? 'มาตรา' : /^ตาราง/.test(s.no) ? 'ตาราง' : '&nbsp;') + '</small><b>' + no.replace(/^(\S+)\s(.+)$/, '$1</b><em>$2</em>').replace(/^([^<]*)$/, '$1</b>') + '</span><span class="lw-g"><b>' + esc(s.gist) + '</b><small>' + esc(s.law) + '</small></span><i aria-hidden="true"></i></summary>' +
        '<div class="lw-b">' + body + '<div class="lw-a"><a class="lw-lib" href="/library?q=' + q + '"><span>อ่านตัวบทเต็มในคลังกฎหมาย</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>' + (src ? '<div class="lw-srcs"><small>แหล่งอ้างอิง</small>' + src + '</div>' : '') + '</div></div></details>';
    }).join('');
  }
  function srcList(ids) {
    var seen = {}, out = [];
    ids.forEach(function (k) { var s = R.SEC[k]; if (s) (s.src || []).forEach(function (x) { if (!seen[x]) { seen[x] = 1; out.push(R.SRC[x]); } }); });
    return out.map(function (o) { return '<li><a href="' + esc(o.url) + '" target="_blank" rel="noopener">' + esc(o.name) + ' ↗</a></li>'; }).join('');
  }
  function stepsHtml(steps) {
    return '<ol class="cx-steps">' + steps.map(function (s) {
      return '<li><b>' + esc(s.t) + '</b>' + (s.f ? '<code>' + esc(s.f) + '</code>' : '') + '<p>' + esc(s.d).replace(/\n/g, '<br>') + '</p></li>';
    }).join('') + '</ol>';
  }
  function resultHtml(r, t) {
    var amt = E.baht(r.amount).split('.');
    var parts = r.parts && r.parts.length > 1 ? '<ul class="cx-parts">' + r.parts.map(function (p) { return '<li><span>' + esc(p[0]) + '</span><b>' + E.baht(p[1]) + '</b></li>'; }).join('') + '</ul>' : '';
    var table = r.table ? '<div class="cx-blk"><h3>ภาษีในแต่ละขั้น</h3><table class="cx-tbl"><thead><tr><th>เงินได้สุทธิ (บาท)</th><th>อัตรา</th><th>ภาษี</th></tr></thead><tbody>' +
      r.table.map(function (x) { return '<tr><td>' + esc(x.range) + '</td><td>' + (x.rate * 100) + '%</td><td>' + E.baht(x.tax) + '</td></tr>'; }).join('') + '</tbody></table></div>' : '';
    return '<section class="cx-res" tabindex="-1">' +
      '<div class="cx-sum"><small>' + esc(r.headline) + '</small><p class="cx-amt"><span class="cx-cur">฿</span>' + amt[0] + '<span class="cx-dec">.' + amt[1] + '</span></p><p class="cx-sub">' + esc(r.sub) + '</p>' + parts +
      '<div class="cx-acts"><button type="button" class="cx-act" data-act="copy">' + svg('<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>') + 'คัดลอกผล</button><button type="button" class="cx-act" data-act="print">' + svg('<path d="M7 9V4h10v5M7 17H5a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h14a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-2"/><rect x="7" y="14" width="10" height="6" rx="1"/>') + 'พิมพ์ / PDF</button><button type="button" class="cx-act" data-act="save">' + svg('<path d="M6 4h12v16l-6-4-6 4z"/>') + '<span>บันทึก</span></button><button type="button" class="cx-act" data-act="cmp">' + svg('<path d="M7 4v16M17 4v16M3.5 8H10.5M13.5 16h7"/>') + '<span>เทียบกรณี</span></button></div></div>' +
      nextHtml(t, r) + whatIfHtml(t) +
      (r.used && r.used.length ? '<div class="cx-blk"><h3>ข้อมูลที่ใช้คำนวณ</h3><dl class="cx-used">' + r.used.map(function (u) { return '<div><dt>' + esc(u[0]) + '</dt><dd>' + esc(u[1]) + '</dd></div>'; }).join('') + '</dl></div>' : '') +
      '<div class="cx-blk"><h3>สูตรที่ใช้</h3><p class="cx-formula">' + esc(r.formula) + '</p></div>' +
      '<div class="cx-blk"><h3>วิธีคิดทีละขั้น</h3>' + stepsHtml(r.steps) + '</div>' + table +
      (r.notes && r.notes.length ? '<div class="cx-blk"><h3>เงื่อนไขและข้อควรรู้</h3><ul class="cx-notes">' + r.notes.map(function (n) { return '<li>' + esc(n) + '</li>'; }).join('') + '</ul></div>' : '') +
      '<div class="cx-blk"><h3>มาตราที่เกี่ยวข้อง</h3><p class="cx-blkh">แตะเพื่ออ่านสาระของมาตราและเปิดตัวบท</p>' + secHtml(r.sec) + '</div>' +
      '<div class="cx-blk cx-ref"><h3>แหล่งอ้างอิง</h3><ul>' + srcList(r.sec) + '</ul><p class="cx-ver">ตรวจหลักเกณฑ์กับแหล่งทางการล่าสุด ' + thDateISO(t.verified) + '</p></div>' +
      askHtml() + '</section>';
  }
  function blockedHtml(r, t) {
    return '<section class="cx-res is-block" tabindex="-1"><div class="cx-sum"><small>ผลตามเงื่อนไขกฎหมาย</small><p class="cx-blk-t">ยังคำนวณเป็นจำนวนเงินไม่ได้</p><p class="cx-why">' + esc(r.reason) + '</p></div>' + nextHtml(t, r) +
      '<div class="cx-blk"><h3>มาตราที่เกี่ยวข้อง</h3>' + secHtml(r.sec) + '</div>' +
      '<div class="cx-blk cx-ref"><h3>แหล่งอ้างอิง</h3><ul>' + srcList(r.sec) + '</ul><p class="cx-ver">ตรวจหลักเกณฑ์กับแหล่งทางการล่าสุด ' + thDateISO(t.verified) + '</p></div>' + askHtml() + '</section>';
  }
  function plainText(r, t) {
    var L = ['Vellum · ' + t.name, r.headline + ': ' + E.baht(r.amount) + ' ' + r.unit, r.sub, ''];
    if (r.used) { L.push('ข้อมูลที่ใช้'); r.used.forEach(function (u) { L.push('- ' + u[0] + ': ' + u[1]); }); L.push(''); }
    L.push('สูตร: ' + r.formula, '', 'วิธีคิด');
    r.steps.forEach(function (s, i) { L.push((i + 1) + '. ' + s.t + ': ' + s.d.replace(/\n/g, ' / ')); });
    L.push('', 'มาตราที่เกี่ยวข้อง: ' + r.sec.map(function (k) { var s = R.SEC[k]; return s ? (s.no !== '—' ? 'ม.' + s.no + ' ' : '') + s.law : ''; }).join(' · '));
    var nx = R.next[t.id]; if (nx) { L.push('', 'ทำอะไรต่อ'); nx.steps.forEach(function (st, i) { L.push((i + 1) + '. ' + st.t); }); L.push('ติดต่อ: ' + nx.call.map(function (k) { var c = R.CALL[k]; return c.tel ? c.n + ' ' + c.tel : c.label; }).join(' · ')); }
    L.push('ผลคำนวณเบื้องต้น ไม่ใช่คำปรึกษาทางกฎหมาย · ' + location.origin + '/calc/#' + t.id);
    return L.join('\n');
  }
  function bindResult(out, r, t) {
    var save = out.querySelector('[data-act="save"]'), copy = out.querySelector('[data-act="copy"]');
    function paintSave() { var h = getH().filter(function (x) { return x.id === state.hid; })[0]; if (save) { save.classList.toggle('is-on', !!(h && h.saved)); save.querySelector('span').textContent = h && h.saved ? 'บันทึกแล้ว' : 'บันทึก'; } }
    var pr = out.querySelector('[data-act="print"]'); if (pr) pr.onclick = function () { window.print(); };
    if (copy) copy.onclick = function () {
      var txt = plainText(r, t);
      (navigator.clipboard && navigator.clipboard.writeText ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () { toast('คัดลอกผลแล้ว'); }, function () {
        var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); toast('คัดลอกผลแล้ว'); } catch (e) { toast('คัดลอกไม่สำเร็จ'); } ta.remove();
      });
    };
    var cb = out.querySelector('[data-act="cmp"]');
    if (cb) cb.onclick = function () {
      cmp = { tool: state.id, inp: JSON.parse(JSON.stringify(state.resInp)), res: r };
      var bar = app.querySelector('.cx-cmpbar'); bar.outerHTML = cmpBarHtml(); bindCmpBar();
      app.querySelector('.cx-cmpbar').scrollIntoView({ behavior: 'smooth', block: 'center' });
      toast('ตั้งเป็นกรณี A แล้ว แก้ตัวเลขแล้วกดคำนวณเพื่อเทียบ');
    };
    bindWhatIf(out, r, t); bindAsk(out, r, t); bindNext(out, t);
    if (save) { paintSave(); save.onclick = function () { var h = getH(); h.forEach(function (x) { if (x.id === state.hid) x.saved = !x.saved; }); setH(h); paintSave(); toast(save.classList.contains('is-on') ? 'บันทึกไว้ในประวัติแล้ว' : 'เอาออกจากรายการที่บันทึกแล้ว'); }; }
  }

  /* ---------- ลองเปลี่ยนตัวเลข (คำนวณสดด้วยสูตรเดิม) ---------- */
  function numFields(t) { return t.fields.filter(function (f) { return (f.type === 'money' || f.type === 'num') && fieldVisible(f, state.inp) && state.resInp && state.resInp[f.k] != null && state.resInp[f.k] !== ''; }); }
  function toN(v) { var n = Number(String(v == null ? '' : v).replace(/,/g, '')); return isFinite(n) ? n : NaN; }
  function niceStep(f, v) { if (f.type === 'num') return v >= 100 ? 10 : 1; var s = Math.abs(v) * 0.05; if (!(s > 0)) return 100; var p = Math.pow(10, Math.floor(Math.log10(s))); return Math.max(1, Math.round(s / p) * p); }
  function whatIfHtml(t) {
    var fs = numFields(t); if (!fs.length) return '';
    return '<details class="cx-blk cx-wi"><summary><span class="cx-wi-ic">' + svg('<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>') + '</span><span><b>ลองเปลี่ยนตัวเลข</b><small>ดูว่าถ้าตัวเลขต่างไป ผลจะเปลี่ยนเท่าไร</small></span><i aria-hidden="true"></i></summary><div class="cx-wi-b">' +
      fs.map(function (f) {
        var v = toN(state.resInp[f.k]);
        return '<div class="cx-wi-r" data-k="' + f.k + '"><label for="cxWi_' + f.k + '">' + esc(f.label) + '</label><div class="cx-wi-c"><button type="button" data-d="-1" aria-label="ลด' + esc(f.label) + '">−</button><div class="cx-in"><input id="cxWi_' + f.k + '" type="text" inputmode="decimal" value="' + v.toLocaleString('en-US', { maximumFractionDigits: 2 }) + '" data-step="' + niceStep(f, v) + '"><span class="cx-u">' + esc(unitOf(f, state.inp)) + '</span></div><button type="button" data-d="1" aria-label="เพิ่ม' + esc(f.label) + '">+</button></div></div>';
      }).join('') +
      '<div class="cx-wi-o" aria-live="polite"></div><div class="cx-wi-a"><button type="button" class="cx-act" data-wi="reset">กลับเป็นค่าเดิม</button><button type="button" class="cx-act is-pri" data-wi="use">ใช้ตัวเลขนี้</button></div></div></details>';
  }
  function bindWhatIf(out, r, t) {
    var box = out.querySelector('.cx-wi'); if (!box) return;
    var o = box.querySelector('.cx-wi-o');
    function cur() { var inp = JSON.parse(JSON.stringify(state.resInp)); box.querySelectorAll('.cx-wi-r').forEach(function (w) { inp[w.dataset.k] = w.querySelector('input').value.replace(/,/g, ''); }); return inp; }
    function paint() {
      var inp = cur(), changed = JSON.stringify(inp) !== JSON.stringify(state.resInp);
      box.querySelectorAll('.cx-wi-r').forEach(function (w) { w.classList.toggle('is-ch', String(toN(w.querySelector('input').value)) !== String(toN(state.resInp[w.dataset.k]))); });
      if (!changed) { o.innerHTML = '<p class="cx-wi-h">แตะ + / − หรือพิมพ์ตัวเลขใหม่ ผลจะคำนวณให้ทันที</p>'; return; }
      var x = E.run(state.id, inp);
      if (x.ask || x.error) { o.innerHTML = '<p class="cx-wi-h is-bad">' + esc(x.error || 'ตัวเลขยังไม่ครบหรือไม่ถูกต้อง') + '</p>'; return; }
      if (x.blocked) { o.innerHTML = '<p class="cx-wi-h is-bad">กรณีนี้ไม่เข้าเงื่อนไขที่จะได้เงิน: ' + esc(x.reason) + '</p>'; return; }
      var base = r.blocked ? 0 : r.amount, d = Math.round((x.amount - base) * 100) / 100;
      o.innerHTML = '<div class="cx-wi-res"><small>' + esc(x.headline) + '</small><b>฿' + E.baht(x.amount) + '</b><span class="cx-diff ' + (d > 0 ? 'is-up' : d < 0 ? 'is-dn' : '') + '">' + (d > 0 ? '+' : d < 0 ? '−' : '±') + E.baht(Math.abs(d)) + '</span><em>' + esc(x.sub) + '</em></div>';
    }
    box.querySelectorAll('.cx-wi-r').forEach(function (w) {
      var el = w.querySelector('input');
      el.addEventListener('input', paint);
      w.querySelectorAll('[data-d]').forEach(function (b) { b.onclick = function () { var v = toN(el.value) || 0, st = +el.dataset.step; v = Math.max(0, Math.round((v + st * +b.dataset.d) / st) * st); el.value = v.toLocaleString('en-US', { maximumFractionDigits: 2 }); paint(); }; });
    });
    box.querySelector('[data-wi="reset"]').onclick = function () { box.querySelectorAll('.cx-wi-r').forEach(function (w) { w.querySelector('input').value = toN(state.resInp[w.dataset.k]).toLocaleString('en-US', { maximumFractionDigits: 2 }); }); paint(); };
    box.querySelector('[data-wi="use"]').onclick = function () {
      var inp = cur(); if (JSON.stringify(inp) === JSON.stringify(state.resInp)) { toast('ยังไม่ได้เปลี่ยนตัวเลข'); return; }
      if (!cmp) cmp = { tool: state.id, inp: JSON.parse(JSON.stringify(state.resInp)), res: r };   // เก็บผลเดิมไว้เป็นกรณี A ให้อัตโนมัติ
      box.querySelectorAll('.cx-wi-r').forEach(function (w) { state.inp[w.dataset.k] = w.querySelector('input').value; });
      renderForm(); var bar = app.querySelector('.cx-cmpbar'); bar.outerHTML = cmpBarHtml(); bindCmpBar(); calc(true);
    };
    paint();
  }

  /* ---------- เทียบ 2 กรณี ---------- */
  var cmp = null;
  function cmpBarHtml() {
    if (!cmp) return '<div class="cx-cmpbar" hidden></div>';
    return '<div class="cx-cmpbar"><span class="cx-cmp-tag">A</span><p><b>กรณี A: ' + (cmp.res.blocked ? 'ไม่เข้าเงื่อนไข' : '฿' + E.baht(cmp.res.amount)) + '</b>แก้ตัวเลขด้านล่างแล้วกด "คำนวณ" เพื่อเทียบเป็นกรณี B</p><button type="button" class="cx-cmp-x" aria-label="เลิกเทียบ">×</button></div>';
  }
  function bindCmpBar() { var x = app.querySelector('.cx-cmp-x'); if (x) x.onclick = function () { cmp = null; var bar = app.querySelector('.cx-cmpbar'); bar.outerHTML = cmpBarHtml(); var c = app.querySelector('.cx-cmp'); if (c) c.remove(); toast('เลิกเทียบแล้ว'); }; }
  function usedMap(r) { var m = {}; (r.used || []).forEach(function (u) { m[u[0]] = u[1]; }); return m; }
  function cmpHtml(c, b, inp, t) {
    var a = c.res, av = a.blocked ? 0 : a.amount, bv = b.blocked ? 0 : b.amount, d = Math.round((bv - av) * 100) / 100;
    var ma = usedMap(a), mb = usedMap(b), keys = [];
    Object.keys(ma).concat(Object.keys(mb)).forEach(function (k) { if (keys.indexOf(k) < 0 && ma[k] !== mb[k]) keys.push(k); });
    if (!keys.length) t.fields.forEach(function (f) { if (String(c.inp[f.k] || '') !== String(inp[f.k] || '') && !Array.isArray(inp[f.k])) keys.push(f.label); });
    var rows = keys.slice(0, 6).map(function (k) { return '<tr><th>' + esc(k) + '</th><td>' + esc(ma[k] != null ? ma[k] : '—') + '</td><td>' + esc(mb[k] != null ? mb[k] : '—') + '</td></tr>'; }).join('');
    var amt = function (r) { return r.blocked ? 'ไม่เข้าเงื่อนไข' : '฿' + E.baht(r.amount); };
    return '<section class="cx-blk cx-cmp"><h3>เทียบ 2 กรณี</h3><div class="cx-cmp-g"><div><span class="cx-cmp-tag">A</span><b>' + amt(a) + '</b></div><div class="is-b"><span class="cx-cmp-tag">B</span><b>' + amt(b) + '</b></div></div>' +
      '<p class="cx-cmp-d">กรณี B ' + (d > 0 ? 'มากกว่า' : d < 0 ? 'น้อยกว่า' : 'เท่ากับ') + ' กรณี A' + (d ? ' <b class="cx-diff ' + (d > 0 ? 'is-up' : 'is-dn') + '">' + E.baht(Math.abs(d)) + ' บาท</b>' : '') + '</p>' +
      (rows ? '<table class="cx-tbl cx-cmp-t"><thead><tr><th>สิ่งที่ต่างกัน</th><th>A</th><th>B</th></tr></thead><tbody>' + rows + '</tbody></table>' : '') + '</section>';
  }

  /* ---------- ถาม AI เกี่ยวกับผลนี้ (อธิบายจากผลที่คำนวณแล้วเท่านั้น) ---------- */
  function askHtml() {
    return '<div class="cx-blk cx-ask"><h3>' + svg('<path d="M4 6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5v7a2.5 2.5 0 0 1-2.5 2.5H10l-4.5 4v-4A2.5 2.5 0 0 1 4 13.5z"/>') + 'ถาม AI เกี่ยวกับผลนี้</h3><p class="cx-blkh">AI อธิบายจากตัวเลข สูตร และมาตราข้างบนเท่านั้น ไม่สร้างตัวเลขใหม่ · <span data-ai-left>' + leftTxt() + '</span></p>' +
      '<div class="cx-ask-s"><button type="button" data-q="อธิบายผลนี้แบบภาษาง่าย ๆ">อธิบายแบบง่าย ๆ</button><button type="button" data-q="ทำไมได้ผลเท่านี้ ขั้นไหนสำคัญที่สุด">ทำไมได้เท่านี้</button><button type="button" data-q="ถ้าไม่ได้รับตามนี้ ควรติดต่อใครหรือทำอะไรต่อ">ถ้าไม่ได้ตามนี้ทำไง</button></div>' +
      '<form class="cx-ask-f" novalidate><label class="cx-sr" for="cxAskT">คำถามของคุณ</label><input id="cxAskT" type="text" maxlength="300" placeholder="พิมพ์คำถาม เช่น ต้องได้รับเงินนี้ภายในกี่วัน"><button type="submit" aria-label="ส่งคำถาม">' + svg('<path d="M5 12h13M13 6.5 18.5 12 13 17.5"/>') + '</button></form><div class="cx-ask-o" aria-live="polite"></div></div>';
  }
  function askContext(r, t) {
    var L = ['เครื่องมือ: ' + t.name];
    if (r.blocked) { L.push('ผล: คำนวณเป็นเงินไม่ได้ เพราะ ' + r.reason); }
    else { L.push(plainText(r, t).split('\n').slice(1, -1).join('\n')); if (r.notes && r.notes.length) L.push('เงื่อนไข: ' + r.notes.join(' / ')); }
    L.push('สาระของมาตรา:'); r.sec.forEach(function (k) { var s = R.SEC[k]; if (s) L.push('- ' + (s.no !== '—' ? 'ม.' + s.no + ' ' : '') + s.law + ': ' + s.gist + ' — ' + s.text); });
    return L.join('\n').slice(0, 6000);
  }
  function bindAsk(out, r, t) {
    var box = out.querySelector('.cx-ask'); if (!box) return;
    var f = box.querySelector('form'), inp = f.querySelector('input'), o = box.querySelector('.cx-ask-o'), btn = f.querySelector('button');
    function send(q) {
      q = q.trim(); if (q.length < 3) { inp.focus(); return; }
      btn.disabled = true; o.innerHTML = '<div class="cx-ask-a is-wait"><p class="cx-ask-q">' + esc(q) + '</p><p>กำลังอ่านผลคำนวณ…</p></div>';
      api('ask', { question: q, context: askContext(r, t) }).then(function (j) {
        aiLeft = j.left; paintLeft();
        o.innerHTML = '<div class="cx-ask-a"><p class="cx-ask-q">' + esc(q) + '</p><div class="cx-ask-t">' + esc(j.answer).replace(/\n+/g, '<br>') + '</div><small>คำตอบจาก AI เป็นข้อมูลเบื้องต้น ตรวจกับมาตราข้างบนเสมอ ไม่ใช่คำปรึกษาทางกฎหมาย</small></div>';
        inp.value = '';
      }, function (err) { if (err.left != null) { aiLeft = err.left; paintLeft(); } o.innerHTML = '<p class="cx-ai-msg is-err">' + esc(err.message) + '</p>'; })
        .then(function () { btn.disabled = false; });
    }
    f.addEventListener('submit', function (e) { e.preventDefault(); send(inp.value); });
    box.querySelectorAll('[data-q]').forEach(function (b) { b.onclick = function () { send(b.dataset.q); }; });
    if (aiLeft == null) api('quota').then(function (j) { aiLeft = j.left; paintLeft(); }, function () {});
  }

  /* ---------- ประวัติ ---------- */
  var sheet = document.getElementById('cxSheet');
  var HIST_ART = '<svg viewBox="0 0 220 150" xmlns="http://www.w3.org/2000/svg" style="stroke:none"><defs><linearGradient id="ha-p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#efe0bd"/></linearGradient><radialGradient id="ha-g" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#e8c98c" stop-opacity=".22"/><stop offset="1" stop-color="#e8c98c" stop-opacity="0"/></radialGradient></defs>' +
    '<rect width="220" height="150" fill="url(#ha-g)"/><g fill="none" stroke="#e8c98c" stroke-opacity=".14"><circle cx="110" cy="76" r="52"/><circle cx="110" cy="76" r="68"/></g>' +
    '<g transform="rotate(-10 86 82)"><rect x="56" y="38" width="62" height="82" rx="8" fill="#1c2753" stroke="#8fa3e0" stroke-opacity=".3"/><rect x="66" y="52" width="34" height="4" rx="2" fill="#8fa3e0" fill-opacity=".3"/><rect x="66" y="62" width="42" height="4" rx="2" fill="#8fa3e0" fill-opacity=".2"/></g>' +
    '<g transform="rotate(4 120 80)"><path d="M86 30h66a8 8 0 0 1 8 8v86l-6.6-4.4-6.6 4.4-6.6-4.4-6.6 4.4-6.6-4.4-6.6 4.4-6.6-4.4-6.6 4.4-6.6-4.4-6.6 4.4V38a8 8 0 0 1 8-8z" fill="url(#ha-p)"/><rect x="98" y="44" width="40" height="5" rx="2.5" fill="#9a7a3c" fill-opacity=".5"/><text x="98" y="78" font-family="IBM Plex Sans Thai,sans-serif" font-size="18" font-weight="700" fill="#2a2112">฿</text><rect x="112" y="65" width="34" height="14" rx="5" fill="#2a2112" fill-opacity=".14"/><rect x="98" y="90" width="48" height="4" rx="2" fill="#2a2112" fill-opacity=".14"/><rect x="98" y="100" width="36" height="4" rx="2" fill="#2a2112" fill-opacity=".14"/></g>' +
    '<g transform="translate(160 104)"><circle r="20" fill="#0f1736" stroke="#e8c98c" stroke-width="2"/><path d="M0-11V0l7 5" fill="none" stroke="#f6e2b3" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle r="2" fill="#f6e2b3"/></g>' +
    '<g fill="#ffe7a8"><path class="ia-sp" d="M44 34l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><circle class="ia-sp s2" cx="184" cy="40" r="2.2"/></g></svg>';
  function openHist() {
    var h = getH(), b = document.getElementById('cxSheetB');
    if (!h.length) {
      b.innerHTML = '<div class="cx-hempty"><div class="cx-hempty-art" aria-hidden="true">' + HIST_ART + '</div><b>ยังไม่มีประวัติ</b><p>ทุกครั้งที่กด “คำนวณ” ผลจะถูกเก็บไว้ตรงนี้อัตโนมัติ กดดูซ้ำ แก้ตัวเลข หรือกดบันทึกเก็บไว้ได้</p>' +
        '<p class="cx-hempty-t">ลองเริ่มจากเครื่องมือเหล่านี้</p><div class="cx-hq">' + R.tools.slice(0, 4).map(function (t) { return '<button type="button" data-go="' + t.id + '">' + stk(t.id) + '<span>' + esc(t.short) + '</span></button>'; }).join('') + '</div></div>';
      b.querySelectorAll('[data-go]').forEach(function (x) { x.onclick = function () { closeHist(); location.hash = x.dataset.go; }; });
    }
    else {
      var saved = h.filter(function (x) { return x.saved; }), rest = h.filter(function (x) { return !x.saved; });
      var row = function (x) {
        var t = tool(x.tool); if (!t) return '';
        var dt = new Date(x.at);
        return '<li' + (x.saved ? ' class="is-sv"' : '') + ' style="--h:' + (IDLE_HUE[x.tool] || 24) + '"><button type="button" class="cx-hrow" data-open="' + x.id + '"><span class="cx-ic sm is-stk">' + stk(x.tool) + '</span><span><b>' + esc(t.short) + '</b><small>' + dt.toLocaleDateString('th-TH', { day: 'numeric', month: 'short' }) + ' ' + dt.toLocaleTimeString('th-TH', { hour: '2-digit', minute: '2-digit' }) + '</small></span><em' + (x.amount == null ? ' class="is-na"' : '') + '>' + (x.amount == null ? 'ไม่เข้าเงื่อนไข' : '<small>฿</small>' + E.baht(x.amount).split('.')[0] + '<small>.' + E.baht(x.amount).split('.')[1] + '</small>') + '</em><i class="cx-hgo" aria-hidden="true">›</i></button><button type="button" class="cx-hdel" data-del="' + x.id + '" aria-label="ลบรายการนี้">×</button></li>';
      };
      b.innerHTML = '<div class="cx-hstat"><span><b>' + h.length + '</b><small>รายการ</small></span><span><b>' + saved.length + '</b><small>บันทึกไว้</small></span><span><b>' + new Set(h.map(function (x) { return x.tool; })).size + '</b><small>เครื่องมือที่ใช้</small></span></div>' +
        (saved.length ? '<h3 class="cx-hh is-sv">บันทึกไว้ <i>' + saved.length + '</i></h3><ul class="cx-hl">' + saved.map(row).join('') + '</ul>' : '') +
        (rest.length ? '<h3 class="cx-hh">ล่าสุด <i>' + rest.length + '</i></h3><ul class="cx-hl">' + rest.map(row).join('') + '</ul>' : '') +
        '<button type="button" class="cx-hclear">ล้างประวัติที่ไม่ได้บันทึก</button>';
      b.querySelectorAll('[data-open]').forEach(function (x) { x.onclick = function () { var it = getH().filter(function (y) { return y.id === x.dataset.open; })[0]; if (!it) return; closeHist(); history.pushState(null, '', '#' + it.tool); open(it.tool, it.inp, true); state.hid = it.id; var out = app.querySelector('.cx-out'); bindResult(out, state.res, tool(it.tool)); setSv(true); }; });
      b.querySelectorAll('[data-del]').forEach(function (x) { x.onclick = function () { setH(getH().filter(function (y) { return y.id !== x.dataset.del; })); openHist(); }; });
      b.querySelector('.cx-hclear').onclick = function () { setH(getH().filter(function (y) { return y.saved; })); openHist(); toast('ล้างแล้ว'); };
    }
    sheet.hidden = false; requestAnimationFrame(function () { sheet.classList.add('is-in'); });
  }
  function closeHist() { sheet.classList.remove('is-in'); setTimeout(function () { sheet.hidden = true; }, 220); }
  document.getElementById('cxHistBtn').onclick = openHist;
  sheet.addEventListener('click', function (e) { if (e.target.closest('[data-close]')) closeHist(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !sheet.hidden) closeHist(); });

  function route() { var id = location.hash.slice(1); if (id && tool(id)) open(id); else home(); }
  window.addEventListener('hashchange', route);
  updHistN(); route();
})();
