import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('b30what','[ภาพประกอบนิทาน เช้าหน้าโครงการคอนโดสร้างค้าง เครนหยุด ป้ายฟื้นฟูกิจการ แฟ้มแผน โทนส้มอิฐกับเทาฟ้า แสงเช้า] คอนโดสร้างค้าง เครน ป้ายฟื้นฟู แฟ้มแผน ลูกบีเวอร์ หญิงหัวเราะ (น้องม้วนขวา)',
 [bg('a44','#ffedd5','#e2e8f0','#a8a29e'), '<g transform="translate(278 62)"><rect width="40" height="70" fill="#cbd5e1" stroke="#64748b"/>'+''.join(f'<rect x="{6+(i%2)*16}" y="{8+(i//2)*14}" width="10" height="8" fill="#94a3b8"/>' for i in range(8))+'<path d="M44 0v70M44 6h30" stroke="#f59e0b" stroke-width="3"/></g>', doc(222,86,'แผนฟื้นฟู','#c2410c',-5,42,44), BEAVER(214,150,.22),
  LETTER(122,132,'ฟื้นฟูกิจการคืออะไร',['ศาลสั่ง + แผน + ผู้บริหารแผน (ม.90/1)'],'#c2410c',136,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,909,'#fff',.45), vignette('a44')]+person('W',60,'#f97316','#e8b88f','laugh'))
o+=P('b30who','[ภาพประกอบนิทาน บ่ายที่ศาลล้มละลาย เจ้าหนี้รายเล็กถือคำร้อง แฟ้มสัญญาจองคอนโด โทนเขียวมิ้นต์กับม่วงอ่อน แสงบ่าย] อาคารศาล คำร้อง แฟ้มสัญญา ใบเสร็จดาวน์ ลูกกระต่าย ชายโล่งใจ (น้องม้วนซ้าย)',
 [bg('a45','#d1fae5','#ede9fe','#a8a29e'), COURTHOUSE(252,64,.5), doc(222,104,'คำร้อง','#047857',-4,36,30), RABBIT(170,146,.26),
  LETTER(56,64,'ใครยื่นขอได้',['เจ้าหนี้ ลูกหนี้ หน่วยงานรัฐ','แม้ถูกฟ้องล้มละลายแล้ว (ม.90/2)','ยื่นขอรับชำระหนี้ให้ทัน'],'#047857',136,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,910,'#fff',.4), vignette('a45')]+person('M',318,'#10b981','#d8a882','relief',glasses=True))
o+=P('b30equal','[ภาพประกอบนิทาน เย็นที่ห้องประชุมเจ้าหนี้ ตาชั่งสองข้างเท่ากัน กองเหรียญเท่ากัน หุ้นกู้ด้อยสิทธิอยู่ท้ายแถว โทนน้ำเงินกับเหลือง แสงเย็น] ตาชั่ง กองเหรียญ ใบหุ้นกู้ แถวคิว ลูกเป็ด หญิงจดจ่อ (น้องม้วนกลาง)',
 [bg('a46','#dbeafe','#fef9c3','#a8a29e'), JSCALE(250,84,0,'#1d4ed8','',''), coins(232,130,3), coins(272,130,3), doc(300,96,'หุ้นกู้ด้อย','#ca8a04',6,30,32), DUCK(330,148,.24),
  STEPCARD(10,84,'1','กลุ่มเดียวกัน','ต้องเท่าเทียม','#1d4ed8',ICON('shield','#1d4ed8')), ARROW(70,102,'#1d4ed8'),
  STEPCARD(80,84,'2','หนี้ด้อยสิทธิ','ได้ตามสิทธิที่ตกลง','#ca8a04',ICON('coin','#ca8a04')),
  NOTEBAR(10,128,'อย่าเซ็นยินยอมรับน้อยกว่าโดยไม่อ่าน','#1d4ed8',132,-2),
  FLOOR('#1e3a8a',.05), DUST(7,911,'#fff',.45), vignette('a46')]+person('W',292,'#3b82f6','#e8b88f','focus'))
open('/home/claude/work/s967.js','w').write(o)
