import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('o21cancel','[ภาพประกอบนิทาน บ่ายในห้องนั่งเล่นบ้านฝ่ายหญิง กล่องแหวนเพชรเปิด การ์ดแต่งงานกองไว้ ช่อดอกไม้เหี่ยว โทนชมพูกุหลาบกับครีม แสงบ่ายนุ่ม] กล่องแหวน การ์ดแต่งงาน ดอกไม้ ใบเสร็จโรงแรม ลูกเป็ด หญิงมีหวัง (น้องม้วนขวา)',
 [bg('o11','#ffe4e6','#fefce8','#a8a29e'), '<g transform="translate(232 98)"><rect width="30" height="22" rx="3" fill="#be123c"/><path d="M0 0l15 -14l15 14" fill="#fb7185"/><circle cx="15" cy="-4" r="6" fill="none" stroke="#facc15" stroke-width="3"/><path d="M12 -12l3 -4l3 4z" fill="#bae6fd"/></g><g transform="translate(290 108)">'+''.join(f'<rect x="{i*3}" y="{-i*3}" width="30" height="20" rx="2" fill="#fff" stroke="#fda4af"/>' for i in range(3))+'</g>', DUCK(330,140,.35),
  LETTER(122,66,'ฝ่ายชายเปลี่ยนใจ',['ของหมั้นเป็นของหญิง (ม.1437)','เบี้ยปรับสัญญาหมั้น = โมฆะ'],'#be123c',130,-2,1,12),
  FLOOR('#881337',.05), DUST(7,773,'#fff',.45), vignette('o11')]+person('W',60,'#f43f5e','#e8b88f','hopeful'))
o+=P('o21dowry','[ภาพประกอบนิทาน เย็นในบ้านพ่อแม่ฝ่ายหญิง พานสินสอด ทองคำ ซองเงิน โทนทองอ่อนกับเขียวใบตอง แสงโคมห้อง] พานสินสอด ทองคำ ซองเงิน ของขวัญ หมีแพนด้า ชายสงบ (น้องม้วนซ้าย)',
 [bg('o12','#fef3c7','#dcfce7','#a8a29e'), '<g transform="translate(230 110)"><ellipse cx="30" cy="16" rx="34" ry="8" fill="#ca8a04"/><path d="M14 16v14h32v-14" fill="#a16207"/>'+''.join(f'<circle cx="{12+i*9}" cy="{8-(i%2)*4}" r="5" fill="#facc15" stroke="#a16207"/>' for i in range(5))+'</g><g transform="translate(296 86)"><rect width="26" height="24" rx="2" fill="#f472b6"/><path d="M13 0v24M0 10h26" stroke="#fde047" stroke-width="3"/></g>', PANDA(170,142,.35),
  LETTER(56,64,'สินสอด/เหตุบอกเลิก',['เหตุจากหญิง → คืนของหมั้น (ม.1442)','เหตุจากชาย → ไม่ต้องคืน (ม.1443)','คู่หมั้นตาย → ไม่ต้องคืน (ม.1441)'],'#a16207',146,-2,1,12),
  FLOOR('#78350f',.05), DUST(7,774,'#fff',.4), vignette('o12')]+person('M',318,'#eab308','#d8a882','calm',glasses=True))
o+=P('o21deadline','[ภาพประกอบนิทาน เช้าที่สำนักงานทนาย ปฏิทินวง 6 เดือน แฟ้มคดีถอนหมั้น แหวนในซองซิป โทนฟ้าอ่อนกับชมพูพาสเทล แสงเช้า] ปฏิทิน 6 เดือน แฟ้ม ซองแหวน นาฬิกา ลูกกระต่าย ชายกังวล (น้องม้วนกลาง)',
 [bg('o13','#e0f2fe','#fce7f3','#a8a29e'), DAYRING(236,92,'6','เดือน',.7,'#db2777',16), folders(300,146), RABBIT(330,98,.32),
  STEPCARD(10,84,'1','อายุ ≥ 17','ผู้เยาว์ต้องยินยอม (ม.1435–36)','#0369a1',ICON('pen','#0369a1')), ARROW(70,102,'#0369a1'),
  STEPCARD(80,84,'2','ฟ้องค่าทดแทน','ภายใน 6 เดือน (ม.1447/1)','#db2777',ICON('clock','#db2777')),
  NOTEBAR(10,128,'เก็บใบเสร็จค่าเตรียมงานแต่งทุกใบ','#db2777',128,-2),
  FLOOR('#831843',.05), DUST(7,775,'#fff',.45), vignette('o13')]+person('M',292,'#38bdf8','#c99a74','worried'))
open('/home/claude/work/s925.js','w').write(o)
