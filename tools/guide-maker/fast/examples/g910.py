import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('o18extend','[ภาพประกอบนิทาน เช้าที่เคาน์เตอร์ธนาคาร โฉนดบ้านในแฟ้ม นาฬิกาผนัง ตารางผ่อนยืดออก โทนเขียวมิ้นต์กับเทาเงิน แสงเช้าใส] โฉนด นาฬิกา ตารางผ่อนยาว ลูกศร หนูแฮมสเตอร์ ชายตั้งใจ (น้องม้วนขวา)',
 [bg('o81','#d1fae5','#e5e7eb','#a8a29e'), '<g transform="translate(300 70)"><circle r="14" fill="#fff" stroke="#047857" stroke-width="2.4"/><path d="M0 0v-8M0 0l6 4" stroke="#047857" stroke-width="2"/></g><g transform="translate(222 100)"><rect width="70" height="24" rx="3" fill="#fff" stroke="#047857"/>'+''.join(f'<rect x="{4+i*11}" y="6" width="8" height="12" fill="{"#a7f3d0" if i<4 else "#fecaca"}"/>' for i in range(6))+'</g>', HAMSTER(214,146,.4),
  LETTER(122,128,'ธนาคารผ่อนเวลาให้ลุง',['ไม่ถามผู้จำนอง → หลุดพ้น (ม.700)'],'#047857',132,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,713,'#fff',.45), vignette('o81')]+person('M',60,'#10b981','#d8a882','focus'))
o+=P('o18reduce','[ภาพประกอบนิทาน บ่ายในห้องสินเชื่อ ใบลดหนี้ ถาดทองจำนำถูกคืน ใบเสร็จ โทนทองอ่อนกับม่วงพาสเทล แสงโคมโต๊ะ] ใบลดหนี้ สร้อยทอง ใบเสร็จ ปฏิทิน 60 วัน แรคคูน หญิงอยากรู้ (น้องม้วนซ้าย)',
 [bg('o82','#fef3c7','#ede9fe','#a8a29e'), '<g transform="translate(226 104)"><ellipse cx="22" cy="20" rx="26" ry="8" fill="#e7e5e4"/>'+''.join(f'<circle cx="{8+i*7}" cy="{14+(i%2)*3}" r="4" fill="#facc15" stroke="#ca8a04"/>' for i in range(5))+'</g>', DAYRING(300,80,'60','วัน',.55,'#7c3aed',14), RACCOON(170,140,.4),
  LETTER(56,64,'ลดหนี้ / คืนทองให้ลุง',['ลดหนี้ → แจ้งใน 60 วัน (ม.691)','ทำให้รับช่วงไม่ได้ → หลุด','เท่าที่เสียหาย (ม.697)'],'#7c3aed',134,-2,1,12),
  FLOOR('#4c1d95',.05), DUST(7,714,'#fff',.4), vignette('o82')]+person('W',318,'#a78bfa','#e8b88f','curious'))
o+=P('o18pay','[ภาพประกอบนิทาน เย็นหน้าธนาคาร ซองแคชเชียร์เช็ค ป้ายปิดรับ ซองจดหมายลงทะเบียน โทนชมพูอมส้มกับฟ้าคราม แสงเย็น] แคชเชียร์เช็ค ซองลงทะเบียน ป้ายธนาคาร จับมือ ลูกวัว ชายโล่งใจ (น้องม้วนกลาง)',
 [bg('o83','#ffe4e6','#e0f2fe','#a8a29e'), SIGN(232,66,56,'ธนาคาร','#0369a1','#fff',8), envelope(296,96,.8,'#fff','#bae6fd',6), '<g transform="translate(222 104)"><rect width="50" height="24" rx="3" fill="#fef3c7" stroke="#ca8a04"/><text x="25" y="16" text-anchor="middle" font-size="7" fill="#a16207" font-family="sans-serif" font-weight="900">เช็ค</text></g>', CALF(330,142,.35),
  STEPCARD(10,84,'1','ขอชำระเมื่อถึงกำหนด','เจ้าหนี้ไม่รับ','#e11d48',ICON('coin','#e11d48')), ARROW(70,102,'#e11d48'),
  STEPCARD(80,84,'2','ผู้จำนองแทน','หลุดพ้น (ม.701, 727)','#0369a1',ICON('shield','#0369a1')),
  NOTEBAR(10,128,'ขอชำระเป็นหนังสือ + หลักฐานมีเงิน','#e11d48',128,-2),
  FLOOR('#881337',.05), DUST(7,715,'#fff',.45), vignette('o83')]+person('M',292,'#fb7185','#c99a74','relief'))
open('/home/claude/work/s910.js','w').write(o)
