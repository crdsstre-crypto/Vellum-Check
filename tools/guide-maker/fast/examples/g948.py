import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('n26school','[ภาพประกอบนิทาน เช้าหน้าวิทยาลัย หอในสร้างใหม่ ป้ายไม่มีใบอนุญาต ปฏิทินนับวันปรับ โทนส้มอิฐกับฟ้าหม่น แสงเช้า] อาคารหอ ป้ายเตือน ปฏิทินวัน ใบปรับ ลูกเต่า ชายจริงจัง (น้องม้วนขวา)',
 [bg('v62','#ffedd5','#e2e8f0','#a8a29e'), '<g transform="translate(280 62)"><rect width="46" height="66" fill="#fff" stroke="#c2410c" stroke-width="2"/>'+''.join(f'<rect x="{6+(i%3)*13}" y="{8+(i//3)*13}" width="9" height="8" fill="#fed7aa"/>' for i in range(12))+'</g>', DAYRING(240,92,'1หมื่น','/วัน',.5,'#c2410c',9), TURTLE(214,148,.3),
  LETTER(122,132,'หอในไม่มีใบอนุญาต',['ปรับ ≤ 1 แสน + วันละ 1 หมื่น (ม.81)'],'#c2410c',140,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,852,'#fff',.45), vignette('v62')]+person('M',60,'#f97316','#d8a882','firm',glasses=True))
o+=P('n26name','[ภาพประกอบนิทาน บ่ายหน้าตึกแถว ป้ายหอพักหญิงถูกขีดฆ่า ปฏิทิน 30 วัน ใบอนุญาตเก่าปี 2507 โทนชมพูกุหลาบกับครีม แสงบ่าย] ป้ายหอพักถูกขีด ปฏิทิน 30 วัน ใบอนุญาตเก่า กุญแจ ลูกหมู หญิงดีใจ (น้องม้วนซ้าย)',
 [bg('v63','#ffe4e6','#fefce8','#a8a29e'), SIGN(222,70,52,'หอพักหญิง','#be123c','#fff',8), '<path d="M220 70l56 22" stroke="#dc2626" stroke-width="3"/>', doc(232,100,'ใบอนุญาต 2507','#92400e',-4,48,30), DAYRING(306,104,'30','วัน',.5,'#be123c',14), PIGLET(170,142,.34),
  LETTER(56,64,'ป้ายหอพักแต่ไม่มีใบ',['ต้องเลิกใช้คำว่าหอพัก (ม.101)','หอเดิมยื่นขอใน 30 วัน (ม.100)','ใบปี 2507 ใช้จนหมดอายุ'],'#be123c',140,-2,1,12),
  FLOOR('#881337',.05), DUST(7,853,'#fff',.4), vignette('v63')]+person('W',318,'#f43f5e','#e8b88f','joy'))
o+=P('n26appeal','[ภาพประกอบนิทาน เย็นที่ศาลากลางจังหวัด แฟ้มอุทธรณ์ ตราประทับเป็นที่สุด กระเป๋าเอกสาร โทนน้ำเงินเข้มกับทอง แสงเย็น] ศาลากลาง แฟ้ม ตราประทับ กระเป๋าเอกสาร ลูกโคอาล่า ชายครุ่นคิด (น้องม้วนกลาง)',
 [bg('v64','#e0e7ff','#fef3c7','#a8a29e'), COURTHOUSE(252,66,.55), seal(234,120,'#1e3a8a','ที่สุด'), KOALA(330,96,.28),
  STEPCARD(10,84,'1','อุทธรณ์คำสั่ง','รมว./ผู้ว่าฯ วินิจฉัย','#1e3a8a',ICON('pen','#1e3a8a')), ARROW(70,102,'#1e3a8a'),
  STEPCARD(80,84,'2','คำวินิจฉัย','เป็นที่สุด (ม.75)','#ca8a04',ICON('shield','#ca8a04')),
  NOTEBAR(10,128,'ผู้เช่าเก็บสัญญา ใบเสร็จ เงินประกัน','#1e3a8a',130,-2),
  FLOOR('#1e1b4b',.05), DUST(7,854,'#fff',.45), vignette('v64')]+person('M',292,'#4f46e5','#c99a74','hmm'))
open('/home/claude/work/s948.js','w').write(o)
