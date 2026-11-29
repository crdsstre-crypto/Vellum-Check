import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('b27family','[ภาพประกอบนิทาน เช้าที่สำนักงานที่ดิน พ่อยื่นโฉนดบ้านให้ลูก ซองเงินจากแม่ ป้าย 20 ล้าน โทนเขียวใบไม้กับชมพู แสงเช้า] โฉนด ซองเงิน ป้าย 20 ล้าน บ้านจำลอง ลูกกระต่าย ชายภูมิใจ (น้องม้วนขวา)',
 [bg('x44','#dcfce7','#fce7f3','#a8a29e'), doc(222,76,'โฉนด','#15803d',-4,40,46), '<g transform="translate(276 72)"><path d="M0 18l18 -14l18 14z" fill="#86efac"/><rect x="4" y="18" width="28" height="20" fill="#fff" stroke="#15803d"/></g>', SIGN(276,116,48,'≤ 20 ล้าน','#15803d','#fff',7), RABBIT(214,150,.26),
  LETTER(122,132,'เงิน/บ้านจากพ่อแม่',['≤ 20 ล้าน ยกเว้น (ม.42(26)(27))'],'#15803d',132,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,864,'#fff',.45), vignette('x44')]+person('M',60,'#22c55e','#d8a882','proud',glasses=True))
o+=P('b27inherit','[ภาพประกอบนิทาน บ่ายหน้าบ้านยาย รถเก๋งเก่าติดป้ายขาย พินัยกรรมม้วน กล่องของยาย โทนน้ำตาลอ่อนกับฟ้า แสงบ่าย] รถเก่า ป้ายขาย พินัยกรรม กล่องของ ลูกจิ้งจอก หญิงอยากรู้ (น้องม้วนซ้าย)',
 [bg('x45','#f5e6d3','#dbeafe','#a8a29e'), '<g transform="translate(222 98)"><rect y="12" width="64" height="20" rx="6" fill="#94a3b8"/><path d="M10 12l8 -12h24l8 12z" fill="#cbd5e1"/><circle cx="14" cy="34" r="6" fill="#1e293b"/><circle cx="50" cy="34" r="6" fill="#1e293b"/></g>', SCROLL(282,70,'มรดก','#92400e',46), FOX(170,142,.28),
  LETTER(56,64,'มรดกยาย/ขายรถ',['รับมรดก → ยกเว้น (42(10))','ขายสังหาฯ มรดก → ยกเว้น','ซื้อมาค้ากำไรไม่เข้าข้อนี้'],'#92400e',138,-2,1,12),
  FLOOR('#78350f',.05), DUST(7,865,'#fff',.4), vignette('x45')]+person('W',318,'#d97706','#e8b88f','curious'))
o+=P('b27lottery','[ภาพประกอบนิทาน เย็นงานเลี้ยงแต่งงาน ซองงานแต่งกองสูง สลากกินแบ่งถูกรางวัล พวงมาลัย โทนม่วงลาเวนเดอร์กับทอง แสงไฟงาน] ซองงานแต่ง สลาก พวงมาลัย เค้ก ลูกหมู หญิงตื่นตัว (น้องม้วนกลาง)',
 [bg('x46','#ede9fe','#fef3c7','#a8a29e'), ''.join(f'<rect x="{222+i*6}" y="{110-i*8}" width="34" height="20" rx="2" fill="#fff" stroke="#be185d" stroke-width="1.6" transform="rotate({-6+i*4} {239+i*6} {120-i*8})"/>' for i in range(4)), '<g transform="translate(286 80) rotate(8)"><rect width="44" height="24" rx="2" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><text x="22" y="16" text-anchor="middle" font-size="8" fill="#15803d" font-family="sans-serif" font-weight="900">สลาก</text></g>', PIGLET(330,146,.32),
  STEPCARD(10,84,'1','หวยรัฐบาล/กาชาด','ยกเว้น (42(11)(18))','#7c3aed',ICON('coin','#7c3aed')), ARROW(70,102,'#7c3aed'),
  STEPCARD(80,84,'2','ซองตามประเพณี','≤ 10 ล้าน ยกเว้น','#be185d',ICON('shield','#be185d')),
  NOTEBAR(10,128,'ดอกเบี้ยออมทรัพย์ ≤ 10,000/ปี ยกเว้น','#7c3aed',134,-2),
  FLOOR('#4c1d95',.05), DUST(7,866,'#fff',.45), vignette('x46')]+person('W',292,'#8b5cf6','#e8b88f','alert'))
open('/home/claude/work/s952.js','w').write(o)
