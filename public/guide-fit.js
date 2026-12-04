// ป้ายข้อความในวงกลมของภาพการ์ด/ปก (svg.gd-scene): ถ้าข้อความยาวกว่าวงกลม → ลดตัวอักษรเล็กน้อย
// หรือขยายวงกลมเป็นแคปซูลความสูงเท่าเดิม และเลื่อนไม่ให้ล้นขอบภาพที่มองเห็น · ไม่แตะไฟล์ภาพ 1,300+ ไฟล์
(function () {
  var NS = 'http://www.w3.org/2000/svg', PAD = 0.22;
  var isLight = function (f) { f = (f || '').toLowerCase(); return f === '#fff' || f === '#ffffff' || f === 'white' || /^#f[0-9a-f]{5}$/.test(f); };
  function fitSvg(svg) {
    if (svg.__fit) return;
    var sr = svg.getBoundingClientRect(); if (!sr.width || !sr.height) return;
    var cr = [].slice.call(svg.querySelectorAll('circle')).filter(function (c) {
      var r = +c.getAttribute('r'); return r >= 5 && r <= 40 && isLight(c.getAttribute('fill')) && !c.getAttribute('opacity');
    }).map(function (c) { return { c: c, r: c.getBoundingClientRect() }; });
    // แคปซูลที่มีอยู่แล้ว (rect มุมมน): ถ้าข้อความกว้างกว่า → ขยาย · ถ้าล้นขอบภาพ → เลื่อนเข้า
    var pills = [].slice.call(svg.querySelectorAll('rect')).filter(function (x) { return +x.getAttribute('rx') >= 4 && +x.getAttribute('height') <= 34 && isLight(x.getAttribute('fill')) && !x.getAttribute('opacity'); })
      .map(function (x) { return { c: x, r: x.getBoundingClientRect() }; });
    var texts = [].slice.call(svg.querySelectorAll('text')).filter(function (t) { return t.textContent.trim(); });
    texts.forEach(function (t) {
      var tr = t.getBoundingClientRect(); if (!tr.width) return;
      var cx = tr.left + tr.width / 2, cy = tr.top + tr.height / 2, best = null, kind = '';
      cr.forEach(function (o) {
        var R = o.r.width / 2, ox = o.r.left + R, oy = o.r.top + o.r.height / 2;
        if (o.c.isConnected && Math.abs(cx - ox) < R * 0.6 && Math.abs(cy - oy) < R * 0.75 && (!best || o.r.width < best.r.width)) { best = o; kind = 'c'; }
      });
      if (!best) pills.forEach(function (o) { if (cx > o.r.left && cx < o.r.right && cy > o.r.top && cy < o.r.bottom && (!best || o.r.width < best.r.width)) { best = o; kind = 'p'; } });
      if (!best) return;
      var D = best.r.width, H = best.r.height, need = tr.width + Math.min(D, H) * PAD, c = best.c;
      var fs = parseFloat(t.getAttribute('font-size')) || 8;
      if (kind === 'c' && need <= D) return;
      if (kind === 'p' && need <= D && best.r.left >= sr.left - 0.5 && best.r.right <= sr.right + 0.5) return;
      var sc = kind === 'c' ? D / (2 * +c.getAttribute('r')) : D / +c.getAttribute('width');
      if (kind === 'c' && need / D <= 1.15) { t.setAttribute('font-size', (fs * (D - D * PAD) / tr.width).toFixed(2)); return; }
      var maxW = sr.width - 6, Wpx = Math.max(D, Math.min(need, maxW));
      if (need > maxW) t.setAttribute('font-size', (fs * (maxW - Math.min(D, H) * PAD) / tr.width).toFixed(2));
      var midPx = best.r.left + D / 2, leftPx = midPx - Wpx / 2, shiftPx = 0;
      if (leftPx < sr.left + 3) shiftPx = sr.left + 3 - leftPx; else if (leftPx + Wpx > sr.right - 3) shiftPx = sr.right - 3 - (leftPx + Wpx);
      var wLoc = Wpx / sc, rect;
      if (kind === 'c') {
        var r = +c.getAttribute('r'), ccx = +c.getAttribute('cx'), ccy = +c.getAttribute('cy');
        rect = document.createElementNS(NS, 'rect');
        rect.setAttribute('x', (ccx - wLoc / 2 + shiftPx / sc).toFixed(2)); rect.setAttribute('y', ccy - r);
        rect.setAttribute('width', wLoc.toFixed(2)); rect.setAttribute('height', 2 * r); rect.setAttribute('rx', r);
        ['fill', 'stroke', 'stroke-width', 'class', 'filter', 'transform'].forEach(function (a) { if (c.getAttribute(a)) rect.setAttribute(a, c.getAttribute(a)); });
        c.parentNode.replaceChild(rect, c);
      } else {
        var x0 = +c.getAttribute('x') || 0, w0 = +c.getAttribute('width');
        c.setAttribute('x', (x0 + w0 / 2 - wLoc / 2 + shiftPx / sc).toFixed(2)); c.setAttribute('width', wLoc.toFixed(2));
      }
      if (shiftPx) {
        // ข้อความ text-anchor=middle อยู่กลางรูปทรง: เลื่อนตาม · ถ้าไม่ใช่ middle ก็เลื่อนเท่ากัน
        t.setAttribute('x', ((+t.getAttribute('x') || 0) + shiftPx / sc).toFixed(2));
      }
    });
    svg.__fit = true;
  }
  var pend = false;
  function run() { pend = false; [].slice.call(document.querySelectorAll('svg.gd-scene')).forEach(fitSvg); }
  function soon() { if (!pend) { pend = true; setTimeout(run, 120); } }
  window.VCFitLabels = { run: run };
  if (document.readyState !== 'loading') soon(); else document.addEventListener('DOMContentLoaded', soon);
  new MutationObserver(soon).observe(document.documentElement, { childList: true, subtree: true });
  addEventListener('resize', soon);
})();
