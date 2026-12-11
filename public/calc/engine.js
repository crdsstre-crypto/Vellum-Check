/* Vellum Legal Calculator — ส่วนคำนวณล้วน (ไม่มี UI)
   · ทุกฟังก์ชันรับข้อมูลที่ผู้ใช้กรอก แล้วคืน { ok, result, steps, notes } หรือ { ok:false, ask:[...] } เมื่อข้อมูลไม่พอ
   · ไม่วินิจฉัยสิทธิแทนผู้ใช้: ถ้าเงื่อนไขทางกฎหมายทำให้ไม่ได้รับสิทธิ จะบอกเหตุผลและมาตรา ไม่สร้างตัวเลข
   · อัตราและเกณฑ์ทั้งหมดอ่านจาก VCalcRules (rules.js) — แก้กฎหมายที่เดียว
   · ใช้ได้ทั้งในเบราว์เซอร์ (window.VCalcEngine) และ Node (module.exports) เพื่อรันชุดทดสอบ */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./rules.js'));
  else root.VCalcEngine = factory(root.VCalcRules);
})(typeof self !== 'undefined' ? self : this, function (R) {
  'use strict';
  var DAY = 86400000;

  /* ---------- ตัวช่วยวันที่ (ใช้ UTC กันปัญหาเวลาออมแสง/เขตเวลา) ---------- */
  function d(s) {
    if (!s || !/^\d{4}-\d{2}-\d{2}$/.test(s)) return null;
    var p = s.split('-').map(Number), t = Date.UTC(p[0], p[1] - 1, p[2]);
    var x = new Date(t);
    return x.getUTCMonth() === p[1] - 1 ? t : null;   // ตัดวันที่ไม่มีจริง เช่น 31 ก.พ.
  }
  function iso(t) { return new Date(t).toISOString().slice(0, 10); }
  function addMonths(t, n) {
    var x = new Date(t), y = x.getUTCFullYear(), m = x.getUTCMonth() + n, day = x.getUTCDate();
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return Date.UTC(y, m, Math.min(day, last));
  }
  function addYears(t, n) { return addMonths(t, 12 * n); }
  function daysBetween(a, b) { return Math.round((b - a) / DAY); }
  var TH_M = ['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.', 'ส.ค.', 'ก.ย.', 'ต.ค.', 'พ.ย.', 'ธ.ค.'];
  function thDate(t) { var x = new Date(t); return x.getUTCDate() + ' ' + TH_M[x.getUTCMonth()] + ' ' + (x.getUTCFullYear() + 543); }

  /* ---------- ตัวช่วยตัวเลข ---------- */
  function num(v) {
    if (v === null || v === undefined || v === '') return NaN;
    var n = Number(String(v).replace(/[, ]/g, ''));
    return isFinite(n) ? n : NaN;
  }
  function r2(n) { return Math.round((n + Number.EPSILON) * 100) / 100; }
  function baht(n) { return r2(n).toLocaleString('th-TH', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function fmt(n, dp) { return Number(n).toLocaleString('th-TH', { minimumFractionDigits: dp || 0, maximumFractionDigits: dp === undefined ? 2 : dp }); }

  function need(list) { return { ok: false, ask: list }; }
  function stop(reason, sec) { return { ok: false, blocked: true, reason: reason, sec: sec || [] }; }

  /* อายุงานแบบ "ทำงานติดต่อกันครบ": นับวันเริ่มงานเป็นวันที่ 1 ถึงวันทำงานวันสุดท้าย */
  function tenure(start, last) {
    var days = daysBetween(start, last) + 1, y = 0;
    while (addYears(start, y + 1) - DAY <= last) y++;
    var m = 0;
    while (addMonths(addYears(start, y), m + 1) - DAY <= last) m++;
    var rest = daysBetween(addMonths(addYears(start, y), m), last) + 1;
    return { days: days, y: y, m: m, d: rest };
  }

  /* ========== 1) ค่าชดเชยเลิกจ้าง (พ.ร.บ.คุ้มครองแรงงาน ม.118, 118/1, 119) ========== */
  function severance(inp) {
    var rule = R.labor.severance, ask = [];
    var wageType = inp.wageType === 'daily' ? 'daily' : 'monthly';
    var wage = num(inp.wage), start = d(inp.start), last = d(inp.last), reason = inp.reason, byLen = inp.tMode === 'length';
    var ys = num(inp.years) || 0, ms = num(inp.months) || 0;
    if (!(wage > 0)) ask.push('wage');
    if (byLen) { if (!(ys > 0 || ms > 0)) ask.push('years'); }
    else { if (!start) ask.push('start'); if (!last) ask.push('last'); }
    if (!reason) ask.push('reason');
    if (ask.length) return need(ask);
    if (!byLen && last < start) return { ok: false, error: 'วันทำงานวันสุดท้ายต้องไม่ก่อนวันเริ่มงาน' };
    if (byLen && (ys < 0 || ms < 0 || ms >= 12 || ys > 70 || ys % 1 || ms % 1)) return { ok: false, error: 'กรอกปีเป็นจำนวนเต็ม และเดือนเป็น 0–11' };

    var block = rule.blocks[reason];
    if (block) return stop(block.why, block.sec);

    var t = byLen ? { y: ys, m: ms, d: 0, days: ys * 365 + ms * 30, approx: true } : tenure(start, last), tier = null;
    for (var i = rule.tiers.length - 1; i >= 0; i--) {
      var tr = rule.tiers[i];
      if (tr.minYears ? t.y >= tr.minYears : t.days >= tr.minDays) { tier = tr; break; }
    }
    var tStr = t.approx ? t.y + ' ปี ' + t.m + ' เดือน (ตามที่กรอก)' : t.y + ' ปี ' + t.m + ' เดือน ' + t.d + ' วัน (รวม ' + fmt(t.days) + ' วัน)';
    if (!tier) {
      return stop('อายุงาน ' + tStr + ' ยังไม่ถึง 120 วัน ซึ่งเป็นเกณฑ์ขั้นต่ำของค่าชดเชยตามมาตรา 118 (1)', ['labor-118']);
    }
    var daily = wageType === 'monthly' ? wage / 30 : wage;
    var amount = daily * tier.days;
    var steps = [
      t.approx ? { t: 'อายุงาน', d: tStr + ' · ถ้าอายุงานใกล้เกณฑ์ขั้นถัดไป (ขาดไม่กี่วัน) ให้กรอกวันเริ่มงานและวันสุดท้ายจริงเพื่อนับให้แม่น' }
        : { t: 'นับอายุงาน', d: 'ตั้งแต่ ' + thDate(start) + ' ถึง ' + thDate(last) + ' นับวันแรกเป็นวันที่ 1 ได้ ' + tStr },
      { t: 'เทียบขั้นอายุงานตามมาตรา 118', d: 'อายุงาน' + tier.label + ' → ได้ค่าชดเชยไม่น้อยกว่าค่าจ้างอัตราสุดท้าย ' + tier.days + ' วัน (อนุมาตรา ' + tier.clause + ')' },
      wageType === 'monthly'
        ? { t: 'แปลงเงินเดือนเป็นค่าจ้างต่อวัน', d: fmt(wage, 2) + ' ÷ 30 = ' + baht(daily) + ' บาท/วัน', f: 'ค่าจ้างต่อวัน = ค่าจ้างรายเดือนอัตราสุดท้าย ÷ 30' }
        : { t: 'ใช้ค่าจ้างรายวันอัตราสุดท้าย', d: baht(daily) + ' บาท/วัน' },
      { t: 'คูณจำนวนวันตามขั้น', d: baht(daily) + ' × ' + tier.days + ' = ' + baht(amount) + ' บาท', f: 'ค่าชดเชย = ค่าจ้างต่อวัน × ' + tier.days }
    ];
    return {
      ok: true, amount: r2(amount), unit: 'บาท', headline: 'ค่าชดเชยขั้นต่ำตามกฎหมาย',
      sub: 'ค่าจ้างอัตราสุดท้าย ' + tier.days + ' วัน · อายุงาน ' + t.y + ' ปี ' + t.m + ' เดือน',
      used: [['ค่าจ้างอัตราสุดท้าย', fmt(wage, 2) + (wageType === 'monthly' ? ' บาท/เดือน' : ' บาท/วัน')]].concat(t.approx ? [['อายุงาน', t.y + ' ปี ' + t.m + ' เดือน']] : [['วันเริ่มงาน', thDate(start)], ['วันทำงานวันสุดท้าย', thDate(last)]]).concat([['เหตุที่สิ้นสุดการจ้าง', rule.reasonLabel[reason]]]),
      formula: 'ค่าชดเชย = ค่าจ้างต่อวัน × จำนวนวันตามขั้นอายุงาน',
      steps: steps, sec: ['labor-118', 'labor-118-1', 'labor-119', 'labor-9'], notes: rule.notes,
      whatif: { tier: tier.days, next: rule.tiers[rule.tiers.indexOf(tier) + 1] || null, tenure: t }
    };
  }

  /* ========== 2) ค่าจ้างแทนการบอกกล่าวล่วงหน้า (ม.17, 17/1) — ลูกจ้างรายเดือน ========== */
  function payDateOnOrAfter(t, payDay) {
    var x = new Date(t), y = x.getUTCFullYear(), m = x.getUTCMonth();
    for (var k = 0; k < 3; k++) {
      var last = new Date(Date.UTC(y, m + k + 1, 0)).getUTCDate();
      var pd = Date.UTC(y, m + k, payDay === 'end' ? last : Math.min(payDay, last));
      if (pd >= t) return pd;
    }
    return null;
  }
  function prevPayDate(pd, payDay) {
    var x = new Date(pd), y = x.getUTCFullYear(), m = x.getUTCMonth() - 1;
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return Date.UTC(y, m, payDay === 'end' ? last : Math.min(payDay, last));
  }
  function notice(inp) {
    var rule = R.labor.notice, ask = [];
    var wage = num(inp.wage), leave = d(inp.leave), payDay = inp.payDay === 'end' ? 'end' : Math.round(num(inp.payDay));
    var gave = inp.gave === 'yes', nDate = gave ? d(inp.noticeDate) : leave;
    if (!(wage > 0)) ask.push('wage');
    if (!leave) ask.push('leave');
    if (payDay !== 'end' && !(payDay >= 1 && payDay <= 31)) ask.push('payDay');
    if (gave && !nDate) ask.push('noticeDate');
    if (!inp.reason) ask.push('reason');
    if (ask.length) return need(ask);
    var block = rule.blocks[inp.reason];
    if (block) return stop(block.why, block.sec);
    if (nDate > leave) return { ok: false, error: 'วันที่บอกกล่าวต้องไม่หลังวันที่ให้ออกจากงาน' };

    var p1 = payDateOnOrAfter(nDate, payDay), eff = payDateOnOrAfter(p1 + DAY, payDay), cap = addMonths(nDate, 3), capped = false;
    if (eff > cap) { eff = cap; capped = true; }
    var steps = [
      { t: 'หากำหนดจ่ายค่าจ้างคราวแรกที่ถึงหรือหลังวันบอกกล่าว', d: (gave ? 'บอกกล่าวเป็นหนังสือวันที่ ' : 'ไม่ได้บอกกล่าว ถือวันที่ให้ออก ') + thDate(nDate) + ' → กำหนดจ่ายคราวแรกคือ ' + thDate(p1) },
      { t: 'วันที่การเลิกจ้างมีผลตามมาตรา 17 วรรคสอง', d: 'มีผลเมื่อถึงกำหนดจ่ายค่าจ้างคราวถัดไป คือ ' + thDate(eff) + (capped ? ' (จำกัดไม่เกิน 3 เดือนนับแต่วันบอกกล่าว)' : '') }
    ];
    if (leave > eff) {
      steps.push({ t: 'เทียบกับวันที่ให้ออกจากงาน', d: 'ให้ออก ' + thDate(leave) + ' ซึ่งเลยวันที่มีผลแล้ว จึงไม่มีค่าจ้างแทนการบอกกล่าวค้างจ่าย' });
      return { ok: true, amount: 0, unit: 'บาท', headline: 'ค่าจ้างแทนการบอกกล่าวล่วงหน้า', sub: 'บอกกล่าวล่วงหน้าครบตามกฎหมายแล้ว', used: [], formula: rule.formula, steps: steps, sec: ['labor-17', 'labor-17-1'], notes: rule.notes };
    }
    /* แบ่งช่วงวันที่ให้ออก → วันที่มีผล ตามงวดค่าจ้าง: งวดเต็มคิดเต็มเดือน งวดไม่เต็มคิดรายวัน (เงินเดือน ÷ 30) */
    var daily = wage / 30, total = 0, rows = [], pe = payDateOnOrAfter(leave, payDay);
    var segStart = leave;
    while (segStart <= eff) {
      var periodEnd = Math.min(pe, eff), periodStart = prevPayDate(pe, payDay) + DAY;
      var full = segStart <= periodStart && periodEnd === pe;
      var days = daysBetween(segStart, periodEnd) + 1, amt = full ? wage : Math.min(wage, daily * days);
      rows.push(thDate(segStart) + ' – ' + thDate(periodEnd) + ': ' + (full ? 'เต็มงวด ' + baht(wage) : days + ' วัน × ' + baht(daily) + ' = ' + baht(amt)) + ' บาท');
      total += amt; segStart = periodEnd + DAY; pe = payDateOnOrAfter(pe + DAY, payDay);
    }
    steps.push({ t: 'นับค่าจ้างที่ควรได้ตั้งแต่วันที่ให้ออกถึงวันที่มีผล', d: rows.join('\n'), f: 'งวดไม่เต็ม: เงินเดือน ÷ 30 × จำนวนวัน' });
    steps.push({ t: 'รวม', d: baht(total) + ' บาท ต้องจ่ายในวันที่ให้ลูกจ้างออกจากงาน (มาตรา 17/1)' });
    return {
      ok: true, amount: r2(total), unit: 'บาท', headline: 'ค่าจ้างแทนการบอกกล่าวล่วงหน้า',
      sub: 'นับถึงวันที่การเลิกจ้างมีผล ' + thDate(eff),
      used: [['เงินเดือนอัตราสุดท้าย', fmt(wage, 2) + ' บาท/เดือน'], ['กำหนดจ่ายค่าจ้าง', payDay === 'end' ? 'ทุกสิ้นเดือน' : 'ทุกวันที่ ' + payDay], ['วันที่ให้ออกจากงาน', thDate(leave)], ['บอกกล่าวล่วงหน้า', gave ? 'เป็นหนังสือ วันที่ ' + thDate(nDate) : 'ไม่ได้บอกกล่าว']],
      formula: rule.formula, steps: steps, sec: ['labor-17', 'labor-17-1', 'labor-9'], notes: rule.notes
    };
  }

  /* ========== 3) ค่าล่วงเวลา และค่าทำงานในวันหยุด (ม.61, 62, 63, 68) ========== */
  function overtime(inp) {
    var rule = R.labor.overtime, ask = [];
    var wt = inp.wageType, wage = num(inp.wage), hrs = num(inp.hoursPerDay);
    var otW = num(inp.otWorkday) || 0, hW = num(inp.holidayHours) || 0, otH = num(inp.otHoliday) || 0;
    if (!wt) ask.push('wageType');
    if (!(wage > 0)) ask.push('wage');
    if (wt !== 'hourly' && !(hrs > 0 && hrs <= 24)) ask.push('hoursPerDay');
    if (hW > 0 && inp.holidayPaid !== 'yes' && inp.holidayPaid !== 'no') ask.push('holidayPaid');
    if (ask.length) return need(ask);
    if (otW < 0 || hW < 0 || otH < 0) return { ok: false, error: 'จำนวนชั่วโมงต้องไม่ติดลบ' };
    if (!(otW + hW + otH > 0)) return need(['otWorkday']);

    var hourly, steps = [];
    if (wt === 'monthly') { hourly = wage / (30 * hrs); steps.push({ t: 'หาค่าจ้างต่อชั่วโมง (มาตรา 68)', d: fmt(wage, 2) + ' ÷ (30 × ' + fmt(hrs) + ') = ' + baht(hourly) + ' บาท/ชม.', f: 'ค่าจ้างต่อชั่วโมง = เงินเดือน ÷ (30 × ชั่วโมงทำงานปกติต่อวัน)' }); }
    else if (wt === 'daily') { hourly = wage / hrs; steps.push({ t: 'หาค่าจ้างต่อชั่วโมง', d: fmt(wage, 2) + ' ÷ ' + fmt(hrs) + ' = ' + baht(hourly) + ' บาท/ชม.', f: 'ค่าจ้างต่อชั่วโมง = ค่าจ้างรายวัน ÷ ชั่วโมงทำงานปกติต่อวัน' }); }
    else { hourly = wage; steps.push({ t: 'ค่าจ้างต่อชั่วโมง', d: baht(hourly) + ' บาท/ชม. ตามที่กรอก' }); }

    var parts = [], total = 0;
    if (otW > 0) { var a = hourly * rule.otWorkday * otW; total += a; parts.push(['ค่าล่วงเวลาวันทำงาน', a]); steps.push({ t: 'ค่าล่วงเวลาในวันทำงาน (มาตรา 61)', d: baht(hourly) + ' × 1.5 × ' + fmt(otW) + ' ชม. = ' + baht(a) + ' บาท', f: 'ไม่น้อยกว่า 1.5 เท่าของค่าจ้างต่อชั่วโมง' }); }
    if (hW > 0) {
      var paid = inp.holidayPaid === 'yes', mul = paid ? rule.holidayPaid : rule.holidayUnpaid, b = hourly * mul * hW; total += b;
      parts.push(['ค่าทำงานในวันหยุด', b]);
      steps.push({ t: 'ค่าทำงานในวันหยุด (มาตรา 62 (' + (paid ? '1' : '2') + '))', d: baht(hourly) + ' × ' + mul + ' × ' + fmt(hW) + ' ชม. = ' + baht(b) + ' บาท', f: paid ? 'ลูกจ้างที่ได้ค่าจ้างวันหยุดอยู่แล้ว: จ่ายเพิ่มอีกไม่น้อยกว่า 1 เท่า' : 'ลูกจ้างที่ไม่ได้ค่าจ้างวันหยุด: จ่ายไม่น้อยกว่า 2 เท่า' });
    }
    if (otH > 0) { var c = hourly * rule.otHoliday * otH; total += c; parts.push(['ค่าล่วงเวลาในวันหยุด', c]); steps.push({ t: 'ค่าล่วงเวลาในวันหยุด (มาตรา 63)', d: baht(hourly) + ' × 3 × ' + fmt(otH) + ' ชม. = ' + baht(c) + ' บาท', f: 'ไม่น้อยกว่า 3 เท่าของค่าจ้างต่อชั่วโมง' }); }
    if (parts.length > 1) steps.push({ t: 'รวมทุกรายการ', d: parts.map(function (p) { return baht(p[1]); }).join(' + ') + ' = ' + baht(total) + ' บาท' });
    return {
      ok: true, amount: r2(total), unit: 'บาท', headline: 'ค่าล่วงเวลาและค่าทำงานวันหยุดขั้นต่ำ',
      sub: 'ค่าจ้างต่อชั่วโมง ' + baht(hourly) + ' บาท', parts: parts.map(function (p) { return [p[0], r2(p[1])]; }),
      used: [['ค่าจ้าง', fmt(wage, 2) + ' บาท/' + ({ monthly: 'เดือน', daily: 'วัน', hourly: 'ชั่วโมง' })[wt]]].concat(wt !== 'hourly' ? [['ชั่วโมงทำงานปกติต่อวัน', fmt(hrs) + ' ชม.']] : []).concat(otW ? [['ล่วงเวลาวันทำงาน', fmt(otW) + ' ชม.']] : []).concat(hW ? [['ทำงานในวันหยุด', fmt(hW) + ' ชม. (' + (inp.holidayPaid === 'yes' ? 'ได้ค่าจ้างวันหยุดอยู่แล้ว' : 'ไม่ได้ค่าจ้างวันหยุด') + ')']] : []).concat(otH ? [['ล่วงเวลาในวันหยุด', fmt(otH) + ' ชม.']] : []),
      formula: 'ค่าจ้างต่อชั่วโมง × อัตราเท่าตามมาตรา × จำนวนชั่วโมง', steps: steps, sec: ['labor-68', 'labor-61', 'labor-62', 'labor-63', 'labor-65'], notes: rule.notes
    };
  }

  /* ========== 4) ภาษีเงินได้บุคคลธรรมดา — เงินเดือน/ค่าจ้าง (ม.40(1), 42 ทวิ, 47, 48 + พ.ร.ฎ. 470) ========== */
  function incomeTax(inp) {
    var rule = R.tax.pit, ask = [];
    var mode = inp.mode === 'net' ? 'net' : 'salary';
    var steps = [], net, used = [];
    if (mode === 'net') {
      net = num(inp.net);
      if (!(net >= 0)) return need(['net']);
      used.push(['เงินได้สุทธิ', baht(net) + ' บาท']);
      steps.push({ t: 'เงินได้สุทธิ', d: baht(net) + ' บาท ตามที่กรอก (หักค่าใช้จ่ายและค่าลดหย่อนแล้ว)' });
    } else {
      var monthly = num(inp.monthly), months = num(inp.months), bonus = num(inp.bonus) || 0, other = num(inp.otherDeduct) || 0;
      if (!(monthly >= 0) || inp.monthly === '' || inp.monthly === undefined) ask.push('monthly');
      if (!(months >= 1 && months <= 12)) ask.push('months');
      if (ask.length) return need(ask);
      if (bonus < 0 || other < 0) return { ok: false, error: 'จำนวนเงินต้องไม่ติดลบ' };
      var gross = monthly * months + bonus;
      var exp = Math.min(gross * rule.expenseRate, rule.expenseCap);
      net = Math.max(0, gross - exp - rule.personal - other);
      used.push(['เงินเดือน', fmt(monthly, 2) + ' บาท × ' + months + ' เดือน'], ['โบนัสและเงินได้จากงานอื่นในปีเดียวกัน', baht(bonus) + ' บาท'], ['ค่าลดหย่อนอื่นที่กรอกเพิ่ม', baht(other) + ' บาท']);
      steps.push({ t: 'รวมเงินได้ทั้งปี', d: fmt(monthly, 2) + ' × ' + months + ' + ' + baht(bonus) + ' = ' + baht(gross) + ' บาท' });
      steps.push({ t: 'หักค่าใช้จ่าย (มาตรา 42 ทวิ)', d: '50% ของ ' + baht(gross) + ' = ' + baht(gross * rule.expenseRate) + (gross * rule.expenseRate > rule.expenseCap ? ' เกินเพดาน จึงหักได้ 100,000.00' : '') + ' → หัก ' + baht(exp) + ' บาท', f: 'หักได้ 50% แต่ไม่เกิน 100,000 บาท' });
      steps.push({ t: 'หักค่าลดหย่อนส่วนตัว (มาตรา 47 (1)(ก))', d: '60,000.00 บาท' + (other ? ' และค่าลดหย่อนอื่นที่กรอก ' + baht(other) + ' บาท' : '') });
      steps.push({ t: 'เงินได้สุทธิ', d: baht(gross) + ' − ' + baht(exp) + ' − 60,000.00' + (other ? ' − ' + baht(other) : '') + ' = ' + baht(net) + ' บาท' + (net === 0 ? ' (ไม่ต่ำกว่า 0)' : '') });
    }
    var tax = 0, rows = [], prev = 0;
    for (var i = 0; i < rule.brackets.length; i++) {
      var b = rule.brackets[i], top = b.upTo === null ? Infinity : b.upTo;
      if (net <= prev) break;
      var slice = Math.min(net, top) - prev, tx = slice * b.rate;
      tax += tx;
      rows.push({ range: fmt(prev) + ' – ' + (top === Infinity ? 'ขึ้นไป' : fmt(top)), rate: b.rate, slice: r2(slice), tax: r2(tx) });
      prev = top;
    }
    steps.push({ t: 'คิดภาษีแบบขั้นบันได (มาตรา 48 (1))', d: rows.map(function (x) { return x.range + ': ' + baht(x.slice) + ' × ' + (x.rate * 100) + '% = ' + baht(x.tax); }).join('\n'), f: '150,000 บาทแรกได้รับยกเว้นตามพระราชกฤษฎีกา (ฉบับที่ 470)' });
    var eff = net > 0 ? tax / net : 0;
    return {
      ok: true, amount: r2(tax), unit: 'บาท/ปี', headline: 'ภาษีเงินได้บุคคลธรรมดาโดยประมาณ',
      sub: 'เงินได้สุทธิ ' + baht(net) + ' บาท · อัตราเฉลี่ย ' + fmt(eff * 100, 2) + '%', table: rows, parts: mode === 'salary' ? [['ภาษีทั้งปี', r2(tax)], ['เฉลี่ยต่อเดือนที่ได้รับเงินเดือน', r2(tax / num(inp.months))]] : null,
      used: used, formula: 'ภาษี = Σ (เงินได้สุทธิในแต่ละขั้น × อัตราของขั้น)', steps: steps, sec: ['rc-40-1', 'rc-42bis', 'rc-47', 'rc-48', 'rd-470'], notes: rule.notes
    };
  }

  /* ========== 5) ดอกเบี้ย: ผิดนัด (ม.224) · ตามสัญญา (ม.654) · ไม่ได้กำหนดอัตรา (ม.7) ========== */
  function interest(inp) {
    var rule = R.civil.interest, ask = [];
    var mode = inp.mode, P = num(inp.principal), s = d(inp.from), e = d(inp.to);
    if (!mode) ask.push('mode');
    if (!(P > 0)) ask.push('principal');
    if (!s) ask.push('from');
    if (!e) ask.push('to');
    if (mode === 'contract' && !(num(inp.rate) >= 0)) ask.push('rate');
    if (ask.length) return need(ask);
    if (e <= s) return { ok: false, error: 'วันสิ้นสุดต้องหลังวันเริ่มคิดดอกเบี้ย' };
    var steps = [], segs = [], notes = rule.notes[mode] || [], sec;
    var change = d(rule.changeDate);
    function seg(a, b, rate, why) { if (b > a) segs.push({ a: a, b: b, rate: rate, why: why }); }
    if (mode === 'default') {
      seg(s, Math.min(e, change), rule.defaultOld, 'ก่อน 11 เม.ย. 2564 (อัตราเดิม 7.5% ต่อปี)');
      seg(Math.max(s, change), e, rule.defaultNew, 'ตั้งแต่ 11 เม.ย. 2564 (มาตรา 7 ร้อยละ 3 + อัตราเพิ่มร้อยละ 2)');
      sec = ['ccc-224', 'ccc-7', 'eda-2564'];
    } else if (mode === 'unspecified') {
      seg(s, Math.min(e, change), rule.legalOld, 'ก่อน 11 เม.ย. 2564 (อัตราเดิม 7.5% ต่อปี)');
      seg(Math.max(s, change), e, rule.legalNew, 'ตั้งแต่ 11 เม.ย. 2564 (มาตรา 7)');
      sec = ['ccc-7', 'eda-2564'];
    } else {
      var rate = num(inp.rate) / 100, lender = inp.lender === 'bank' ? 'bank' : 'person', use = rate;
      if (lender === 'person' && rate > rule.loanCap) {
        use = rule.loanCap;
        steps.push({ t: 'ตรวจเพดานดอกเบี้ยเงินกู้ (มาตรา 654)', d: 'สัญญากำหนด ' + fmt(rate * 100, 2) + '% ต่อปี เกินเพดาน 15% → คำนวณที่ 15% ต่อปีตามที่มาตรา 654 ให้ลดลง' });
      } else if (lender === 'person') {
        steps.push({ t: 'ตรวจเพดานดอกเบี้ยเงินกู้ (มาตรา 654)', d: fmt(rate * 100, 2) + '% ต่อปี ไม่เกินเพดาน 15% ใช้อัตราตามสัญญา' });
      } else {
        steps.push({ t: 'ผู้ให้กู้เป็นสถาบันการเงิน', d: 'เพดานมาตรา 654 ใช้กับการกู้ยืมทั่วไป สถาบันการเงินมีกฎหมายเฉพาะ ระบบจึงคำนวณตามอัตราที่กรอก' });
      }
      seg(s, e, use, 'ตามสัญญา');
      sec = ['ccc-654', 'ccc-224'];
    }
    var total = 0, rows = [];
    segs.forEach(function (g) {
      var days = daysBetween(g.a, g.b), amt = P * g.rate * days / 365;
      total += amt;
      rows.push(thDate(g.a) + ' – ' + thDate(g.b) + ' (' + fmt(days) + ' วัน) × ' + fmt(g.rate * 100, 2) + '%: ' + baht(P) + ' × ' + g.rate + ' × ' + days + ' ÷ 365 = ' + baht(amt) + ' บาท · ' + g.why);
    });
    steps.unshift({ t: 'นับจำนวนวัน', d: 'ตั้งแต่ ' + thDate(s) + ' ถึง ' + thDate(e) + ' = ' + fmt(daysBetween(s, e)) + ' วัน' + (segs.length > 1 ? ' แบ่งเป็น 2 ช่วงเพราะอัตราตามกฎหมายเปลี่ยนวันที่ 11 เม.ย. 2564' : '') });
    steps.push({ t: 'คิดดอกเบี้ยแบบธรรมดา (ไม่ทบต้น)', d: rows.join('\n'), f: 'ดอกเบี้ย = เงินต้น × อัตราต่อปี × จำนวนวัน ÷ 365' });
    if (segs.length > 1) steps.push({ t: 'รวม', d: baht(total) + ' บาท' });
    return {
      ok: true, amount: r2(total), unit: 'บาท', headline: ({ default: 'ดอกเบี้ยผิดนัด', unspecified: 'ดอกเบี้ยตามกฎหมาย (ไม่ได้กำหนดอัตรา)', contract: 'ดอกเบี้ยตามสัญญา' })[mode],
      sub: 'เงินต้น ' + baht(P) + ' บาท · รวมเงินต้นและดอกเบี้ย ' + baht(P + total) + ' บาท',
      used: [['ประเภท', rule.modeLabel[mode]], ['เงินต้น', baht(P) + ' บาท'], ['เริ่มคิด', thDate(s)], ['ถึงวันที่', thDate(e)]].concat(mode === 'contract' ? [['อัตราตามสัญญา', fmt(num(inp.rate), 2) + '% ต่อปี'], ['ผู้ให้กู้', inp.lender === 'bank' ? 'สถาบันการเงิน' : 'บุคคลทั่วไป']] : []),
      formula: 'ดอกเบี้ย = เงินต้น × อัตราต่อปี × จำนวนวัน ÷ 365', steps: steps, sec: sec, notes: notes
    };
  }


  /* ========== 6) ภาษีหัก ณ ที่จ่าย (ประมวลรัษฎากร ม.3 เตรส, 50 + คำสั่งกรมสรรพากร ท.ป.4/2528) ========== */
  function withholding(inp) {
    var rule = R.tax.wht, ask = [];
    var kind = inp.kind, payer = inp.payer, payee = inp.payee, amt = num(inp.amount), pd = d(inp.payDate);
    if (!kind) ask.push('kind');
    if (!payer) ask.push('payer');
    if (!payee) ask.push('payee');
    if (!(amt > 0)) ask.push('amount');
    if (!pd) ask.push('payDate');
    if (payer === 'company' && kind && kind !== 'transport' && inp.ewht !== 'yes' && inp.ewht !== 'no') ask.push('ewht');
    if (ask.length) return need(ask);
    if (payer === 'person') return stop(rule.personBlock, ['wht-tp4']);
    if (payee === 'foundation') return stop(rule.foundationBlock, ['wht-tp4']);
    var k = rule.kinds[kind];
    if (amt < rule.minPerContract) return stop('ยอดตามสัญญา ' + baht(amt) + ' บาท ต่ำกว่า 1,000 บาท คำสั่ง ท.ป.4/2528 ข้อ 12/7 ให้หักเฉพาะการจ่ายตามสัญญาที่มีจำนวนตั้งแต่ 1,000 บาทขึ้นไป (ถ้าแบ่งจ่ายเป็นงวดย่อย ให้ดูยอดรวมทั้งสัญญา)', ['wht-tp4']);
    var inWin = pd >= d(rule.eFrom) && pd <= d(rule.eTo), useE = inp.ewht === 'yes' && inWin && k.eRate !== null;
    var rate = useE ? k.eRate : k.rate, tax = amt * rate;
    var steps = [
      { t: 'ระบุประเภทเงินได้และข้อของคำสั่ง', d: k.label + ' → คำสั่ง ท.ป.4/2528 ข้อ ' + k.clause + ' อัตราปกติร้อยละ ' + fmt(k.rate * 100, 1) },
      useE ? { t: 'อัตราลดเมื่อนำส่งผ่านระบบ e-Withholding Tax', d: 'จ่ายวันที่ ' + thDate(pd) + ' อยู่ในช่วง 1 ม.ค. 2566 – 31 ธ.ค. 2570 และนำส่งตามวิธีในมาตรา 3 ปัณรส → ใช้อัตราร้อยละ 1.0' }
           : (inp.ewht === 'yes' && !inWin && k.eRate !== null ? { t: 'ตรวจช่วงอัตราลด', d: 'วันที่จ่ายอยู่นอกช่วง 1 ม.ค. 2566 – 31 ธ.ค. 2570 จึงใช้อัตราปกติ' } : null),
      { t: 'คำนวณภาษีที่ต้องหัก', d: baht(amt) + ' × ' + fmt(rate * 100, 1) + '% = ' + baht(tax) + ' บาท', f: 'ภาษีหัก ณ ที่จ่าย = เงินได้ (ไม่รวม VAT) × อัตรา' },
      { t: 'ยอดที่ผู้รับได้รับจริง', d: baht(amt) + ' − ' + baht(tax) + ' = ' + baht(amt - tax) + ' บาท (ภาษีที่ถูกหักนำไปเครดิตตอนยื่นแบบประจำปีได้)' }
    ].filter(Boolean);
    return {
      ok: true, amount: r2(tax), unit: 'บาท', headline: 'ภาษีที่ต้องหัก ณ ที่จ่าย',
      sub: 'อัตราร้อยละ ' + fmt(rate * 100, 1) + ' · ผู้รับได้รับสุทธิ ' + baht(amt - tax) + ' บาท', parts: [['เงินได้ก่อนหัก', r2(amt)], ['ภาษีหัก ณ ที่จ่าย', r2(tax)], ['ผู้รับได้รับสุทธิ', r2(amt - tax)]],
      used: [['ประเภทเงินได้', k.label], ['ผู้จ่าย', 'บริษัท / นิติบุคคล'], ['ผู้รับ', payee === 'company' ? 'บริษัท / ห้างหุ้นส่วนนิติบุคคล' : 'บุคคลธรรมดา'], ['จำนวนเงิน (ไม่รวม VAT)', baht(amt) + ' บาท'], ['วันที่จ่าย', thDate(pd)]].concat(kind !== 'transport' ? [['นำส่งผ่าน e-Withholding Tax', inp.ewht === 'yes' ? 'ใช่' : 'ไม่ใช่']] : []),
      formula: 'ภาษีหัก ณ ที่จ่าย = เงินได้ × อัตราตามประเภท', steps: steps, sec: ['wht-tp4', 'rc-50', 'rc-3pancharas'], notes: rule.notes
    };
  }

  /* ========== 7) ยอดหนี้และการตัดชำระ (ป.พ.พ. ม.329, 654, 655, 224, 7) ========== */
  function debt(inp) {
    var rule = R.civil.debt, I = R.civil.interest, ask = [];
    var P = num(inp.principal), s = d(inp.from), asOf = d(inp.asOf), mode = inp.mode, costs = num(inp.costs) || 0;
    if (!mode) ask.push('mode');
    if (!(P > 0)) ask.push('principal');
    if (!s) ask.push('from');
    if (!asOf) ask.push('asOf');
    if (mode === 'contract' && !(num(inp.rate) >= 0)) ask.push('rate');
    var pays = (inp.payments || []).map(function (x) { return { t: d(x.date), a: num(x.amount) }; }).filter(function (x) { return x.t || x.a > 0; });
    var badRow = pays.some(function (x) { return !x.t || !(x.a > 0); });
    if (badRow) ask.push('payments');
    if (ask.length) return need(ask);
    if (asOf <= s) return { ok: false, error: 'วันที่ดูยอดต้องหลังวันเริ่มคิดดอกเบี้ย' };
    if (pays.some(function (x) { return x.t < s || x.t > asOf; })) return { ok: false, error: 'วันที่ชำระแต่ละงวดต้องอยู่ระหว่างวันเริ่มคิดดอกเบี้ยกับวันที่ดูยอด' };
    pays.sort(function (a, b) { return a.t - b.t; });
    var change = d(I.changeDate), capNote = null, cRate = num(inp.rate) / 100;
    if (mode === 'contract' && inp.lender !== 'bank' && cRate > I.loanCap) { capNote = 'สัญญากำหนด ' + fmt(cRate * 100, 2) + '% ต่อปี เกินเพดานร้อยละ 15 ตามมาตรา 654 จึงคำนวณที่ 15% ต่อปี'; cRate = I.loanCap; }
    function rateAt(t) { return mode === 'contract' ? cRate : mode === 'default' ? (t < change ? I.defaultOld : I.defaultNew) : (t < change ? I.legalOld : I.legalNew); }
    function accrue(a, b, prin) {
      var tot = 0;
      if (mode !== 'contract' && a < change && b > change) return accrue(a, change, prin) + accrue(change, b, prin);
      tot = prin * rateAt(a) * daysBetween(a, b) / 365;
      return tot;
    }
    var prin = P, intDue = 0, costDue = costs, last = s, rows = [], paidCost = 0, paidInt = 0, paidPrin = 0, over = 0;
    pays.forEach(function (p, i) {
      var acc = accrue(last, p.t, prin); intDue += acc; last = p.t;
      var a = p.a, toC = Math.min(a, costDue); costDue -= toC; a -= toC;
      var toI = Math.min(a, intDue); intDue -= toI; a -= toI;
      var toP = Math.min(a, prin); prin -= toP; a -= toP; over += a;
      paidCost += toC; paidInt += toI; paidPrin += toP;
      rows.push('งวด ' + (i + 1) + ' (' + thDate(p.t) + ') ชำระ ' + baht(p.a) + ': ดอกเบี้ยเกิดเพิ่ม ' + baht(acc) + (toC ? ' · ตัดค่าฤชาธรรมเนียม ' + baht(toC) : '') + ' · ตัดดอกเบี้ย ' + baht(toI) + ' · ตัดเงินต้น ' + baht(toP) + ' → เงินต้นคงเหลือ ' + baht(prin) + (intDue > 0.005 ? ' · ดอกเบี้ยค้าง ' + baht(intDue) : '') + (a > 0.005 ? ' · ชำระเกิน ' + baht(a) : ''));
    });
    var accEnd = accrue(last, asOf, prin); intDue += accEnd;
    var total = prin + intDue + costDue;
    var steps = [];
    if (capNote) steps.push({ t: 'ตรวจเพดานดอกเบี้ยเงินกู้ (มาตรา 654)', d: capNote });
    steps.push({ t: 'หลักการตัดชำระ (มาตรา 329)', d: 'เงินที่ชำระแต่ละครั้งที่ไม่พอปลดหนี้ทั้งหมด ให้ตัดค่าฤชาธรรมเนียมก่อน แล้วจึงดอกเบี้ย และสุดท้ายจึงเงินต้น · ดอกเบี้ยคิดจากเงินต้นคงเหลือแบบไม่ทบต้น', f: 'ดอกเบี้ยแต่ละช่วง = เงินต้นคงเหลือ × อัตราต่อปี × จำนวนวัน ÷ 365' });
    if (rows.length) steps.push({ t: 'ไล่ตัดชำระทีละงวด', d: rows.join('\n') });
    steps.push({ t: 'คิดดอกเบี้ยช่วงสุดท้ายถึงวันที่ดูยอด', d: thDate(last) + ' – ' + thDate(asOf) + ' (' + fmt(daysBetween(last, asOf)) + ' วัน) บนเงินต้น ' + baht(prin) + ' = ' + baht(accEnd) + ' บาท' });
    steps.push({ t: 'ยอดคงค้าง ณ ' + thDate(asOf), d: 'เงินต้น ' + baht(prin) + ' + ดอกเบี้ยค้าง ' + baht(intDue) + (costDue > 0.005 ? ' + ค่าฤชาธรรมเนียมค้าง ' + baht(costDue) : '') + ' = ' + baht(total) + ' บาท' });
    return {
      ok: true, amount: r2(total), unit: 'บาท', headline: 'ยอดหนี้คงค้าง ณ ' + thDate(asOf),
      sub: 'ชำระมาแล้ว ' + pays.length + ' งวด รวม ' + baht(paidCost + paidInt + paidPrin + over) + ' บาท',
      parts: [['เงินต้นคงเหลือ', r2(prin)], ['ดอกเบี้ยค้าง', r2(intDue)]].concat(costDue > 0.005 ? [['ค่าฤชาธรรมเนียมค้าง', r2(costDue)]] : []).concat(over > 0.005 ? [['ชำระเกินกว่าหนี้', r2(over)]] : []),
      used: [['เงินต้นเริ่มต้น', baht(P) + ' บาท'], ['อัตราดอกเบี้ย', mode === 'contract' ? fmt(num(inp.rate), 2) + '% ต่อปี ตามสัญญา' : I.modeLabel[mode]], ['เริ่มคิดดอกเบี้ย', thDate(s)], ['ดูยอด ณ วันที่', thDate(asOf)], ['จำนวนงวดที่ชำระ', pays.length + ' งวด']].concat(costs ? [['ค่าฤชาธรรมเนียม/ค่าใช้จ่าย', baht(costs) + ' บาท']] : []),
      formula: 'ยอดคงค้าง = เงินต้นคงเหลือ + ดอกเบี้ยค้าง (+ ค่าฤชาธรรมเนียมค้าง)', steps: steps, sec: ['ccc-329', 'ccc-655'].concat(mode === 'contract' ? ['ccc-654'] : mode === 'default' ? ['ccc-224', 'ccc-7'] : ['ccc-7']), notes: rule.notes
    };
  }

  /* ========== 8) ค่าขึ้นศาล (ป.วิ.พ. ตาราง 1, ม.189, 190 จัตวา · ศาลแรงงาน ม.27 · คดีผู้บริโภค ม.18) ========== */
  function courtFee(inp) {
    var rule = R.court.fee, ask = [];
    var court = inp.court, kind = inp.kind, A = num(inp.claim);
    if (!court) ask.push('court');
    if (court === 'civil' && !kind) ask.push('kind');
    if (court === 'civil' && kind !== 'nonmoney' && !(A > 0)) ask.push('claim');
    if (ask.length) return need(ask);
    if (court === 'labor') return stop(rule.laborBlock, ['lcp-27']);
    if (court === 'consumer') return stop(rule.consumerBlock, ['cca-18']);
    if (kind === 'nonmoney') return { ok: true, amount: 200, unit: 'บาท', headline: 'ค่าขึ้นศาลชั้นต้น', sub: 'คดีไม่มีทุนทรัพย์ เรื่องละ 200 บาท', used: [['ประเภทคำขอ', rule.kindLabel.nonmoney]], formula: 'คดีไม่มีทุนทรัพย์ = 200 บาทต่อเรื่อง', steps: [{ t: 'ใช้ตาราง 1 (2) (ก)', d: 'คดีที่มีคำขอซึ่งไม่อาจคำนวณเป็นราคาเงินได้ รวมทั้งคดีไม่มีข้อพิพาท เสียเรื่องละ 200 บาท' }], sec: ['cpc-t1'], notes: rule.notes };
    var k = rule.kinds[kind], base = Math.min(A, 50e6), over = Math.max(0, A - 50e6);
    var f1 = Math.min(base * k.rate, k.cap), f2 = over * 0.001, fee = Math.floor(f1 + f2 + 1e-9);
    var steps = [
      { t: 'ส่วนไม่เกิน 50 ล้านบาท (ตาราง 1 (1) ' + k.clause + ')', d: baht(base) + ' × ' + fmt(k.rate * 100, 1) + '% = ' + baht(base * k.rate) + (base * k.rate > k.cap ? ' เกินเพดาน จึงคิด ' + baht(k.cap) : ''), f: 'ร้อยละ ' + fmt(k.rate * 100, 1) + ' แต่ไม่เกิน ' + fmt(k.cap) + ' บาท' }
    ];
    if (over > 0) steps.push({ t: 'ส่วนที่เกิน 50 ล้านบาท', d: baht(over) + ' × 0.1% = ' + baht(f2), f: 'ร้อยละ 0.1 ไม่มีเพดาน' });
    steps.push({ t: 'รวมและปัดเศษ', d: baht(f1 + f2) + ' → ตัดเศษสตางค์ทิ้งตามหมายเหตุท้ายตาราง 1 = ' + baht(fee) + ' บาท' });
    var small = kind === 'money' && A <= rule.smallClaim, final = small ? Math.min(fee, rule.smallCap) : fee;
    if (small) steps.push({ t: 'คดีมโนสาเร่ (มาตรา 189 และ 190 จัตวา)', d: 'ทุนทรัพย์ไม่เกิน 300,000 บาท จึงเป็นคดีมโนสาเร่ ค่าขึ้นศาลชั้นต้นรวมแล้วไม่เกิน 1,000 บาท → ' + baht(final) + ' บาท' });
    return {
      ok: true, amount: final, unit: 'บาท', headline: 'ค่าขึ้นศาลชั้นต้นโดยประมาณ',
      sub: (small ? 'คดีมโนสาเร่ · ' : '') + 'ทุนทรัพย์ ' + baht(A) + ' บาท',
      used: [['ศาล', 'ศาลยุติธรรม (คดีแพ่ง)'], ['ประเภทคำฟ้อง', rule.kindLabel[kind]], ['ทุนทรัพย์', baht(A) + ' บาท']],
      formula: 'ค่าขึ้นศาล = ส่วนไม่เกิน 50 ล้าน × อัตรา (มีเพดาน) + ส่วนเกิน 50 ล้าน × 0.1%', steps: steps, sec: ['cpc-t1'].concat(small ? ['cpc-189', 'cpc-190q'] : []), notes: rule.notes
    };
  }

  return {
    run: function (id, inp) {
      var f = { severance: severance, notice: notice, overtime: overtime, incomeTax: incomeTax, interest: interest, withholding: withholding, debt: debt, courtFee: courtFee }[id];
      if (!f) return { ok: false, error: 'ไม่พบเครื่องมือนี้' };
      try { return f(inp || {}); } catch (e) { return { ok: false, error: 'คำนวณไม่สำเร็จ: ข้อมูลบางช่องไม่ถูกต้อง' }; }
    },
    _t: { tenure: tenure, d: d, iso: iso, payDateOnOrAfter: payDateOnOrAfter },
    baht: baht, thDate: thDate
  };
});
