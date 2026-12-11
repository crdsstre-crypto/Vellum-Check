/* Vellum Legal Calculator — หน้าจอ (อ่านเกณฑ์จาก VCalcRules · คำนวณด้วย VCalcEngine)
   · เส้นทาง: /calc/ = รายการเครื่องมือ · /calc/#severance = หน้าคำนวณ
   · ประวัติและผลที่บันทึก เก็บในเครื่องนี้ (localStorage) ไม่ส่งขึ้นเซิร์ฟเวอร์ */
(function () {
  'use strict';
  var R = window.VCalcRules, E = window.VCalcEngine;
  var app = document.getElementById('cxApp');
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

  /* ---------- หน้าแรก: รายการเครื่องมือ ---------- */
  var curCat = 'all';
  function home() {
    document.title = 'คำนวณสิทธิตามกฎหมาย · Vellum';
    var chips = '<button type="button" class="cx-chip' + (curCat === 'all' ? ' is-on' : '') + '" data-cat="all">ทั้งหมด</button>' +
      R.cats.map(function (c) { return '<button type="button" class="cx-chip' + (curCat === c.id ? ' is-on' : '') + '" data-cat="' + c.id + '">' + svg(CAT_IC[c.id]) + esc(c.name) + '</button>'; }).join('');
    var groups = R.cats.filter(function (c) { return curCat === 'all' || curCat === c.id; }).map(function (c) {
      var list = R.tools.filter(function (t) { return t.cat === c.id; });
      return '<section class="cx-grp"><h2 class="cx-grp-h"><span>' + esc(c.name) + '</span><small>อ้างอิง ' + esc(c.law) + '</small></h2><div class="cx-list">' +
        list.map(function (t) {
          return '<a class="cx-card" href="#' + t.id + '" data-tool="' + t.id + '"><span class="cx-ic">' + svg(ICON[t.id]) + '</span><span class="cx-ct"><b>' + esc(t.name) + '</b><span>' + esc(t.desc) + '</span><em>ตรวจหลักเกณฑ์ล่าสุด ' + thDateISO(t.verified) + '</em></span><span class="cx-go" aria-hidden="true">›</span></a>';
        }).join('') + '</div></section>';
    }).join('');
    app.innerHTML =
      '<section class="cx-hero"><h1>คำนวณสิทธิ<br>ตามกฎหมาย</h1><p>กรอกตัวเลขของคุณ แล้วดูว่าได้เท่าไร คิดมาอย่างไร และมาตราไหนรองรับ</p>' +
      '<ul class="cx-prom"><li>' + svg('<path d="M5 12l4.5 4.5L19 7"/>') + 'แสดงวิธีคิดทีละขั้น</li><li>' + svg('<path d="M5 12l4.5 4.5L19 7"/>') + 'อ้างมาตราและแหล่งทางการ</li><li>' + svg('<path d="M5 12l4.5 4.5L19 7"/>') + 'ฟรี ไม่ต้องเข้าสู่ระบบ</li></ul></section>' +
      '<nav class="cx-chips" aria-label="หมวดกฎหมาย">' + chips + '</nav>' + groups +
      '<p class="cx-soon">เครื่องมือจะเพิ่มทีละเรื่อง เฉพาะเรื่องที่ตรวจสูตรกับแหล่งทางการแล้ว</p>';
    app.querySelectorAll('[data-cat]').forEach(function (b) { b.onclick = function () { curCat = b.dataset.cat; home(); }; });
    window.scrollTo(0, 0);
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
  function fieldHtml(f, inp) {
    var v = inp[f.k] == null ? '' : inp[f.k], id = 'f_' + f.k, h = '';
    var lab = '<label class="cx-lab" for="' + id + '">' + esc(f.label) + (f.opt ? ' <small>ไม่บังคับ</small>' : '') + '</label>';
    var help = f.help ? '<p class="cx-help">' + esc(f.help) + '</p>' : '';
    if (f.type === 'choice') {
      h = '<fieldset class="cx-f cx-f-choice" data-k="' + f.k + '"><legend class="cx-lab">' + esc(f.label) + '</legend>' + help + '<div class="cx-opts">' +
        f.opts.map(function (o) { return '<label class="cx-opt"><input type="radio" name="' + f.k + '" value="' + o[0] + '"' + (v === o[0] ? ' checked' : '') + '><span>' + esc(o[1]) + '</span></label>'; }).join('') + '</div><p class="cx-err" hidden></p></fieldset>';
    } else if (f.type === 'seg') {
      h = '<fieldset class="cx-f" data-k="' + f.k + '"><legend class="cx-lab">' + esc(f.label) + '</legend>' + help + '<div class="cx-seg" role="radiogroup">' +
        f.opts.map(function (o) { return '<label><input type="radio" name="' + f.k + '" value="' + o[0] + '"' + (v === o[0] ? ' checked' : '') + '><span>' + esc(o[1]) + '</span></label>'; }).join('') + '</div><p class="cx-err" hidden></p></fieldset>';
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
      h = '<div class="cx-f" data-k="' + f.k + '">' + lab + help + '<div class="cx-in' + (f.type === 'date' ? ' is-date' : '') + '"><input id="' + id + '" name="' + f.k + '" type="' + type + '"' + mode + ' value="' + esc(v) + '"' + (f.type === 'date' ? ' max="2100-12-31" min="1950-01-01"' : ' placeholder="0"') + '>' + (u ? '<span class="cx-u">' + esc(u) + '</span>' : '') + '</div><p class="cx-err" hidden></p></div>';
    }
    return h;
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
  }
  function markStale() { var r = app.querySelector('.cx-res'); if (r && !r.classList.contains('is-stale')) { r.classList.add('is-stale'); var s = document.createElement('p'); s.className = 'cx-stale'; s.textContent = 'คุณแก้ตัวเลขแล้ว กด "คำนวณ" อีกครั้งเพื่ออัปเดตผล'; r.prepend(s); } }

  function open(id, preset, presetRes) {
    var t = tool(id); if (!t) return home();
    document.title = t.name + ' · คำนวณสิทธิตามกฎหมาย · Vellum';
    var inp = {};
    t.fields.forEach(function (f) { if (f.def != null) inp[f.k] = f.def; });
    if (preset) Object.keys(preset).forEach(function (k) { inp[k] = Array.isArray(preset[k]) ? preset[k].map(function (r) { return { date: r.date, amount: r.amount }; }) : preset[k]; });
    state = { id: id, inp: inp, res: null };
    var cat = R.cats.filter(function (c) { return c.id === t.cat; })[0];
    app.innerHTML =
      '<a class="cx-back" href="#">' + svg('<path d="M14.5 5.5 8 12l6.5 6.5"/>') + 'เครื่องมือทั้งหมด</a>' +
      '<section class="cx-head"><span class="cx-ic big">' + svg(ICON[id]) + '</span><div><small>' + esc(cat.name) + '</small><h1>' + esc(t.name) + '</h1><p>' + esc(t.desc) + '</p></div></section>' +
      '<form class="cx-form" novalidate><div class="cx-form-fields"></div><button type="submit" class="cx-calc">คำนวณ</button><p class="cx-formnote">ข้อมูลที่กรอกอยู่ในเครื่องนี้เท่านั้น</p></form>' +
      '<div class="cx-out"></div>';
    renderForm();
    app.querySelector('.cx-form').addEventListener('submit', function (e) { e.preventDefault(); calc(true); });
    window.scrollTo(0, 0);
    if (presetRes) calc(false);
  }

  function calc(record) {
    var t = tool(state.id), inp = {}, vis = {};
    t.fields.forEach(function (f) { if (fieldVisible(f, state.inp)) { vis[f.k] = 1; if (state.inp[f.k] != null) inp[f.k] = Array.isArray(state.inp[f.k]) ? state.inp[f.k].map(function (r) { return { date: r.date, amount: r.amount }; }) : state.inp[f.k]; } });
    var res = E.run(state.id, inp), out = app.querySelector('.cx-out');
    app.querySelectorAll('.cx-f.is-bad').forEach(function (x) { x.classList.remove('is-bad'); var er = x.querySelector('.cx-err'); if (er) er.hidden = true; });
    if (res.ask) {
      var first = null;
      res.ask.forEach(function (k) {
        var w = app.querySelector('.cx-f[data-k="' + k + '"]'); if (!w) return;
        w.classList.add('is-bad'); var er = w.querySelector('.cx-err'); er.hidden = false;
        var f = t.fields.filter(function (x) { return x.k === k; })[0];
        er.textContent = f.type === 'rows' ? 'ใส่ทั้งวันที่และจำนวนเงินให้ครบทุกงวด หรือลบงวดที่ว่างออก' : (state.id === 'overtime' && k === 'otWorkday') ? 'กรอกจำนวนชั่วโมงอย่างน้อย 1 ช่อง (ล่วงเวลา หรือทำงานวันหยุด)' : f.type === 'date' ? 'เลือกวันที่' : f.type === 'choice' || f.type === 'seg' ? 'เลือกหนึ่งข้อ' : 'กรอกตัวเลขที่มากกว่า 0';
        if (!first) first = w;
      });
      out.innerHTML = '<div class="cx-need">' + svg('<circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5v.01"/>') + '<p><b>ยังขาดข้อมูล ' + res.ask.length + ' ช่อง</b>ระบบไม่เดาตัวเลขแทนคุณ กรอกช่องที่ทำเครื่องหมายไว้ก่อน</p></div>';
      if (first) { first.scrollIntoView({ behavior: 'smooth', block: 'center' }); var inEl = first.querySelector('input,select'); if (inEl && inEl.type !== 'radio') setTimeout(function () { inEl.focus({ preventScroll: true }); }, 350); }
      return;
    }
    if (res.error) { out.innerHTML = '<div class="cx-need is-err">' + svg('<circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5v.01"/>') + '<p><b>ตรวจข้อมูลอีกครั้ง</b>' + esc(res.error) + '</p></div>'; return; }
    state.res = res;
    out.innerHTML = res.blocked ? blockedHtml(res, t) : resultHtml(res, t);
    bindResult(out, res, t);
    if (record) {
      var h = getH().filter(function (x) { return !(x.tool === state.id && JSON.stringify(x.inp) === JSON.stringify(inp)); });
      h.unshift({ id: Date.now().toString(36), tool: state.id, inp: inp, at: Date.now(), amount: res.blocked ? null : res.amount, unit: res.unit, head: res.blocked ? 'คำนวณไม่ได้ตามเงื่อนไขกฎหมาย' : res.headline, saved: false });
      setH(h); state.hid = h[0].id;
      setTimeout(function () { var c = out.querySelector('.cx-res'); if (c) c.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 30);
    }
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
      '<div class="cx-acts"><button type="button" class="cx-act" data-act="copy">' + svg('<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>') + 'คัดลอกผล</button><button type="button" class="cx-act" data-act="save">' + svg('<path d="M6 4h12v16l-6-4-6 4z"/>') + '<span>บันทึก</span></button></div></div>' +
      (r.used && r.used.length ? '<div class="cx-blk"><h3>ข้อมูลที่ใช้คำนวณ</h3><dl class="cx-used">' + r.used.map(function (u) { return '<div><dt>' + esc(u[0]) + '</dt><dd>' + esc(u[1]) + '</dd></div>'; }).join('') + '</dl></div>' : '') +
      '<div class="cx-blk"><h3>สูตรที่ใช้</h3><p class="cx-formula">' + esc(r.formula) + '</p></div>' +
      '<div class="cx-blk"><h3>วิธีคิดทีละขั้น</h3>' + stepsHtml(r.steps) + '</div>' + table +
      (r.notes && r.notes.length ? '<div class="cx-blk"><h3>เงื่อนไขและข้อควรรู้</h3><ul class="cx-notes">' + r.notes.map(function (n) { return '<li>' + esc(n) + '</li>'; }).join('') + '</ul></div>' : '') +
      '<div class="cx-blk"><h3>มาตราที่เกี่ยวข้อง</h3><p class="cx-blkh">แตะเพื่ออ่านสาระของมาตราและเปิดตัวบท</p>' + secHtml(r.sec) + '</div>' +
      '<div class="cx-blk cx-ref"><h3>แหล่งอ้างอิง</h3><ul>' + srcList(r.sec) + '</ul><p class="cx-ver">ตรวจหลักเกณฑ์กับแหล่งทางการล่าสุด ' + thDateISO(t.verified) + '</p></div>' +
      '</section>';
  }
  function blockedHtml(r, t) {
    return '<section class="cx-res is-block" tabindex="-1"><div class="cx-sum"><small>ผลตามเงื่อนไขกฎหมาย</small><p class="cx-blk-t">ยังคำนวณเป็นจำนวนเงินไม่ได้</p><p class="cx-why">' + esc(r.reason) + '</p></div>' +
      '<div class="cx-blk"><h3>มาตราที่เกี่ยวข้อง</h3>' + secHtml(r.sec) + '</div>' +
      '<div class="cx-blk cx-ref"><h3>แหล่งอ้างอิง</h3><ul>' + srcList(r.sec) + '</ul><p class="cx-ver">ตรวจหลักเกณฑ์กับแหล่งทางการล่าสุด ' + thDateISO(t.verified) + '</p></div></section>';
  }
  function plainText(r, t) {
    var L = ['Vellum · ' + t.name, r.headline + ': ' + E.baht(r.amount) + ' ' + r.unit, r.sub, ''];
    if (r.used) { L.push('ข้อมูลที่ใช้'); r.used.forEach(function (u) { L.push('- ' + u[0] + ': ' + u[1]); }); L.push(''); }
    L.push('สูตร: ' + r.formula, '', 'วิธีคิด');
    r.steps.forEach(function (s, i) { L.push((i + 1) + '. ' + s.t + ': ' + s.d.replace(/\n/g, ' / ')); });
    L.push('', 'มาตราที่เกี่ยวข้อง: ' + r.sec.map(function (k) { var s = R.SEC[k]; return s ? (s.no !== '—' ? 'ม.' + s.no + ' ' : '') + s.law : ''; }).join(' · '));
    L.push('ผลคำนวณเบื้องต้น ไม่ใช่คำปรึกษาทางกฎหมาย · ' + location.origin + '/calc/#' + t.id);
    return L.join('\n');
  }
  function bindResult(out, r, t) {
    var save = out.querySelector('[data-act="save"]'), copy = out.querySelector('[data-act="copy"]');
    function paintSave() { var h = getH().filter(function (x) { return x.id === state.hid; })[0]; if (save) { save.classList.toggle('is-on', !!(h && h.saved)); save.querySelector('span').textContent = h && h.saved ? 'บันทึกแล้ว' : 'บันทึก'; } }
    if (copy) copy.onclick = function () {
      var txt = plainText(r, t);
      (navigator.clipboard && navigator.clipboard.writeText ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () { toast('คัดลอกผลแล้ว'); }, function () {
        var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); toast('คัดลอกผลแล้ว'); } catch (e) { toast('คัดลอกไม่สำเร็จ'); } ta.remove();
      });
    };
    if (save) { paintSave(); save.onclick = function () { var h = getH(); h.forEach(function (x) { if (x.id === state.hid) x.saved = !x.saved; }); setH(h); paintSave(); toast(save.classList.contains('is-on') ? 'บันทึกไว้ในประวัติแล้ว' : 'เอาออกจากรายการที่บันทึกแล้ว'); }; }
  }

  /* ---------- ประวัติ ---------- */
  var sheet = document.getElementById('cxSheet');
  function openHist() {
    var h = getH(), b = document.getElementById('cxSheetB');
    if (!h.length) b.innerHTML = '<p class="cx-empty">ยังไม่มีประวัติ<br><small>ผลที่คำนวณจะเก็บไว้ในเครื่องนี้ ' + MAXH + ' รายการล่าสุด</small></p>';
    else {
      var saved = h.filter(function (x) { return x.saved; }), rest = h.filter(function (x) { return !x.saved; });
      var row = function (x) {
        var t = tool(x.tool); if (!t) return '';
        var dt = new Date(x.at);
        return '<li><button type="button" class="cx-hrow" data-open="' + x.id + '"><span class="cx-ic sm">' + svg(ICON[x.tool]) + '</span><span><b>' + esc(t.short) + '</b><small>' + dt.toLocaleDateString('th-TH', { day: 'numeric', month: 'short' }) + ' ' + dt.toLocaleTimeString('th-TH', { hour: '2-digit', minute: '2-digit' }) + (x.saved ? ' · บันทึกไว้' : '') + '</small></span><em>' + (x.amount == null ? 'ไม่เข้าเงื่อนไข' : '฿' + E.baht(x.amount)) + '</em></button><button type="button" class="cx-hdel" data-del="' + x.id + '" aria-label="ลบรายการนี้">×</button></li>';
      };
      b.innerHTML = (saved.length ? '<h3 class="cx-hh">บันทึกไว้</h3><ul class="cx-hl">' + saved.map(row).join('') + '</ul>' : '') +
        (rest.length ? '<h3 class="cx-hh">ล่าสุด</h3><ul class="cx-hl">' + rest.map(row).join('') + '</ul>' : '') +
        '<button type="button" class="cx-hclear">ล้างประวัติที่ไม่ได้บันทึก</button>';
      b.querySelectorAll('[data-open]').forEach(function (x) { x.onclick = function () { var it = getH().filter(function (y) { return y.id === x.dataset.open; })[0]; if (!it) return; closeHist(); history.pushState(null, '', '#' + it.tool); open(it.tool, it.inp, true); state.hid = it.id; var out = app.querySelector('.cx-out'); bindResult(out, state.res, tool(it.tool)); }; });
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
