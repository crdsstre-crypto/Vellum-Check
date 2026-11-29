import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o26rate','[ภาพประกอบนิทาน เช้าที่บ้านคุณป้า กรมธรรม์บนโต๊ะ จดหมายแจ้งขึ้นเบี้ย ตราเห็นชอบ ร่มคุ้มครอง โทนเขียวมิ้นต์กับชมพูอ่อน แสงเช้า] กรมธรรม์ จดหมายขึ้นเบี้ย ตราเห็นชอบ ร่ม ลูกกระต่าย หญิงยิ้ม (น้องม้วนขวา)',
 [bg('v68','#d1fae5','#ffe4e6','#a8a29e'), doc(222,76,'กรมธรรม์','#047857',-4,42,50), '<g transform="translate(300 66)"><path d="M-26 18a26 18 0 0 1 52 0z" fill="#34d399"/><path d="M0 18v26a4 4 0 0 1 -8 0" stroke="#047857" stroke-width="2.4" fill="none"/></g>', seal(296,122,'#047857','เห็นชอบ'), RABBIT(214,148,.28),
  LETTER(122,132,'บริษัทแจ้งขึ้นเบี้ย',['อัตราใหม่ไม่กระทบกรมธรรม์เดิม (ม.30)'],'#047857',138,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,858,'#fff',.45), vignette('v68')]+person('W',60,'#10b981','#e8b88f','smile'))
o+=P('o26agent','[ภาพประกอบนิทาน บ่ายที่ร้านกาแฟ ตัวแทนประกันยื่นโบรชัวร์เขียนว่าเงินฝาก ซองเงินสด แว่นขยายส่องตัวหนังสือเล็ก โทนส้มพีชกับน้ำเงิน แสงบ่าย] โบรชัวร์ ซองเงินสด แว่นขยาย แก้วกาแฟ ลูกฮิปโป ชายจดจ่อ (น้องม้วนซ้าย)',
 [bg('v69','#ffedd5','#dbeafe','#a8a29e'), doc(222,72,'เงินฝาก?','#1d4ed8',-6,42,50), '<g transform="translate(276 110)"><rect width="30" height="18" rx="2" fill="#fde68a" stroke="#a16207" stroke-width="2"/><text x="15" y="13" text-anchor="middle" font-size="9" fill="#a16207" font-family="sans-serif" font-weight="900">฿</text></g>', cup(306,122,'#fff','#92400e'), HIPPO(170,148,.24),
  LETTER(56,64,'ตัวแทนขายไม่ตรงปก',['ต้องเปิดเผยข้อมูลกรมธรรม์ (ม.79/1)','รับ/ส่งเบี้ยมีกติกา','นายทะเบียนตรวจได้ (ม.80)'],'#1d4ed8',138,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,859,'#fff',.4), vignette('v69')]+person('M',318,'#3b82f6','#d8a882','focus',glasses=True))
o+=P('o26revoke','[ภาพประกอบนิทาน เย็นที่สำนักงานกำกับประกันภัย บัตรตัวแทนถูกขีดฆ่า แฟ้มร้องเรียน ปฏิทิน 30 วัน โทนม่วงเข้มกับทอง แสงเย็น] บัตรตัวแทน แฟ้มร้องเรียน ปฏิทิน 30 วัน ตราประทับ ลูกนาก หญิงภูมิใจ (น้องม้วนกลาง)',
 [bg('v70','#ede9fe','#fef3c7','#a8a29e'), '<g transform="translate(222 80)"><rect width="50" height="32" rx="4" fill="#fff" stroke="#6d28d9" stroke-width="2"/><circle cx="12" cy="16" r="7" fill="#c4b5fd"/><path d="M24 10h20M24 18h16" stroke="#ddd6fe" stroke-width="3"/><path d="M-4 -4l58 40" stroke="#dc2626" stroke-width="3"/></g>', DAYRING(300,100,'30','วัน',.5,'#6d28d9',14), OTTER(330,146,.28),
  STEPCARD(10,84,'1','ก่อความเสียหาย','เพิกถอนใบอนุญาต','#6d28d9',ICON('shield','#6d28d9')), ARROW(70,102,'#6d28d9'),
  STEPCARD(80,84,'2','ตัวแทนอุทธรณ์','30 วัน / ตัดสิน 60 วัน','#ca8a04',ICON('clock','#ca8a04')),
  NOTEBAR(10,128,'ร้องเรียน คปภ. พร้อมแชท/คลิปเสียง','#6d28d9',134,-2),
  FLOOR('#4c1d95',.05), DUST(7,860,'#fff',.45), vignette('v70')]+person('W',292,'#8b5cf6','#e8b88f','proud'))
open('/home/claude/work/s950.js','w').write(o)
