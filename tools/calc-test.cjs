// ชุดทดสอบ Vellum Legal Calculator: node tools/calc-test.cjs
// ตัวเลขคาดหวังคิดด้วยมือจากตัวบท (พ.ร.บ.คุ้มครองแรงงาน, ประมวลรัษฎากร, ป.พ.พ.) และตัวอย่างของกรมสรรพากร
const E = require('../public/calc/engine.js');
let pass = 0, fail = 0;
function eq(name, got, want) {
  const ok = typeof want === 'number' ? Math.abs(got - want) < 0.005 : got === want;
  if (ok) pass++; else { fail++; console.log('✗', name, 'got', got, 'want', want); }
}
const run = (id, x) => E.run(id, x);

// --- อายุงาน ---
const T = E._t;
let t = T.tenure(T.d('2025-01-01'), T.d('2025-04-30')); eq('tenure 120 days', t.days, 120);
t = T.tenure(T.d('2021-03-15'), T.d('2024-03-14')); eq('tenure exactly 3y', t.y, 3);
t = T.tenure(T.d('2021-03-15'), T.d('2024-03-13')); eq('tenure 1 day short of 3y', t.y, 2);

// --- ค่าชดเชย ---
eq('sev 18000 x 4y = 180d', run('severance', { reason: 'dismissed', wageType: 'monthly', wage: '18000', start: '2021-01-01', last: '2025-01-01' }).amount, 108000);
eq('sev 119 days none', run('severance', { reason: 'dismissed', wageType: 'monthly', wage: '15000', start: '2025-01-01', last: '2025-04-29' }).blocked, true);
eq('sev 120 days = 30d', run('severance', { reason: 'dismissed', wageType: 'monthly', wage: '15000', start: '2025-01-01', last: '2025-04-30' }).amount, 15000);
eq('sev 20y = 400d daily', run('severance', { reason: 'retire', wageType: 'daily', wage: '400', start: '2000-06-01', last: '2020-05-31' }).amount, 160000);
eq('sev 19y364d = 300d', run('severance', { reason: 'dismissed', wageType: 'daily', wage: '400', start: '2000-06-01', last: '2020-05-30' }).amount, 120000);
eq('sev resign blocked', run('severance', { reason: 'resign', wageType: 'monthly', wage: '20000', start: '2015-01-01', last: '2025-01-01' }).blocked, true);
eq('sev missing asks', run('severance', { reason: 'dismissed' }).ask.join(','), 'wage,start,last');

// --- ค่าบอกกล่าว: เงินเดือน 30,000 จ่ายสิ้นเดือน ให้ออก 15 พ.ค. ไม่บอก → มีผล 30 มิ.ย.
let n = run('notice', { reason: 'dismissed', wage: '30000', payDay: 'end', leave: '2025-05-15', gave: 'no' });
// 15–31 พ.ค. = 17 วัน × 1000 = 17,000 + มิ.ย. เต็ม 30,000
eq('notice mid-month', n.amount, 47000);
// ให้ออกวันที่ 1 มิ.ย. → กำหนดจ่ายแรก 30 มิ.ย. มีผล 31 ก.ค. → มิ.ย. เต็ม + ก.ค. เต็ม
eq('notice day1', run('notice', { reason: 'dismissed', wage: '30000', payDay: 'end', leave: '2025-06-01', gave: 'no' }).amount, 60000);
// บอกเป็นหนังสือ 31 พ.ค. (วันจ่าย) มีผล 30 มิ.ย. ให้ออก 1 ก.ค. → 0
eq('notice proper', run('notice', { reason: 'dismissed', wage: '30000', payDay: 'end', leave: '2025-07-01', gave: 'yes', noticeDate: '2025-05-31' }).amount, 0);
// บอก 31 พ.ค. แต่ให้ออก 16 มิ.ย. → 16–30 มิ.ย. = 15 วัน × 1000
eq('notice partial', run('notice', { reason: 'dismissed', wage: '30000', payDay: 'end', leave: '2025-06-16', gave: 'yes', noticeDate: '2025-05-31' }).amount, 15000);
// จ่ายทุกวันที่ 25: ให้ออก 26 พ.ค. → จ่ายแรก 25 มิ.ย. มีผล 25 ก.ค. → 26 พ.ค.–25 มิ.ย. เต็ม + 26 มิ.ย.–25 ก.ค. เต็ม
eq('notice payday 25', run('notice', { reason: 'dismissed', wage: '30000', payDay: '25', leave: '2025-05-26', gave: 'no' }).amount, 60000);
eq('notice misconduct blocked', run('notice', { reason: 'misconduct', wage: '30000', payDay: 'end', leave: '2025-05-15', gave: 'no' }).blocked, true);

