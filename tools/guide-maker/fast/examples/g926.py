import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('w22deny','[ภาพประกอบนิทาน เช้าที่โต๊ะในบ้าน หนังสือแจ้งคำสั่งไม่จ่ายเงินทดแทน ปฏิทินวง 30 วัน ซองอุทธรณ์ โทนฟ้าครามกับส้มพีช แสงเช้า] หนังสือคำสั่ง ปฏิทิน 30 วัน ซองอุทธรณ์ ค้อน ลูกนาก หญิงมีหวัง (น้องม้วนขวา)',
 [bg('w21','#dbeafe','#ffedd5','#a8a29e'), '<g transform="translate(222 72) rotate(-5)"><rect width="44" height="52" rx="2" fill="#fff" stroke="#1d4ed8" stroke-width="2"/><text x="22" y="14" text-anchor="middle" font-size="7" fill="#dc2626" font-family="sans-serif" font-weight="900">ไม่จ่าย</text>'+''.join(f'<rect x="6" y="{20+i*7}" width="32" height="3" fill="#bfdbfe"/>' for i in range(4))+'</g>', DAYRING(306,92,'30','วัน',.6,'#1d4ed8',14), OTTER(330,142,.32),
  LETTER(122,130,'ไม่พอใจคำสั่ง',['อุทธรณ์เป็นหนังสือใน 30 วัน (ม.85)'],'#1d4ed8',120,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,781,'#fff',.45), vignette('w21')]+person('W',60,'#3b82f6','#e8b88f','hopeful'))
o+=P('w22court','[ภาพประกอบนิทาน บ่ายหน้าศาลแรงงาน ปฏิทินนับวันต่อ คณะกรรมการนั่งโต๊ะยาว โทนเขียวมะกอกกับครีม แสงบ่าย] อาคารศาลแรงงาน ปฏิทิน โต๊ะคณะกรรมการ แฟ้ม เต่า ชายสงบ (น้องม้วนซ้าย)',
 [bg('w22','#ecfccb','#fefce8','#a8a29e'), COURTHOUSE(244,66,.6), calendar6(214,108,'#4d7c0f'), TURTLE(170,142,.35),
  LETTER(56,64,'แพ้อุทธรณ์',['คณะกรรมการ: กฎหมาย แพทย์ แรงงาน','นายจ้าง 3 ลูกจ้าง 3 (ม.86)','ศาลแรงงานใน 30 วัน (ม.87)'],'#4d7c0f',132,-2,1,12),
  FLOOR('#365314',.05), DUST(7,782,'#fff',.4), vignette('w22')]+person('M',318,'#65a30d','#d8a882','calm',glasses=True))
o+=P('w22stay','[ภาพประกอบนิทาน เย็นในร้านอาหาร ใบแจ้งเงินสมทบย้อนหลัง แบบสำรวจกองบนโต๊ะ ป้ายขอทุเลา โทนม่วงพลัมกับเหลืองอ่อน แสงโคมร้าน] ใบแจ้งหนี้ แบบสำรวจ ป้ายทุเลา หม้อซุป ลูกสุนัข ชายจดจ่อ (น้องม้วนกลาง)',
 [bg('w23','#f3e8ff','#fef9c3','#a8a29e'), '<g transform="translate(226 96)"><rect width="40" height="30" rx="3" fill="#475569"/><ellipse cx="20" cy="2" rx="22" ry="5" fill="#64748b"/></g>', steam(246,90), SIGN(290,70,48,'ขอทุเลา','#7e22ce','#fff',8), dog(330,152,'#d6a46a',.45),
  STEPCARD(10,84,'1','อุทธรณ์','ไม่ทุเลาเอง (ม.88)','#7e22ce',ICON('clock','#7e22ce')), ARROW(70,102,'#7e22ce'),
  STEPCARD(80,84,'2','แบบสำรวจเท็จ','≤ 6 เดือน (ม.94)','#dc2626',ICON('pen','#dc2626')),
  NOTEBAR(10,128,'อยากให้หยุดบังคับ → ยื่นขอทุเลา','#7e22ce',128,-2),
  FLOOR('#3b0764',.05), DUST(7,783,'#fff',.45), vignette('w23')]+person('M',292,'#a855f7','#c99a74','focus'))
open('/home/claude/work/s926.js','w').write(o)
