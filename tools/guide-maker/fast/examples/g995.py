import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
T='font-family="sans-serif" font-weight="900"'
o+=P('o35benef','[ภาพประกอบนิทาน เช้าโต๊ะหน้าบ้าน กรมธรรม์ประกันชีวิต แบบฟอร์มเปลี่ยนผู้รับประโยชน์ รูปพ่อในกรอบ แว่นขยาย โทนฟ้าพาสเทลกับครีม แสงเช้า] กรมธรรม์ แบบฟอร์ม กรอบรูป แว่นขยาย ลูกกระต่าย ชายแว่นโล่งใจ (น้องม้วนขวา)',
 [bg('f53','#dbeafe','#fef3c7','#94a3b8'), doc(228,60,'กรมธรรม์','#1d4ed8',-5,40,48), doc(270,64,'เปลี่ยนผู้รับ','#1d4ed8',4,40,44), '<g transform="translate(318 66)"><rect width="22" height="26" fill="#fde68a" stroke="#92400e" stroke-width="2"/><circle cx="11" cy="10" r="5" fill="#d8a882"/><path d="M3 24q8 -10 16 0" fill="#64748b"/></g><g transform="translate(300 116)"><circle r="9" fill="#fff" fill-opacity=".6" stroke="#1d4ed8" stroke-width="3"/><path d="M6 6l9 9" stroke="#1d4ed8" stroke-width="4"/></g>', RABBIT(214,152,.18),
  LETTER(122,132,'ผู้รับประโยชน์ไม่ตรง',['บริษัทต้องลงรายการใน 7 วัน (ม.40)','หาหลักฐานการยื่นเปลี่ยน'],'#1d4ed8',134,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,993,'#fff',.4), vignette('f53')]+person('M',60,'#3b82f6','#d8a882','relief',glasses=True))
o+=P('o35inspect','[ภาพประกอบนิทาน บ่ายเคาน์เตอร์บริษัทประกัน สมุดทะเบียนเล่มหนา แถบไฮไลต์เฉพาะบรรทัด ตรารับรองสำเนา ใบเสร็จค่าบริการ โทนเขียวมิ้นต์กับชมพู แสงบ่าย] สมุดทะเบียน ไฮไลต์ ตรารับรอง ใบเสร็จ ลูกแพะ หญิงหัวเราะ (น้องม้วนซ้าย)',
 [bg('f54','#d1fae5','#fce7f3','#a8a29e'), '<g transform="translate(232 94)"><rect width="60" height="40" rx="2" fill="#fff" stroke="#047857" stroke-width="2"/><path d="M30 0v40" stroke="#047857"/>'+''.join(f'<rect x="{4 if i<4 else 34}" y="{6+(i%4)*8}" width="22" height="3" fill="#cbd5e1"/>' for i in range(8))+'<rect x="33" y="21" width="24" height="6" fill="#fde047" opacity=".8"/></g><g transform="translate(306 104)"><circle r="12" fill="none" stroke="#be185d" stroke-width="2.4"/><text y="3" text-anchor="middle" font-size="5.5" fill="#be185d" '+T+'>รับรอง</text></g>', GOAT(192,152,.18),
  LETTER(56,64,'ขอตรวจสมุดทะเบียน',['ตรวจเฉพาะรายการที่เกี่ยวข้อง (ม.42)','ขอสำเนารับรองได้','เสียค่าบริการ'],'#047857',138,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,994,'#fff',.4), vignette('f54')]+person('W',318,'#10b981','#e8b88f','laugh'))
o+=P('o35next','[ภาพประกอบนิทาน เย็นหน้าสำนักงาน คปภ. แฟ้มร้องเรียน ปฏิทินวง 7 วัน สำเนารับรอง โทนม่วงลาเวนเดอร์กับเหลือง แสงเย็น] สำนักงาน แฟ้มร้องเรียน วงวัน 7 ลูกบีเวอร์ หญิงง่วงแต่สู้ (น้องม้วนกลาง)',
 [bg('f55','#ede9fe','#fef9c3','#a8a29e'), '<g transform="translate(232 84)"><rect width="54" height="46" fill="#f5f3ff" stroke="#6d28d9" stroke-width="2"/><path d="M-4 0l31 -12l31 12z" fill="#7c3aed"/><rect x="20" y="22" width="14" height="24" fill="#a78bfa"/></g>', DAYRING(310,96,'7','วัน',.3,'#6d28d9',11), BEAVER(214,152,.17),
  STEPCARD(10,84,'1','ได้สำเนารับรอง','เทียบวันยื่นเปลี่ยน','#6d28d9',ICON('mag','#6d28d9')), ARROW(70,102,'#6d28d9'),
  STEPCARD(80,84,'2','ไม่ลงใน 7 วัน','ร้อง คปภ./ทนาย','#a16207',ICON('shield','#a16207')),
  NOTEBAR(10,128,'แนบ: สำเนารับรอง + หลักฐานยื่น + กรมธรรม์','#6d28d9',140,-2),
  FLOOR('#4c1d95',.05), DUST(7,995,'#fff',.45), vignette('f55')]+person('W',292,'#8b5cf6','#e8b88f','calm'))
open('/home/claude/work/s995.js','w').write(o)