// --- OT: เงินเดือน 15,000, 8 ชม. → 62.5/ชม.; OT 10 ชม. = 937.50
eq('ot monthly', run('overtime', { wageType: 'monthly', wage: '15000', hoursPerDay: '8', otWorkday: '10' }).amount, 937.5);
// รายวัน 400/8 = 50; วันหยุดไม่ได้ค่าจ้าง 8 ชม. ×2 = 800; OT วันหยุด 2 ชม. ×3 = 300
eq('ot daily holiday', run('overtime', { wageType: 'daily', wage: '400', hoursPerDay: '8', holidayHours: '8', holidayPaid: 'no', otHoliday: '2' }).amount, 1100);
eq('ot holiday paid 1x', run('overtime', { wageType: 'monthly', wage: '24000', hoursPerDay: '8', holidayHours: '8', holidayPaid: 'yes' }).amount, 800);
eq('ot needs holidayPaid', run('overtime', { wageType: 'monthly', wage: '24000', hoursPerDay: '8', holidayHours: '8' }).ask.join(), 'holidayPaid');

// --- ภาษี: ตัวอย่างไทยรัฐ/สรรพากร เงินเดือน 50,000 → สุทธิ 440,000 → 21,500
eq('tax 50k', run('incomeTax', { mode: 'salary', monthly: '50000', months: '12' }).amount, 21500);
eq('tax net 150000', run('incomeTax', { mode: 'net', net: '150000' }).amount, 0);
eq('tax net 1,000,000', run('incomeTax', { mode: 'net', net: '1000000' }).amount, 115000);
eq('tax net 6,000,000', run('incomeTax', { mode: 'net', net: '6000000' }).amount, 1615000);
eq('tax low salary', run('incomeTax', { mode: 'salary', monthly: '15000', months: '12' }).amount, 0);

// --- ดอกเบี้ย ---
// ผิดนัด 100,000 ตั้งแต่ 1 ม.ค. 2025 ถึง 1 ม.ค. 2026 (365 วัน) 5% = 5,000
eq('int default new', run('interest', { mode: 'default', principal: '100000', from: '2025-01-01', to: '2026-01-01' }).amount, 5000);
// คร่อมวันเปลี่ยน: 1 เม.ย. 2564 – 11 เม.ย. 2564 = 10 วัน @7.5% ; 11 เม.ย. – 21 เม.ย. = 10 วัน @5%
eq('int default split', run('interest', { mode: 'default', principal: '365000', from: '2021-04-01', to: '2021-04-21' }).amount, 365000 * 0.075 * 10 / 365 + 365000 * 0.05 * 10 / 365);
eq('int contract cap 15', run('interest', { mode: 'contract', principal: '100000', rate: '24', lender: 'person', from: '2025-01-01', to: '2026-01-01' }).amount, 15000);
eq('int contract bank', run('interest', { mode: 'contract', principal: '100000', rate: '24', lender: 'bank', from: '2025-01-01', to: '2026-01-01' }).amount, 24000);
eq('int unspecified 3%', run('interest', { mode: 'unspecified', principal: '100000', from: '2025-01-01', to: '2026-01-01' }).amount, 3000);
eq('int bad dates', run('interest', { mode: 'default', principal: '100', from: '2025-02-30', to: '2026-01-01' }).ask.join(), 'from');

