import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('w19where','[ภาพประกอบนิทาน เช้าหน้าศาลจังหวัดต่างอำเภอ ป้ายศาล ถนนลูกรัง โทนเหลืองฟางกับฟ้าใส แสงเช้าแดดจัด] อาคารศาลจังหวัด ป้ายบอกทาง แฟ้มคำฟ้อง วัว ชายมีหวัง (น้องม้วนขวา)',
 [bg('w91','#fef9c3','#e0f2fe','#a8a29e'), COURTHOUSE(282,66,.6), SIGN(214,92,52,'ศาลจังหวัด','#a16207','#fff',7), CALF(214,142,.35),
  LETTER(122,110,'ไม่มีศาลแรงงานในพื้นที่',['ยื่นศาลจังหวัดได้ (ม.60)'],'#a16207',114,-2,1,12),
  FLOOR('#78350f',.05), DUST(7,721,'#fff',.45), vignette('w91')]+person('M',60,'#eab308','#d8a882','hopeful'))
o+=P('w19layjudge','[ภาพประกอบนิทาน บ่ายในห้องพิจารณาศาลแรงงาน บัลลังก์สามที่นั่ง ป้ายนายจ้าง-ลูกจ้าง โทนน้ำเงินกรมท่ากับทองอ่อน แสงไฟห้องพิจารณา] บัลลังก์ ป้ายสองฝ่าย ค้อน ตาชั่ง นกฮูก หญิงตรวจสอบ (น้องม้วนซ้าย)',
 [bg('w92','#dbeafe','#fef3c7','#a8a29e'), judgebench(240,146,110), '<g transform="translate(222 70)"><rect width="34" height="14" rx="3" fill="#1d4ed8"/><text x="17" y="10" text-anchor="middle" font-size="7" fill="#fff" font-family="sans-serif" font-weight="900">นายจ้าง</text></g><g transform="translate(296 70)"><rect width="34" height="14" rx="3" fill="#ca8a04"/><text x="17" y="10" text-anchor="middle" font-size="7" fill="#fff" font-family="sans-serif" font-weight="900">ลูกจ้าง</text></g>', OWL(170,96,.4),
  LETTER(56,64,'ผู้พิพากษาสมทบ',['ตัวแทนนายจ้าง + ลูกจ้าง (ม.14)','ไทย อายุ ≥ 30 (ม.14/1)','ขาด 3 ครั้งติด → พ้น (ม.15)'],'#1d4ed8',130,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,722,'#fff',.4), vignette('w92')]+person('W',318,'#3b82f6','#e8b88f','inspect'))
o+=P('w19silent','[ภาพประกอบนิทาน เย็นในห้องพิจารณา เก้าอี้จำเลยว่าง กองพยานเอกสาร หมายเรียก โทนเขียวมะกอกกับครีม แสงเย็น] เก้าอี้ว่าง กองเอกสาร ซองหมายเรียก ตาชั่ง เต่า ชายหนักแน่น (น้องม้วนกลาง)',
 [bg('w93','#ecfccb','#fefce8','#a8a29e'), chair(236,146,'#a3a3a3'), '<text x="236" y="118" text-anchor="middle" font-size="12" fill="#65a30d" font-family="sans-serif" font-weight="900">?</text>', folders(300,146), TURTLE(330,100,.35),
  STEPCARD(10,84,'1','จำเลยไม่ให้การ','/ ตัดสินฝ่ายเดียว','#4d7c0f',ICON('clock','#4d7c0f')), ARROW(70,102,'#4d7c0f'),
  STEPCARD(80,84,'2','ศาลเรียกพยาน','ก่อนชี้ขาด (ม.42)','#b45309',ICON('mag','#b45309')),
  NOTEBAR(10,128,'นำเอกสารต้นฉบับไปทุกนัด','#4d7c0f',124,-2),
  FLOOR('#365314',.05), DUST(7,723,'#fff',.45), vignette('w93')]+person('M',292,'#84cc16','#c99a74','firm',glasses=True))
open('/home/claude/work/s911.js','w').write(o)
