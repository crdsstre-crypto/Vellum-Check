import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('faclaim','[ภาพประกอบนิทาน สตูดิโอถ่ายคลิปขายของ ไฟวงแหวน ขวดน้ำผักสีเขียว คุกกี้คีโต ป้ายข้อความลดห้าโลเจ็ดวันกากบาทแดง โทนเขียวสดกับชมพู แสงไฟวงแหวน] ไฟวงแหวน ขวดน้ำผัก ป้ายเคลม กระต่าย หญิงตื่นเต้น (น้องม้วนขวา)',
 [bg('fa1','#dcfce7','#fce7f3','#a8a29e'), '<g transform="translate(296 82)"><circle r="22" fill="none" stroke="#fff" stroke-width="6"/><circle r="22" fill="none" stroke="#f472b6" stroke-width="2"/></g>', '<g transform="translate(240 92)"><rect width="16" height="34" rx="4" fill="#4ade80"/><rect x="3" y="-6" width="10" height="8" fill="#15803d"/></g><g transform="translate(262 112)">'+''.join(f'<circle cx="{i*12}" cy="0" r="6" fill="#d97706"/>' for i in range(3))+'</g>', '<g transform="translate(234 60)"><rect width="56" height="20" rx="3" fill="#fff" stroke="#dc2626"/><text x="28" y="13" text-anchor="middle" font-size="7" fill="#dc2626" font-family="sans-serif" font-weight="900">-5 โล/7 วัน</text><path d="M2 2l52 16M54 2l-52 16" stroke="#dc2626" stroke-width="2"/></g>', RABBIT(348,142,.32),
  LETTER(122,64,'โฆษณาเกินจริง',['เท็จ/หลอกลวง ห้าม ม.40','คุก ≤ 3 ปี/ปรับ ≤ 3 หมื่น ม.70','รีวิวที่ร้านโพสต์ก็เสี่ยง'],'#15803d',124,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,6301,'#fff',.4), vignette('fa1'), FG('r','#14532d',.12)]+person('W',60,'#22c55e','#e8b88f','happy'))
o+=P('faapprove','[ภาพประกอบนิทาน สำนักงาน อย. แฟ้มส่งตรวจโฆษณา ตราอนุญาตสีเขียว ตราระงับสีแดง ปฏิทินนับวันปรับรายวัน โทนฟ้ากรมท่ากับเขียว แสงสำนักงาน] แฟ้ม ตราอนุญาต ตราระงับ ชายรอ (น้องม้วนซ้าย)',
 [bg('fa2','#dbeafe','#dcfce7','#a8a29e'), '<g transform="translate(240 70)"><rect width="40" height="50" fill="#fff" stroke="#1e3a8a" stroke-width="2"/><text x="20" y="14" text-anchor="middle" font-size="6.5" fill="#1e3a8a" font-family="sans-serif" font-weight="900">ส่งตรวจ</text><path d="M6 22h28M6 30h22M6 38h26" stroke="#cbd5e1"/></g>', SEAL(306,78,'อนุญาต','#16a34a',-8,44), SEAL(306,118,'ระงับ','#dc2626',8,40),
  LETTER(56,64,'ต้องขออนุญาตก่อน',['โฆษณาสรรพคุณ ส่งตรวจก่อน ม.41','ไม่ขอ ปรับ ≤ 5,000 ม.71','ฝ่าฝืนคำสั่งระงับ + วันละ 500–1,000'],'#1e3a8a',146,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(6,6302,'#fff',.4), vignette('fa2')]+person('M',318,'#3b82f6','#d8a882','calm'))
o+=P('fainspect','[ภาพประกอบนิทาน ครัวร้านเล็ก เจ้าหน้าที่ถือบัตรและกล่องยึดของ ป้ายห้ามขัดขวาง เตาอบ ถาดคุกกี้ โทนเหลืองครีมกับน้ำเงิน แสงครัว] กล่องยึด เตาอบ ถาด หญิงตั้งใจ (น้องม้วนกลาง)',
 [bg('fa3','#fef9c3','#dbeafe','#57534e'), '<g transform="translate(240 66)"><rect width="44" height="40" rx="3" fill="#64748b"/><rect x="6" y="6" width="32" height="20" fill="#1e293b"/><rect x="10" y="10" width="24" height="12" fill="#f97316" opacity=".6"/></g>', '<g transform="translate(296 92)"><rect width="40" height="28" fill="#d6b48a" stroke="#92400e"/><rect x="0" y="10" width="40" height="6" fill="#dc2626"/><text x="20" y="15" text-anchor="middle" font-size="5" fill="#fff" font-family="sans-serif" font-weight="900">ยึด</text></g>',
  STEPCARD(10,84,'1','เข้าตรวจ','เวลาทำการ ม.43','#1d4ed8',ICON('mag','#1d4ed8')), ARROW(70,102,'#fef9c3'),
  STEPCARD(80,84,'2','สงสัยผิด','ยึด/อายัดได้','#a16207',ICON('shield','#a16207')),
  NOTEBAR(10,128,'ขัดขวาง คุก ≤ 1 ด. ม.52','#1d4ed8',140,-2),
  FLOOR('#000',.12), DUST(7,6303,'#fef9c3',.45), vignette('fa3')]+person('W',292,'#eab308','#e8b88f','calm'))
open('/home/claude/work/s630.js','w').write(o)
