import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o31improve','[ภาพประกอบนิทาน เช้าที่นาข้าว ฝายเล็กกั้นน้ำ คูส่งน้ำใหม่ จอบ ใบเสร็จค่าแรง โทนเขียวใบข้าวกับฟ้า แสงเช้า] ฝาย คูส่งน้ำ จอบ ใบเสร็จ ลูกบีเวอร์ ชายสงบ (น้องม้วนขวา)',
 [bg('b53','#dcfce7','#dbeafe','#a8a29e'), '<g transform="translate(214 108)"><rect width="110" height="10" fill="#60a5fa" opacity=".7"/><rect x="50" y="-10" width="12" height="24" fill="#a8a29e"/></g><g transform="translate(296 70)"><path d="M0 0v40" stroke="#78350f" stroke-width="3"/><path d="M-6 40h12l-6 10z" fill="#475569"/></g>', doc(232,70,'ใบเสร็จ','#15803d',-4,32,32), BEAVER(330,148,.2),
  LETTER(122,132,'ลงทุนขุดคูทำฝาย',['คชก.เห็นชอบ ขอชดเชยได้ (ม.48 ม.50)'],'#15803d',134,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,933,'#fff',.45), vignette('b53')]+person('M',60,'#22c55e','#d8a882','calm',glasses=True))
o+=P('o31crop','[ภาพประกอบนิทาน บ่ายคันนาหลังเก็บเกี่ยว แปลงถั่วเขียว ปลาในคู สัญญาเขียนข้าวหอมมะลิ โทนเหลืองฟางกับเขียว แสงบ่าย] แปลงถั่ว ปลาในคู สัญญา หมวกงอบ ลูกเป็ด หญิงดีใจ (น้องม้วนซ้าย)',
 [bg('b54','#fef3c7','#dcfce7','#a8a29e'), '<g transform="translate(222 112)">'+''.join(f'<circle cx="{6+i*10}" cy="6" r="4" fill="#4ade80"/>' for i in range(6))+'</g><g transform="translate(284 116)"><rect width="40" height="12" fill="#67e8f9" opacity=".8"/><path d="M10 6q4 -4 8 0q-4 4 -8 0z" fill="#f97316"/></g>', doc(240,66,'ข้าวหอมมะลิเท่านั้น','#a16207',-3,56,34), DUCK(170,146,.24),
  LETTER(56,64,'ปลูกถั่ว/เลี้ยงปลา',['ข้อจำกัดพืชไม่ผูกพัน (ม.45)','พืชอายุสั้น/เลี้ยงปลาได้ (ม.47)','ห้ามเปลี่ยนสภาพนา'],'#a16207',138,-2,1,12),
  FLOOR('#713f12',.05), DUST(7,934,'#fff',.4), vignette('b54')]+person('W',318,'#eab308','#e8b88f','joy'))
o+=P('o31buy','[ภาพประกอบนิทาน เย็นหน้าที่ว่าการอำเภอ โฉนดนาถูกโอน ปฏิทิน 2 ปี 3 ปี นาร้างหญ้าขึ้น โทนน้ำตาลดินกับม่วงอ่อน แสงเย็น] โฉนด ปฏิทิน 2/3 ปี นาร้าง ป้ายขาย ลูกวัว หญิงสงบ (น้องม้วนกลาง)',
 [bg('b55','#f5e6d3','#ede9fe','#a8a29e'), doc(222,70,'โฉนดนา','#92400e',-3,40,44), DAYRING(286,84,'2-3','ปี',.5,'#6d28d9',12), '<g transform="translate(260 120)">'+''.join(f'<path d="M{i*8} 10l3 -12l3 12" stroke="#a3a3a3" stroke-width="2" fill="none"/>' for i in range(6))+'</g>', CALF(330,148,.2),
  STEPCARD(10,84,'1','แอบขายนา','ผู้เช่าซื้อคืนได้ (ม.54)','#92400e',ICON('pen','#92400e')), ARROW(70,102,'#92400e'),
  STEPCARD(80,84,'2','นาทิ้งร้าง','ต้องให้เช่า (ม.55)','#6d28d9',ICON('shield','#6d28d9')),
  NOTEBAR(10,128,'ใช้สิทธิซื้อใน 2 ปีนับแต่รู้ / 3 ปีนับแต่โอน','#92400e',140,-2),
  FLOOR('#78350f',.05), DUST(7,935,'#fff',.45), vignette('b55')]+person('W',292,'#d97706','#e8b88f','calm'))
open('/home/claude/work/s975.js','w').write(o)