// --- หัก ณ ที่จ่าย ---
eq('wht service 3%', run('withholding', { kind: 'service', payer: 'company', payee: 'person', amount: '10000', payDate: '2026-12-01', ewht: 'no' }).amount, 300);
eq('wht rent ewht 1%', run('withholding', { kind: 'rent', payer: 'company', payee: 'person', amount: '20000', payDate: '2026-12-01', ewht: 'yes' }).amount, 200);
eq('wht rent ewht out of window 5%', run('withholding', { kind: 'rent', payer: 'company', payee: 'person', amount: '20000', payDate: '2028-01-05', ewht: 'yes' }).amount, 1000);
eq('wht transport 1%', run('withholding', { kind: 'transport', payer: 'company', payee: 'company', amount: '5000', payDate: '2026-12-01' }).amount, 50);
eq('wht under 1000 blocked', run('withholding', { kind: 'service', payer: 'company', payee: 'person', amount: '900', payDate: '2026-12-01', ewht: 'no' }).blocked, true);
eq('wht person payer blocked', run('withholding', { kind: 'service', payer: 'person', payee: 'person', amount: '9000', payDate: '2026-12-01' }).blocked, true);

// --- ยอดหนี้: 100,000 @12% ปี 2025 (365 วัน) ชำระ 1 ก.ค. 2025 50,000 ---
// ดอกถึง 1 ก.ค. = 100000×0.12×181/365 = 5,950.68 → ตัดดอก 5,950.68 ต้น 44,049.32 → ต้นเหลือ 55,950.68
// ดอก 1 ก.ค.–1 ม.ค. 2026 = 55,950.68×0.12×184/365 = 3,384.62 → ยอด 59,335.30
let db = run('debt', { mode: 'contract', principal: '100000', rate: '12', lender: 'person', from: '2025-01-01', asOf: '2026-01-01', payments: [{ date: '2025-07-01', amount: '50,000' }] });
eq('debt balance', db.amount, 59335.32);
eq('debt no payments = simple interest', run('debt', { mode: 'default', principal: '100000', from: '2025-01-01', asOf: '2026-01-01', payments: [] }).amount, 105000);
eq('debt costs first', run('debt', { mode: 'contract', principal: '10000', rate: '0', lender: 'person', from: '2025-01-01', asOf: '2025-02-01', costs: '500', payments: [{ date: '2025-01-10', amount: '1000' }] }).amount, 9500);
eq('debt bad row asks', run('debt', { mode: 'default', principal: '1000', from: '2025-01-01', asOf: '2026-01-01', payments: [{ date: '', amount: '100' }] }).ask.join(), 'payments');

// --- ค่าขึ้นศาล ---
eq('court 1,000,000', run('courtFee', { court: 'civil', kind: 'money', claim: '1000000' }).amount, 20000);
eq('court small claim cap', run('courtFee', { court: 'civil', kind: 'money', claim: '300000' }).amount, 1000);
eq('court small 30,000', run('courtFee', { court: 'civil', kind: 'money', claim: '30000' }).amount, 600);
eq('court 21M capped', run('courtFee', { court: 'civil', kind: 'money', claim: '21000000' }).amount, 200000);
eq('court 60M', run('courtFee', { court: 'civil', kind: 'money', claim: '60000000' }).amount, 210000);
eq('court mortgage 2M', run('courtFee', { court: 'civil', kind: 'mortgage', claim: '2000000' }).amount, 20000);
eq('court nonmoney', run('courtFee', { court: 'civil', kind: 'nonmoney' }).amount, 200);
eq('court labor exempt', run('courtFee', { court: 'labor' }).blocked, true);
eq('court rounding down', run('courtFee', { court: 'civil', kind: 'money', claim: '300050.49' }).amount, 6001);
eq('tax monthly avg', run('incomeTax', { mode: 'salary', monthly: '50000', months: '12' }).parts[1][1], 1791.67);

eq('sev by length 4y', run('severance', { reason: 'dismissed', wageType: 'monthly', wage: '18000', tMode: 'length', years: '4', months: '0' }).amount, 108000);
eq('sev by length 3 months none', run('severance', { reason: 'dismissed', wageType: 'monthly', wage: '18000', tMode: 'length', years: '0', months: '3' }).blocked, true);
eq('sev by length bad month', run('severance', { reason: 'dismissed', wageType: 'monthly', wage: '18000', tMode: 'length', years: '1', months: '14' }).ok, false);
console.log(`\n${pass} ผ่าน · ${fail} ไม่ผ่าน`);
process.exit(fail ? 1 : 0);
