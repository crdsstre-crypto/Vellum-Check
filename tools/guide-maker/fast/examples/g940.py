import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o24conflict','[ภาพประกอบนิทาน เช้าในสำนักงานบริษัทอสังหา สัญญาขายบ้านมรดกให้บริษัทตัวเอง ซองเงินใต้โต๊ะ โทนแดงเชอร์รี่กับครีม แสงเช้า] สัญญาขาย ซองเงิน ป้ายบริษัท โต๊ะ กระรอก ชายยิ้ม (น้องม้วนขวา)',
 [bg('u68','#fee2e2','#fefce8','#a8a29e'), doc(222,72,'สัญญาขาย','#b91c1c',-4,44,52), '<g transform="translate(284 112)"><rect width="40" height="24" rx="2" fill="#fde68a" stroke="#a16207" stroke-width="2"/><text x="20" y="16" text-anchor="middle" font-size="10" fill="#a16207" font-family="sans-serif" font-weight="900">฿</text><path d="M-4 -4l48 32" stroke="#dc2626" stroke-width="3"/></g>', SQUIRREL(330,90,.3),
  LETTER(122,132,'ขายมรดกให้ตัวเอง',['ขัดประโยชน์ → ทำไม่ได้ (ม.1722)'],'#b91c1c',130,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,828,'#fff',.45), vignette('u68')]+person('M',60,'#ef4444','#d8a882','smile',glasses=True))
o+=P('o24agent','[ภาพประกอบนิทาน บ่ายที่สำนักงานที่ดิน ใบมอบอำนาจ เพื่อนถือปากกาเซ็นแทน ป้ายค่าจัดการ 10% ถูกขีด โทนฟ้าครามกับเหลืองอ่อน แสงบ่าย] ใบมอบอำนาจ ปากกา ป้าย 10% ม้านั่งรอคิว ลูกหมู หญิงสงบ (น้องม้วนซ้าย)',
 [bg('u69','#e0f2fe','#fef9c3','#a8a29e'), doc(222,72,'มอบอำนาจ','#0369a1',-3,46,54), SIGN(284,86,40,'ค่าจัดการ 10%','#64748b','#fff',6), '<path d="M282 84l44 18" stroke="#dc2626" stroke-width="3"/>', PIGLET(170,142,.34),
  LETTER(56,64,'ให้เพื่อนเซ็นแทน',['ต้องจัดการเอง (ม.1723)','ตัวแทนได้ตามพินัยกรรม/ศาล','ไม่มีบำเหน็จ (ม.1721)'],'#0369a1',132,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(7,829,'#fff',.4), vignette('u69')]+person('W',318,'#0ea5e9','#e8b88f','calm'))
o+=P('o24vote','[ภาพประกอบนิทาน เย็นโต๊ะประชุมครอบครัว สามมือยกโหวต สองต่อหนึ่ง ค้อนศาลเล็กข้างโต๊ะ โทนเขียวมิ้นต์กับชมพูอ่อน แสงโคม] มือยกโหวต ป้าย 2:1 ค้อนศาล แฟ้ม ลูกเป็ด หญิงกังวล (น้องม้วนกลาง)',
 [bg('u70','#d1fae5','#fce7f3','#a8a29e'), ''.join(f'<g transform="translate({224+i*26} {80 if i<2 else 98})"><rect width="12" height="26" rx="5" fill="{"#10b981" if i<2 else "#f43f5e"}"/></g>' for i in range(3)), SIGN(300,76,30,'2 : 1','#047857','#fff',9), DUCK(330,144,.3),
  STEPCARD(10,84,'1','ผู้จัดการหลายคน','เสียงข้างมาก','#047857',ICON('pen','#047857')), ARROW(70,102,'#047857'),
  STEPCARD(80,84,'2','เสียงเท่ากัน','ศาลชี้ขาด (ม.1726)','#be185d',ICON('shield','#be185d')),
  NOTEBAR(10,128,'คนเดียวตัดสินแทนทุกคนไม่ได้','#047857',124,-2),
  FLOOR('#064e3b',.05), DUST(7,830,'#fff',.45), vignette('u70')]+person('W',292,'#10b981','#e8b88f','worried'))
open('/home/claude/work/s940.js','w').write(o)
