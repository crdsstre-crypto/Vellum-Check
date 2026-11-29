import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('b28rate','[ภาพประกอบนิทาน เช้าที่โต๊ะกินข้าว ใบเสร็จหลายใบ ป้าย 10% ขีดเป็น 7% ราชกิจจานุเบกษา เครื่องคิดเลข โทนเหลืองนวลกับน้ำเงิน แสงเช้า] ใบเสร็จ ป้าย 10% เป็น 7% ราชกิจจาฯ เครื่องคิดเลข ลูกกระรอก ชายภูมิใจ (น้องม้วนขวา)',
 [bg('y44','#fef9c3','#dbeafe','#a8a29e'), '<g transform="translate(222 70)"><rect width="50" height="30" rx="4" fill="#fff" stroke="#1d4ed8" stroke-width="2"/><text x="16" y="21" text-anchor="middle" font-size="12" fill="#94a3b8" font-family="sans-serif" font-weight="900" text-decoration="line-through">10%</text><text x="38" y="21" text-anchor="middle" font-size="12" fill="#1d4ed8" font-family="sans-serif" font-weight="900">7%</text></g>', doc(286,84,'พ.ร.ฎ.','#ca8a04',4,36,42), SQUIRREL(214,148,.26),
  LETTER(122,132,'ทำไม 10% แต่จ่าย 7%',['ลดอัตราได้ด้วย พ.ร.ฎ. (ม.80)'],'#1d4ed8',130,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,879,'#fff',.45), vignette('y44')]+person('M',60,'#3b82f6','#d8a882','proud',glasses=True))
o+=P('b28school','[ภาพประกอบนิทาน บ่ายหน้าโรงเรียนกับโรงพยาบาล ใบเสร็จค่าเทอม ตำราเรียน กากบาท VAT โทนเขียวมิ้นต์กับชมพู แสงบ่าย] โรงเรียน โรงพยาบาล ตำรา ป้ายไม่มี VAT ลูกเพนกวิน หญิงครุ่นคิด (น้องม้วนซ้าย)',
 [bg('y45','#d1fae5','#fce7f3','#a8a29e'), '<g transform="translate(222 72)"><path d="M0 18l24 -16l24 16z" fill="#fbbf24"/><rect x="4" y="18" width="40" height="30" fill="#fff" stroke="#047857"/><rect x="18" y="30" width="12" height="18" fill="#a7f3d0"/></g><g transform="translate(282 78)"><rect width="40" height="44" fill="#fff" stroke="#be123c" stroke-width="2"/><rect x="16" y="8" width="8" height="20" fill="#dc2626"/><rect x="10" y="14" width="20" height="8" fill="#dc2626"/></g>', PENGUIN(170,142,.28),
  LETTER(56,64,'ค่าเทอม ค่าหมอ ตำรา',['การศึกษา/รักษาพยาบาล ยกเว้น','ตำรา หนังสือพิมพ์ ยกเว้น','ม.81'],'#047857',134,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,880,'#fff',.4), vignette('y45')]+person('W',318,'#10b981','#e8b88f','hmm'))
o+=P('b28rent','[ภาพประกอบนิทาน เย็นที่ตลาดสดใกล้บ้านเช่า แผงผักผลไม้สด กุญแจห้องเช่า ตั๋วรถทัวร์ โทนส้มพีชกับเขียวใบไม้ แสงเย็น] แผงผัก กุญแจ ตั๋วรถ ถุงผ้า ลูกหมู หญิงจดจ่อ (น้องม้วนกลาง)',
 [bg('y46','#ffedd5','#dcfce7','#a8a29e'), awning(200,350,58,'#16a34a','#fff'), '<g transform="translate(226 104)">'+''.join(f'<circle cx="{8+i*12}" cy="8" r="6" fill="{c}"/>' for i,c in enumerate(['#22c55e','#f97316','#dc2626','#facc15']))+'</g>', doc(290,96,'ตั๋วรถ','#c2410c',6,30,22), PIGLET(330,146,.3),
  STEPCARD(10,84,'1','เช่าบ้าน/ผักสด','ยกเว้น VAT','#16a34a',ICON('coin','#16a34a')), ARROW(70,102,'#16a34a'),
  STEPCARD(80,84,'2','อาหารกระป๋อง','ไม่อยู่ในข้อยกเว้น','#c2410c',ICON('mag','#c2410c')),
  NOTEBAR(10,128,'ขนส่งในประเทศก็ยกเว้น (ม.81)','#16a34a',124,-2),
  FLOOR('#14532d',.05), DUST(7,881,'#fff',.45), vignette('y46')]+person('W',292,'#22c55e','#e8b88f','focus'))
open('/home/claude/work/s957.js','w').write(o)
