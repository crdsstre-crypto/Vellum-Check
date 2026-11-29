import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('n22sign','[ภาพประกอบนิทาน เช้าในทาวน์โฮม สัญญาจะขายบ้านมีช่องลายเซ็นว่าง ปากกาวาง กุญแจบ้าน โทนส้มพีชกับเขียวเซจ แสงเช้า] สัญญาขายบ้าน ช่องลายเซ็นว่าง แม่กุญแจ ปากกา แมว หญิงอยากรู้ (น้องม้วนขวา)',
 [bg('n21','#ffedd5','#dcfce7','#a8a29e'), '<g transform="translate(224 76) rotate(-4)"><rect width="50" height="58" rx="2" fill="#fff" stroke="#c2410c" stroke-width="2"/><text x="25" y="14" text-anchor="middle" font-size="7" fill="#c2410c" font-family="sans-serif" font-weight="900">ขายบ้าน</text><rect x="8" y="40" width="34" height="1.5" fill="#94a3b8"/><text x="25" y="52" text-anchor="middle" font-size="9" fill="#dc2626" font-family="sans-serif" font-weight="900">?</text></g>', cat(330,150,'#fbbf24',.5),
  LETTER(122,126,'สามีไม่ยอมเซ็น',['ขอศาลอนุญาตแทน (ม.1478)'],'#c2410c',120,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,787,'#fff',.45), vignette('n21')]+person('W',60,'#f97316','#e8b88f','curious'))
o+=P('n22stop','[ภาพประกอบนิทาน บ่ายที่ธนาคาร ใบคำขอจำนองบ้าน กราฟหุ้นดิ่งลง มือยกห้าม โทนแดงเตือนกับเทาอ่อน แสงฟลูออเรสเซนต์] ใบจำนอง กราฟดิ่ง ป้ายห้าม ปากกา ลูกโคอาล่า ชายสงบ (น้องม้วนซ้าย)',
 [bg('n22','#fee2e2','#f1f5f9','#a8a29e'), '<g transform="translate(226 70)"><rect width="60" height="40" rx="3" fill="#fff" stroke="#b91c1c"/><path d="M6 10l12 8l10 -4l12 14l14 6" stroke="#dc2626" stroke-width="2.4" fill="none"/></g><g transform="translate(300 112)"><circle r="12" fill="#dc2626"/><rect x="-8" y="-2" width="16" height="4" fill="#fff"/></g>', KOALA(170,98,.32),
  LETTER(56,64,'จำนองบ้านไปเล่นหุ้น',['เสียหายถึงขนาด → ขอศาลห้าม','เสียหายซ้ำ/หนี้ล้น → จัดการเอง','ซื้อของใช้ในบ้านได้ (ม.1482)'],'#b91c1c',140,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,788,'#fff',.4), vignette('n22')]+person('M',318,'#ef4444','#d8a882','calm',glasses=True))
o+=P('n22will','[ภาพประกอบนิทาน เย็นในห้องทำงาน พินัยกรรมม้วน ตาชั่งแบ่งบ้านครึ่งหนึ่ง ภาพบ้านผ่าครึ่ง โทนฟ้าน้ำแข็งกับทองอ่อน แสงโคมโต๊ะ] พินัยกรรม ตาชั่ง ภาพบ้านครึ่ง หยดหมึก ลูกแกะ ชายยิ้ม (น้องม้วนกลาง)',
 [bg('n23','#e0f2fe','#fef3c7','#a8a29e'), SCROLL(222,70,'พินัยกรรม','#0369a1',60), '<g transform="translate(290 96)"><path d="M0 20l20 -16l20 16z" fill="#fde68a"/><rect x="4" y="20" width="32" height="24" fill="#fff" stroke="#0369a1"/><path d="M20 4v40" stroke="#dc2626" stroke-width="2" stroke-dasharray="3 2"/></g>', LAMB(330,142,.3),
  STEPCARD(10,84,'1','ยกสินสมรส','ได้แค่ส่วนตัว (ม.1481)','#0369a1',ICON('pen','#0369a1')), ARROW(70,102,'#0369a1'),
  STEPCARD(80,84,'2','ฟ้องรักษาบ้าน','ฝ่ายเดียวได้ (ม.1477)','#ca8a04',ICON('shield','#ca8a04')),
  NOTEBAR(10,128,'เก็บหลักฐานว่าซื้อบ้านระหว่างสมรส','#0369a1',128,-2),
  FLOOR('#0c4a6e',.05), DUST(7,789,'#fff',.45), vignette('n23')]+person('M',292,'#0ea5e9','#c99a74','smile'))
open('/home/claude/work/s928.js','w').write(o)
