/* Vellum Legal Calculator — ภาพประกอบ "วิธีกรอก" (วาดด้วย SVG เอง ไม่ใช้ AI)
   ใช้ฟอนต์ของหน้าเว็บ (inline SVG) · ขนาดภาพ 320×150 */
(function (root) {
  var K = '#1a1430', P = '#fff3d6', O = '#ff9b4a', O2 = '#ffb067', G = '#6fd3b0', R = '#f0565e', B = '#9cc8ff', N = '#3a4a8a', T = '#e9edf8', M = '#9aa6c8';
  // สติกเกอร์ประกอบ + ขอบสติกเกอร์ (ขาวหนา + เส้นหมึก) ให้ทุกกล่องที่มีขอบขาว
  function st(n, x, y, w, r) { return '<image href="/calc/stk/' + n + '.svg?v=2" x="' + x + '" y="' + y + '" width="' + w + '" height="' + w + '"' + (r ? ' transform="rotate(' + r + ' ' + (x + w / 2) + ' ' + (y + w / 2) + ')"' : '') + '/>'; }
  function ink(body) {
    return body.replace(/<(rect|circle)([^>]*?) stroke="#fff" stroke-width="[\d.]+"([^>]*)\/>/g, function (m, tg, a, b) {
      return '<' + tg + a + ' stroke="#fff" stroke-width="4.5"' + b + '/><' + tg + a.replace(/fill="[^"]*"/, 'fill="none"') + ' stroke="' + K + '" stroke-width="1.3"' + b.replace(/fill="[^"]*"/, '') + '/>';
    });
  }
  function svg(body, h) { body = ink(body); return '<svg viewBox="0 0 320 ' + (h || 150) + '" xmlns="http://www.w3.org/2000/svg" role="img" font-family="inherit" stroke-linejoin="round" stroke-linecap="round">' + body + '</svg>'; }
  function tx(x, y, s, o) { o = o || {}; return '<text x="' + x + '" y="' + y + '" font-size="' + (o.fs || 11) + '" font-weight="' + (o.fw || 500) + '" fill="' + (o.c || K) + '"' + (o.a ? ' text-anchor="' + o.a + '"' : '') + '>' + s + '</text>'; }
  function paper(x, y, w, h, r) { return '<rect x="' + (x + 3) + '" y="' + (y + 4) + '" width="' + w + '" height="' + h + '" rx="' + (r || 8) + '" fill="#0a1030" opacity=".5"/><rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r || 8) + '" fill="' + P + '" stroke="#fff" stroke-width="3"/><rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r || 8) + '" fill="none" stroke="' + K + '" stroke-width="1.4"/>'; }
  function hl(x, y, w, h, c) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="4" fill="' + (c || O) + '" opacity=".28"/><rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="4" fill="none" stroke="' + (c || O) + '" stroke-width="1.6"/>'; }
  function strike(x1, y, x2) { return '<path d="M' + x1 + ' ' + y + 'H' + x2 + '" stroke="' + R + '" stroke-width="1.8"/>'; }
  function tag(x, y, s, c, fg) { var w = s.length * 6.4 + 14; return '<rect x="' + x + '" y="' + (y - 12) + '" width="' + w + '" height="18" rx="9" fill="' + (c || O) + '" stroke="#fff" stroke-width="2"/>' + tx(x + w / 2, y + 1, s, { fs: 10, fw: 700, c: fg || K, a: 'middle' }); }
  function arrow(x1, y1, x2, y2, c) { return '<path d="M' + x1 + ' ' + y1 + 'L' + x2 + ' ' + y2 + '" stroke="' + (c || O2) + '" stroke-width="2" fill="none"/><circle cx="' + x2 + '" cy="' + y2 + '" r="3" fill="' + (c || O2) + '"/>'; }

  var pics = {
    // สลิปเงินเดือน: ใช้เฉพาะเงินเดือนประจำ
    payslip: svg(paper(16, 12, 178, 126) + st('severance', 168, -2, 36, 12) +
      tx(28, 33, 'สลิปเงินเดือน', { fs: 12, fw: 700 }) + '<path d="M28 41H182" stroke="' + K + '" stroke-opacity=".25"/>' +
      hl(23, 49, 166, 20) + tx(30, 63, 'เงินเดือน') + tx(182, 63, '18,000', { fw: 700, a: 'end' }) +
      tx(30, 87, 'ค่าล่วงเวลา (OT)', { c: '#6b6480' }) + tx(182, 87, '2,500', { c: '#6b6480', a: 'end' }) + strike(28, 83, 184) +
      tx(30, 107, 'โบนัส', { c: '#6b6480' }) + tx(182, 107, '5,000', { c: '#6b6480', a: 'end' }) + strike(28, 103, 184) +
      tx(30, 127, 'หักภาษี/ประกันสังคม', { c: '#6b6480', fs: 10 }) + tx(182, 127, '−950', { c: '#6b6480', a: 'end', fs: 10 }) + strike(28, 123, 184) +
      arrow(194, 59, 222, 50) + tag(214, 47, 'ใส่ 18,000') + tx(214, 74, 'ยอดก่อนหักใด ๆ', { c: T, fs: 11 }) +
      tx(214, 100, 'ขีดฆ่า = ไม่ต้องรวม', { c: '#ff9a9a', fs: 11 }) + tx(214, 116, 'OT โบนัส เงินที่', { c: M, fs: 10.5 }) + tx(214, 130, 'ไม่ได้ทุกเดือน', { c: M, fs: 10.5 })),

    // เส้นเวลาอายุงาน
    timeline: svg(st('o-contract', 152, 0, 30, -8) + '<path d="M24 80H296" stroke="' + N + '" stroke-width="10" stroke-linecap="round"/>' +
      '<path d="M64 80H256" stroke="' + G + '" stroke-width="10"/>' +
      '<circle cx="64" cy="80" r="9" fill="' + P + '" stroke="' + K + '" stroke-width="2"/><circle cx="256" cy="80" r="9" fill="' + P + '" stroke="' + K + '" stroke-width="2"/>' +
      tag(30, 44, 'วันเริ่มทำงาน', B) + tx(64, 112, '1 มี.ค. 2564', { c: T, fs: 11, a: 'middle', fw: 600 }) + tx(64, 128, 'รวมช่วงทดลองงาน', { c: M, fs: 10, a: 'middle' }) +
      tag(206, 44, 'วันสุดท้าย', O) + tx(256, 112, '15 พ.ค. 2568', { c: T, fs: 11, a: 'middle', fw: 600 }) + tx(256, 128, 'วันสุดท้ายที่เป็นลูกจ้าง', { c: M, fs: 10, a: 'middle' }) +
      tx(160, 64, 'อายุงาน 4 ปี 2 เดือน 15 วัน', { c: T, fs: 10.5, fw: 700, a: 'middle' }) +
      tx(160, 100, 'วันลา วันหยุด ระหว่างนี้นับรวมหมด', { c: M, fs: 10, a: 'middle' })),

    // บอกกล่าวล่วงหน้า: รอบจ่ายเงินเดือน
    notice: svg(st('notice', 288, 0, 30, 8) + '<path d="M18 86H302" stroke="' + N + '" stroke-width="4" stroke-linecap="round"/>' +
      [40, 120, 200, 280].map(function (x, i) { return '<path d="M' + x + ' 74V98" stroke="' + M + '" stroke-width="2"/>' + tx(x, 114, ['31 ม.ค.', '28 ก.พ.', '31 มี.ค.', '30 เม.ย.'][i], { c: M, fs: 10, a: 'middle' }); }).join('') +
      tx(160, 132, 'ขีดตั้ง = วันจ่ายเงินเดือน (เช่น ทุกสิ้นเดือน)', { c: M, fs: 10, a: 'middle' }) +
      '<circle cx="86" cy="86" r="7" fill="' + B + '" stroke="#fff" stroke-width="2"/>' + tag(30, 50, 'รับหนังสือ 15 ก.พ.', B) + arrow(86, 56, 86, 79, B) +
      '<path d="M86 86H200" stroke="' + G + '" stroke-width="6"/>' + tx(143, 78, 'ได้ค่าจ้างช่วงนี้', { c: G, fs: 10, fw: 700, a: 'middle' }) +
      '<circle cx="200" cy="86" r="7" fill="' + O + '" stroke="#fff" stroke-width="2"/>' + tag(186, 50, 'มีผล 31 มี.ค.', O) + arrow(200, 56, 200, 79)),

    // ชั่วโมงทำงานในหนึ่งวัน
    hours: svg(st('overtime', 280, 28, 34, 8) + tx(16, 28, 'วันทำงานปกติ', { c: T, fs: 11.5, fw: 600 }) +
      '<rect x="16" y="38" width="160" height="26" rx="6" fill="' + B + '" stroke="#fff" stroke-width="2"/>' + tx(96, 56, 'ทำงาน 8 ชม. (ไม่นับพัก)', { fs: 10.5, fw: 700, a: 'middle' }) +
      '<rect x="180" y="38" width="20" height="26" rx="4" fill="' + M + '" opacity=".45"/>' + tx(190, 76, 'พัก', { c: M, fs: 9.5, a: 'middle' }) +
      '<rect x="204" y="38" width="66" height="26" rx="6" fill="' + O + '" stroke="#fff" stroke-width="2"/>' + tx(237, 56, 'OT 3 ชม.', { fs: 10.5, fw: 700, a: 'middle' }) +
      tx(16, 76, '08:00', { c: M, fs: 9.5 }) + tx(270, 76, '20:00', { c: M, fs: 9.5, a: 'end' }) +
      tx(16, 104, 'วันหยุด', { c: T, fs: 11.5, fw: 600 }) +
      '<rect x="16" y="112" width="160" height="26" rx="6" fill="' + G + '" stroke="#fff" stroke-width="2"/>' + tx(96, 130, 'ทำงานวันหยุด 8 ชม.', { fs: 10.5, fw: 700, a: 'middle' }) +
      '<rect x="180" y="112" width="44" height="26" rx="6" fill="' + R + '" stroke="#fff" stroke-width="2"/>' + tx(202, 130, 'OT 2', { fs: 10.5, fw: 700, c: '#fff', a: 'middle' }) +
      tx(232, 122, 'เกินเวลาปกติ', { c: M, fs: 9.5 }) + tx(232, 135, 'ในวันหยุด', { c: M, fs: 9.5 }), 150),

    // ใบแจ้งหนี้: ใช้ยอดก่อน VAT
    invoice: svg(paper(16, 12, 178, 126) + st('withholding', 168, -2, 36, 12) +
      tx(28, 33, 'ใบแจ้งหนี้', { fs: 12, fw: 700 }) + '<path d="M28 41H182" stroke="' + K + '" stroke-opacity=".25"/>' +
      tx(30, 62, 'ค่าออกแบบเว็บไซต์', { c: '#6b6480', fs: 10.5 }) +
      hl(23, 72, 166, 20) + tx(30, 86, 'รวมก่อน VAT') + tx(182, 86, '10,000', { fw: 700, a: 'end' }) +
      tx(30, 108, 'VAT 7%', { c: '#6b6480' }) + tx(182, 108, '700', { c: '#6b6480', a: 'end' }) +
      tx(30, 128, 'รวมทั้งสิ้น', { c: '#6b6480' }) + tx(182, 128, '10,700', { c: '#6b6480', a: 'end' }) + strike(28, 124, 184) +
      arrow(194, 82, 222, 66) + tag(214, 63, 'ใส่ 10,000') + tx(214, 92, 'ยอดก่อนบวก VAT', { c: T, fs: 11 }) + tx(214, 110, 'ไม่ใช่ยอดรวมทั้งสิ้น', { c: '#ff9a9a', fs: 10.5 })),

    // สัญญากู้: เงินต้นและอัตรา
    loan: svg(paper(16, 12, 190, 126) + st('o-sign', 180, -2, 36, 12) +
      tx(28, 33, 'สัญญากู้ยืมเงิน', { fs: 12, fw: 700 }) + '<path d="M28 41H194" stroke="' + K + '" stroke-opacity=".25"/>' +
      tx(30, 62, 'ผู้ยืมได้รับเงินไป', { fs: 10.5, c: '#6b6480' }) + hl(118, 49, 76, 19) + tx(190, 62, '100,000 บาท', { fw: 700, a: 'end', fs: 10.5 }) +
      tx(30, 86, 'ดอกเบี้ยร้อยละ', { fs: 10.5, c: '#6b6480' }) + hl(118, 73, 76, 19, G) + tx(190, 86, '1 ต่อเดือน', { fw: 700, a: 'end', fs: 10.5 }) +
      tx(30, 110, 'ลงชื่อ ......................... ผู้ยืม', { fs: 10, c: '#6b6480' }) +
      '<path d="M80 126c6-6 9 2 15-2s6-6 12-1" stroke="' + K + '" fill="none" stroke-width="1.4"/>' +
      tag(220, 52, 'เงินต้น 100,000') + tag(220, 86, '1% × 12 = 12%', G) + tx(220, 110, 'อัตราต่อเดือน', { c: M, fs: 10 }) + tx(220, 124, 'ให้คูณ 12 เป็นต่อปี', { c: M, fs: 10 })),

    // ช่วงคิดดอกเบี้ย
    loanline: svg(st('o-hourglass', 166, 0, 30, -8) + '<path d="M24 80H296" stroke="' + N + '" stroke-width="10" stroke-linecap="round"/><path d="M70 80H250" stroke="' + O + '" stroke-width="10"/>' +
      '<circle cx="70" cy="80" r="9" fill="' + P + '" stroke="' + K + '" stroke-width="2"/><circle cx="250" cy="80" r="9" fill="' + P + '" stroke="' + K + '" stroke-width="2"/>' +
      tag(26, 44, 'วันเริ่มคิดดอกเบี้ย', B) + tx(70, 110, 'ผิดนัด: วันถัดจากวันครบกำหนด', { c: T, fs: 10, a: 'middle' }) + tx(70, 124, 'ตามสัญญา: วันที่รับเงิน', { c: M, fs: 10, a: 'middle' }) +
      tag(214, 44, 'คิดถึงวันที่', O) + tx(250, 110, 'วันที่จะจ่าย / วันฟ้อง', { c: T, fs: 10, a: 'middle' }) + tx(250, 124, 'หรือวันที่อยากรู้ยอด', { c: M, fs: 10, a: 'middle' }) +
      tx(160, 66, 'ช่วงที่มีดอกเบี้ย', { c: O2, fs: 10.5, fw: 700, a: 'middle' })),

    // งวดที่ชำระ
    payments: svg(paper(16, 12, 186, 126) + st('debt', 176, -2, 36, 12) +
      tx(28, 33, 'ประวัติโอนเงินคืน', { fs: 12, fw: 700 }) + '<path d="M28 41H190" stroke="' + K + '" stroke-opacity=".25"/>' +
      [['5 ม.ค. 2568', '5,000'], ['5 ก.พ. 2568', '5,000'], ['10 มี.ค. 2568', '3,000']].map(function (r, i) { var y = 62 + i * 24; return hl(23, y - 13, 172, 19, i === 2 ? G : O) + tx(30, y, r[0], { fs: 10.5 }) + tx(188, y, r[1], { fs: 10.5, fw: 700, a: 'end' }); }).join('') +
      tx(30, 132, 'ดูจากสลิปโอน หรือ statement', { fs: 9.5, c: '#6b6480' }) +
      tag(216, 52, '1 แถว = 1 งวด') + tx(216, 80, 'ใส่วันที่จ่าย', { c: T, fs: 10.5 }) + tx(216, 96, 'กับยอดที่จ่ายจริง', { c: T, fs: 10.5 }) + tx(216, 118, 'จ่ายไม่เท่ากัน', { c: M, fs: 10 }) + tx(216, 132, 'ก็ใส่ตามจริง', { c: M, fs: 10 })),

    // ภาษี: จากเงินเดือนถึงเงินได้สุทธิ
    taxflow: svg(st('incomeTax', 286, 0, 30, 8) + [['เงินได้ทั้งปี', '600,000', B], ['หักค่าใช้จ่าย 50%', '−100,000', M], ['หักลดหย่อน', '−60,000 …', M], ['เงินได้สุทธิ', '440,000', O]].map(function (r, i) {
      var y = 14 + i * 33; return '<rect x="16" y="' + y + '" width="200" height="26" rx="8" fill="' + (i === 3 ? O : i === 0 ? B : 'rgba(150,170,225,.18)') + '" stroke="' + (i === 0 || i === 3 ? '#fff' : 'rgba(150,170,225,.35)') + '" stroke-width="' + (i === 0 || i === 3 ? 2 : 1) + '"/>' +
        tx(26, y + 17, r[0], { fs: 10.5, fw: 600, c: i === 0 || i === 3 ? K : T }) + tx(206, y + 17, r[1], { fs: 10.5, fw: 700, c: i === 0 || i === 3 ? K : T, a: 'end' }) +
        (i < 3 ? '<path d="M116 ' + (y + 27) + 'v5" stroke="' + M + '" stroke-width="2"/>' : '');
    }).join('') + tx(228, 34, 'ค่าใช้จ่าย', { c: M, fs: 10 }) + tx(228, 48, 'ไม่เกิน 100,000', { c: M, fs: 10 }) + tx(228, 80, 'ส่วนตัว 60,000', { c: M, fs: 10 }) + tx(228, 94, '+ ลดหย่อนอื่น', { c: M, fs: 10 }) + tx(228, 126, 'เอาไปคิด', { c: O2, fs: 10.5, fw: 700 }) + tx(228, 140, 'ภาษีขั้นบันได', { c: O2, fs: 10.5, fw: 700 })),

    // ทุนทรัพย์ที่ฟ้อง
    claim: svg(st('courtFee', 284, 0, 32, 8) + '<rect x="24" y="36" width="150" height="34" rx="8" fill="' + B + '" stroke="#fff" stroke-width="2"/>' + tx(99, 58, 'เงินต้น 100,000', { fs: 11, fw: 700, a: 'middle' }) +
      '<rect x="174" y="36" width="54" height="34" rx="8" fill="' + O + '" stroke="#fff" stroke-width="2"/>' + tx(201, 52, 'ดอกเบี้ย', { fs: 9.5, fw: 700, a: 'middle' }) + tx(201, 64, '7,500', { fs: 9.5, fw: 700, a: 'middle' }) +
      '<rect x="228" y="36" width="70" height="34" rx="8" fill="none" stroke="' + M + '" stroke-width="1.5" stroke-dasharray="4 4"/>' + tx(263, 52, 'ดอกเบี้ย', { fs: 9.5, c: M, a: 'middle' }) + tx(263, 64, 'หลังวันฟ้อง', { fs: 9.5, c: M, a: 'middle' }) +
      '<path d="M24 82H228" stroke="' + O2 + '" stroke-width="2"/><path d="M24 77v10M228 77v10" stroke="' + O2 + '" stroke-width="2"/>' + tx(126, 104, 'ทุนทรัพย์ = 107,500 บาท', { c: T, fs: 12, fw: 700, a: 'middle' }) +
      tx(263, 92, 'ไม่ต้องรวม', { c: '#ff9a9a', fs: 10, a: 'middle' }) + tx(126, 124, 'รวมดอกเบี้ยที่ค้างถึงวันยื่นฟ้อง', { c: M, fs: 10.5, a: 'middle' }) + tx(24, 26, 'ยอดที่จะเรียกในคำฟ้อง', { c: T, fs: 11, fw: 600 }))
  };
  root.VCGuidePics = pics;
})(typeof window !== 'undefined' ? window : this);
