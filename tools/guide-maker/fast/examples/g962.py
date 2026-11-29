import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('b29tie','[ภาพประกอบนิทาน เช้าที่โต๊ะสินเชื่อธนาคาร สัญญากู้รถ กรมธรรม์ประกันถูกยื่นพ่วง กุญแจรถ โทนน้ำเงินกับเหลืองทอง แสงเช้า] สัญญากู้ กรมธรรม์พ่วง กุญแจรถ ป้ายธนาคาร ลูกแพะ ชายกังวล (น้องม้วนขวา)',
 [bg('z44','#dbeafe','#fef3c7','#a8a29e'), doc(222,76,'สัญญากู้','#1d4ed8',-4,40,46), doc(256,84,'ประกันพ่วง','#ca8a04',6,40,40), '<g transform="translate(304 118)"><circle r="7" fill="none" stroke="#475569" stroke-width="3"/><rect x="5" y="-2" width="18" height="4" fill="#475569"/></g>', GOAT(330,96,.22),
  LETTER(122,132,'บังคับซื้อประกันพ่วง',['ธปท. ออกกติกาคุ้มครองได้ (ม.39)'],'#1d4ed8',132,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,894,'#fff',.45), vignette('z44')]+person('M',60,'#3b82f6','#d8a882','worried',glasses=True))
o+=P('b29fee','[ภาพประกอบนิทาน บ่ายที่บ้าน สมุดบัญชีมีรายการหักค่ารักษาบัญชี กระดิ่งแจ้งเตือน บัตรเครดิต เครื่องคิดเลข โทนเขียวมิ้นต์กับชมพู แสงบ่าย] สมุดบัญชี กระดิ่ง บัตรเครดิต เครื่องคิดเลข ลูกแมว หญิงยิ้ม (น้องม้วนซ้าย)',
 [bg('z45','#d1fae5','#fce7f3','#a8a29e'), doc(222,72,'สมุดบัญชี','#047857',-3,44,50), '<g transform="translate(286 104)"><rect width="38" height="24" rx="3" fill="#f472b6"/><rect y="6" width="38" height="5" fill="#831843"/></g><g transform="translate(296 72)"><path d="M0 16a10 10 0 0 1 20 0v4h-20z" fill="#facc15"/></g>', KITTEN(170,146,.28),
  LETTER(56,64,'ค่าธรรมเนียม/ดอกเบี้ย',['ธปท. กำหนดดอกเบี้ย ค่าบริการ','เบี้ยปรับ (ม.46)','ธนาคารต้องทำตามหลักเกณฑ์ (ม.41)'],'#047857',138,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,895,'#fff',.4), vignette('z45')]+person('W',318,'#10b981','#e8b88f','smile'))
o+=P('b29fine','[ภาพประกอบนิทาน เย็นที่ตึกธนาคารกลาง ใบสั่งปรับธนาคาร ปฏิทินนับวัน ตราประทับ โทนม่วงเข้มกับทอง แสงเย็น] ตึกธนาคารกลาง ใบปรับ ปฏิทิน ตราประทับ ลูกเพนกวิน หญิงขยิบตา (น้องม้วนกลาง)',
 [bg('z46','#ede9fe','#fef3c7','#a8a29e'), COURTHOUSE(252,66,.55), doc(222,104,'ปรับ 5 แสน','#6d28d9',-4,46,28), PENGUIN(330,146,.26),
  STEPCARD(10,84,'1','ธนาคารฝ่าฝืน','ปรับ ≤ 5 แสน','#6d28d9',ICON('shield','#6d28d9')), ARROW(70,102,'#6d28d9'),
  STEPCARD(80,84,'2','ยังไม่แก้','+ วันละ ≤ 5 พัน','#ca8a04',ICON('clock','#ca8a04')),
  NOTEBAR(10,128,'ร้องธนาคารก่อน แล้วไป ธปท.','#6d28d9',124,-2),
  FLOOR('#4c1d95',.05), DUST(7,896,'#fff',.45), vignette('z46')]+person('W',292,'#8b5cf6','#e8b88f','wink'))
open('/home/claude/work/s962.js','w').write(o)
