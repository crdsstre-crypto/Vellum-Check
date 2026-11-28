import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ltcall','[ภาพประกอบนิทาน ร้านวัสดุเกษตร กระสอบปุ๋ยซ้อน จอบเสียมแขวนผนัง ซองหนังสือเทศบาลบนเคาน์เตอร์ ปฏิทินวงเจ็ดวัน โทนเขียวขี้ม้ากับเหลืองข้าว แสงเช้า] กระสอบปุ๋ย จอบ ซอง ปฏิทิน กระรอก ชายเกาหัว (น้องม้วนขวา)',
 [bg('lt1','#ecfccb','#fef9c3','#a8a29e'), ''.join(f'<rect x="{232+(i%3)*22}" y="{108-(i//3)*16}" width="20" height="16" rx="3" fill="#d9f99d" stroke="#4d7c0f"/>' for i in range(5)), '<path d="M318 58v44M314 58h8M330 60v42M326 100h8" stroke="#57534e" stroke-width="3"/>', envelope(300,110,.7,'#fffaf0','#e6dccb',-4,'#4d7c0f'), SQUIRREL(348,142,.36),
  LETTER(122,64,'ท้องถิ่นเรียกร้าน',['เรียกให้ถ้อยคำ/ส่งบัญชี ม.63','ต้องให้เวลา ≥ 7 วัน','ค้น/เข้าสถานที่ ตามระเบียบ'],'#4d7c0f',124,-2,1,12),
  FLOOR('#365314',.05), DUST(7,6121,'#fff',.4), vignette('lt1'), FG('r','#365314',.12)]+person('M',60,'#65a30d','#d8a882','worried'))
o+=P('ltmove','[ภาพประกอบนิทาน ลานจอดรถกระบะติดป้ายยึด เทปกั้น ลูกศรขีดฆ่าห้ามเคลื่อนย้าย กุญแจรถในมือ โทนแดงเตือนกับเทาคอนกรีต แสงบ่าย] กระบะ ป้ายยึด เทปกั้น หญิงตกใจ (น้องม้วนซ้าย)',
 [bg('lt2','#fee2e2','#e5e7eb','#a8a29e'), '<g transform="translate(232 92)"><rect width="64" height="26" rx="4" fill="#475569"/><rect x="40" y="-14" width="24" height="16" rx="3" fill="#334155"/><circle cx="14" cy="30" r="8" fill="#1e293b"/><circle cx="52" cy="30" r="8" fill="#1e293b"/></g>', SIGN(244,64,44,'ยึด','#dc2626','#fff',10,-6), '<path d="M228 132l120 -10" stroke="#facc15" stroke-width="5" stroke-dasharray="8 6"/>', '<g transform="translate(316 72)"><path d="M0 20h26l-6 -6M26 20l-6 6" stroke="#64748b" stroke-width="3" fill="none"/><path d="M-2 8l32 26" stroke="#dc2626" stroke-width="4"/></g>',
  LETTER(56,64,'ห้ามย้ายของที่ยึด',['ซ่อน ย้าย โอน → คุก ≤ 1 ปี','ขัดคำสั่ง ม.62 โทษเดียวกัน','เงินที่อายัด อย่าโอน'],'#b91c1c',146,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(6,6122,'#fff',.4), vignette('lt2')]+person('W',318,'#ef4444','#e8b88f','worried'))
o+=P('ltfine','[ภาพประกอบนิทาน ห้องประชุมบริษัท ป้ายชื่อกรรมการบนโต๊ะ ใบเปรียบเทียบปรับสามสิบวัน เครื่องคิดเลข โทนฟ้าอมเทากับส้มอ่อน แสงสำนักงาน] ป้ายกรรมการ ใบปรับ ชายจริงจัง (น้องม้วนกลาง)',
 [bg('lt3','#e0f2fe','#ffedd5','#57534e'), SIGN(240,66,56,'กรรมการ','#0369a1','#fff',8,0), '<g transform="translate(298 78) rotate(4)"><rect width="36" height="46" fill="#fff" stroke="#ea580c" stroke-width="2"/><text x="18" y="14" text-anchor="middle" font-size="6.5" fill="#ea580c" font-family="sans-serif" font-weight="900">เปรียบเทียบ</text><text x="18" y="32" text-anchor="middle" font-size="10" fill="#ea580c" font-family="sans-serif" font-weight="900">30</text></g>',
  STEPCARD(10,84,'1','กรรมการสั่ง/ละเว้น','รับโทษด้วย ม.89','#0369a1',ICON('shield','#0369a1')), ARROW(70,102,'#e0f2fe'),
  STEPCARD(80,84,'2','เปรียบเทียบ','บางมาตรา ม.90','#ea580c',ICON('coin','#ea580c')),
  NOTEBAR(10,128,'ม.86 ไม่อยู่ในรายการเปรียบเทียบ','#0369a1',150,-2),
  FLOOR('#000',.12), DUST(7,6123,'#e0f2fe',.45), vignette('lt3')]+person('M',292,'#0ea5e9','#d8a882','calm'))
open('/home/claude/work/s612.js','w').write(o)
