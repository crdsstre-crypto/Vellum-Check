import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o29key','[ภาพประกอบนิทาน เช้าที่คันนาเขียวขจี ซองเงินกินเปล่าถูกขีดฆ่า สัญญาเช่านา หมวกงอบ โทนเขียวใบข้าวกับเหลืองทอง แสงเช้า] คันนา ซองเงิน สัญญาเช่า หมวกงอบ ลูกวัว หญิงเห็นด้วย (น้องม้วนขวา)',
 [bg('z53','#dcfce7','#fef3c7','#a8a29e'), '<g transform="translate(214 118)">'+''.join(f'<path d="M{i*14} 10q4 -14 8 0" stroke="#16a34a" stroke-width="2" fill="none"/>' for i in range(8))+'</g>', '<g transform="translate(228 74)"><rect width="38" height="22" rx="2" fill="#fde68a" stroke="#a16207" stroke-width="2"/><text x="19" y="15" text-anchor="middle" font-size="8" fill="#a16207" font-family="sans-serif" font-weight="900">กินเปล่า</text><path d="M-4 -4l46 30" stroke="#dc2626" stroke-width="3"/></g>', doc(284,70,'สัญญาเช่านา','#15803d',4,40,44), CALF(330,146,.24),
  LETTER(122,132,'เงินกินเปล่า/จ่ายล่วงหน้า',['ห้ามเรียกนอกค่าเช่า (ม.52)'],'#15803d',134,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,903,'#fff',.45), vignette('z53')]+person('W',60,'#22c55e','#e8b88f','hmm'))
o+=P('o29rent','[ภาพประกอบนิทาน บ่ายนาข้าวน้ำท่วม รวงข้าวจมน้ำ ประกาศท้องที่เสียหาย กราฟผลผลิต 1/3 โทนฟ้าน้ำขุ่นกับเขียว แสงบ่ายครึ้ม] นาน้ำท่วม ประกาศ กราฟผลผลิต รองเท้าบูท ลูกเต่า ชายครุ่นคิด (น้องม้วนซ้าย)',
 [bg('z54','#cffafe','#dcfce7','#78716c'), '<g transform="translate(214 108)"><rect width="110" height="24" fill="#67e8f9" opacity=".7"/>'+''.join(f'<path d="M{8+i*14} 4v-14" stroke="#65a30d" stroke-width="2"/>' for i in range(7))+'</g>', doc(240,66,'ท้องที่เสียหาย','#0e7490',-3,52,34), SIGN(300,80,30,'< 1/3','#dc2626','#fff',9), TURTLE(170,146,.26),
  LETTER(56,64,'ขึ้นค่าเช่า/นาล่ม',['ค่าเช่า ≤ อัตราขั้นสูง (ม.40)','ภัยธรรมชาติ ลด/งด (ม.42)','ผลผลิต < 1/3 เก็บไม่ได้ (ม.43)'],'#0e7490',138,-2,1,12),
  FLOOR('#164e63',.05), DUST(7,904,'#fff',.4), vignette('z54')]+person('M',318,'#06b6d4','#d8a882','think',glasses=True))
o+=P('o29end','[ภาพประกอบนิทาน เย็นที่ศาลาประชุม คชก.ตำบล โต๊ะกรรมการ หนังสืออุทธรณ์ ปฏิทิน 30 วัน โทนส้มอิฐกับม่วงอ่อน แสงเย็น] โต๊ะกรรมการ หนังสืออุทธรณ์ ปฏิทิน 30 วัน ใบข้าว ลูกแกะ หญิงสงบ (น้องม้วนกลาง)',
 [bg('z55','#ffedd5','#ede9fe','#a8a29e'), '<g transform="translate(220 104)"><rect width="74" height="20" rx="3" fill="#c2410c"/>'+''.join(f'<circle cx="{12+i*25}" cy="-8" r="7" fill="#e8b88f"/>' for i in range(3))+'</g>', DAYRING(306,80,'30','วัน',.5,'#c2410c',14), LAMB(330,146,.24),
  STEPCARD(10,84,'1','ไล่กลางสัญญา','ต้องเข้าเหตุ ม.31','#c2410c',ICON('shield','#c2410c')), ARROW(70,102,'#c2410c'),
  STEPCARD(80,84,'2','ไม่พอใจ คชก.','อุทธรณ์ใน 30 วัน','#6d28d9',ICON('clock','#6d28d9')),
  NOTEBAR(10,128,'เปลี่ยนเจ้าของนาไม่ใช่เหตุเลิกเช่า','#c2410c',134,-2),
  FLOOR('#7c2d12',.05), DUST(7,905,'#fff',.45), vignette('z55')]+person('W',292,'#f97316','#e8b88f','calm'))
open('/home/claude/work/s965.js','w').write(o)
