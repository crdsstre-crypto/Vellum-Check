/* perf-heat.js (v2) — กันเว็บหน่วงตอนมือถือร้อน / แบตต่ำ / Low Power Mode
   มือถือที่ร้อนจะลดความเร็วชิปเอง เฟรมเรตตก ของประดับที่วิ่งตลอด (ฉากเคลื่อนไหว เบลอ เงา) เลยทำให้กระตุก
   สคริปต์นี้แอบวัดเฟรมเรตสั้น ๆ เป็นระยะ (ครั้งละ ~1 วินาที ทุก ~8 วินาที กินแรงน้อยมาก)
   ถ้ากระตุกติดกัน 2 รอบ → ลดของประดับทีละขั้น และคงไว้ตลอดการเปิดเว็บรอบนี้ (ปิดแท็บแล้วเปิดใหม่ = เริ่มเต็มใหม่)
     ขั้น 1  html.vc-lite : ปิดเบลอฉากหลัง (backdrop-filter) และเงาของสติกเกอร์ · ลดของลอยในหน้าแรก (perf-boost.css)
     ขั้น 2  html.vc-cool : หยุดฉากเคลื่อนไหวพื้นหลัง (perf-guard.js ถือว่า "พักไว้") และให้แอนิเมชันวนซ้ำเล่นรอบเดียวแล้วหยุด
   เนื้อหา ปุ่ม และการทำงานทุกอย่างเหมือนเดิม หน้าตาแค่เรียบลงตอนเครื่องไม่ไหว
   ใช้ร่วมกันทุกหน้า: หน้าหลัก /calc/ /library /guide คลิป · ฉากพื้นหลังทุกธีมโดนกฎเดียวกัน เปลี่ยนธีมแล้วยังเฝ้าต่อ */
(function () {
  'use strict';
  if (window.__vcHeat) return; window.__vcHeat = 1;
  var root = document.documentElement, KEY = 'vc_heat';
  var level = 0;
  function apply(l) {
    level = l;
    root.classList.toggle('vc-lite', l >= 1);
    root.classList.toggle('vc-cool', l >= 2);
    window.VCLite = l >= 1; window.VCHeat = l;
    try { sessionStorage.setItem(KEY, String(l)); } catch (e) {}
    if (window.VCPause && window.VCPause.check) window.VCPause.check();
  }
  /* กฎ CSS กลาง ใช้ได้ทุกหน้าที่โหลดสคริปต์นี้ (คลังกฎหมาย คลังเรียนรู้ คลิป เครื่องคำนวณ หน้าหลัก) */
  try {
    var css = document.createElement('style'); css.id = 'vc-heat-css';
    css.textContent = 'html.vc-lite *,html.vc-lite *::before,html.vc-lite *::after{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}' +
      'html.vc-lite img,html.vc-lite svg image{filter:none!important}' +
      'html.vc-cool *,html.vc-cool *::before,html.vc-cool *::after{animation-iteration-count:1!important}';
    (document.head || root).appendChild(css);
  } catch (e) {}
  var saved = 0; try { saved = +sessionStorage.getItem(KEY) || 0; } catch (e) {}
  /* เปิดโหมดประหยัดข้อมูล หรือแรมน้อยมาก (Android) → เริ่มที่ขั้น 1 เลย */
  var c = navigator.connection, weak = (c && c.saveData) || (navigator.deviceMemory && navigator.deviceMemory <= 2);   /* ไม่ใช้จำนวนแกน CPU เพราะ Safari บน iPhone รายงานไม่ตรง */
  apply(Math.max(saved, weak ? 1 : 0));
  if (!window.requestAnimationFrame) return;

  var bad = 0, timer = 0, busy = false;
  function sample() {
    timer = 0;
    if (level >= 2) return;                       /* ลดสุดแล้ว ไม่ต้องวัดต่อ */
    if (document.hidden) { schedule(4000); return; }
    busy = true;
    var n = 0, t0 = -1, prev = 0, slow = 0, worst = 0;
    function f(t) {
      if (document.hidden) { busy = false; schedule(4000); return; }
      if (t0 < 0) { t0 = prev = t; } else { var d = t - prev; if (d > 34) slow++; if (d > worst) worst = d; prev = t; }
      n++;
      if (t - t0 < 1000) { requestAnimationFrame(f); return; }
      busy = false;
      var fps = (n - 1) * 1000 / (t - t0);
      /* กระตุก = เฟรมเรตต่ำกว่า 40 หรือเฟรมช้าเกิน 30% หรือค้างเกิน 250ms */
      var jank = fps < 40 || slow > (n - 1) * 0.3 || worst > 250;
      if (jank) { bad++; if (bad >= 2) { bad = 0; apply(level + 1); } schedule(jank && level < 2 ? 2500 : 8000); }
      else { bad = 0; schedule(8000); }
    }
    requestAnimationFrame(f);
  }
  function schedule(ms) { if (!timer && !busy) timer = setTimeout(sample, ms); }
  /* เลื่อนจอ/แตะ = ช่วงที่กระตุกแล้วรู้สึกที่สุด → วัดตอนนั้นด้วย (ถ้าไม่ได้วัดอยู่) */
  var kick = function () { if (!busy && level < 2) { clearTimeout(timer); timer = 0; schedule(150); } };
  var lastKick = 0;
  function onAct() { var now = Date.now(); if (now - lastKick > 6000) { lastKick = now; kick(); } }
  window.addEventListener('scroll', onAct, { passive: true, capture: true });
  window.addEventListener('touchstart', onAct, { passive: true, capture: true });
  document.addEventListener('visibilitychange', function () { if (!document.hidden) schedule(1500); });
  var start = function () { schedule(1500); };
  if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
  window.VCHeatSet = apply;   /* ใช้ทดสอบ: VCHeatSet(0|1|2) */
})();
