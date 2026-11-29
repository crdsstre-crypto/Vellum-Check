import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('w23reg','[ภาพประกอบนิทาน เช้าในห้องประชุมสหภาพ คำสั่งนายทะเบียนบนโต๊ะ ปฏิทินวง 15 วัน ธงสหภาพ โทนแดงอิฐกับครีม แสงเช้า] คำสั่งนายทะเบียน ปฏิทิน 15 วัน ธงสหภาพ บีเวอร์ ชายสงบ (น้องม้วนขวา)',
 [bg('u41','#fee2e2','#fef9c3','#a8a29e'), doc(222,76,'คำสั่งออก','#b91c1c'), '<g transform="translate(290 66)"><path d="M0 0v60" stroke="#78350f" stroke-width="3"/><path d="M2 2h34l-8 10l8 10h-34z" fill="#dc2626"/></g>', DAYRING(316,118,'15','วัน',.5,'#b91c1c',14), BEAVER(214,146,.32),
  LETTER(122,130,'โดนคำสั่ง ม.106',['อุทธรณ์ต่อรัฐมนตรีใน 15 วัน (ม.107)'],'#b91c1c',130,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,801,'#fff',.45), vignette('u41')]+person('M',60,'#ef4444','#d8a882','calm',glasses=True))
o+=P('w23fed','[ภาพประกอบนิทาน บ่ายลานหน้าโรงงานสองแห่ง ป้ายสหภาพสองป้ายเชื่อมด้วยเชือก โทนน้ำเงินกับเหลืองมัสตาร์ด แสงบ่าย] ป้ายสหภาพ 2 ป้าย เชือกเชื่อม โรงงาน แพนด้า หญิงกังวล (น้องม้วนซ้าย)',
 [bg('u42','#dbeafe','#fef3c7','#a8a29e'), SIGN(222,72,40,'สหภาพ ก','#1d4ed8','#fff',7), SIGN(282,72,40,'สหภาพ ข','#ca8a04','#fff',7), '<path d="M262 82q10 12 20 0" stroke="#475569" stroke-width="2.4" fill="none"/>', PANDA(170,140,.32),
  LETTER(56,64,'อยากรวมพลัง',['≥ 2 สหภาพ → สหพันธ์ (ม.113)','นายจ้างเดียวกัน หรือกิจการเดียวกัน','≥ 15 แห่ง → สภาองค์การลูกจ้าง'],'#1d4ed8',140,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,802,'#fff',.4), vignette('u42')]+person('W',318,'#3b82f6','#e8b88f','worried'))
o+=P('w23member','[ภาพประกอบนิทาน เย็นโต๊ะรับสมัครสมาชิก ใบสมัครกองซ้อน บัตรพนักงาน ป้ายอายุ 15+ โทนเขียวมิ้นต์กับม่วงอ่อน แสงเย็น] ใบสมัคร บัตรพนักงาน ป้าย 15+ กล่อง กระรอก ชายจดจ่อ (น้องม้วนกลาง)',
 [bg('u43','#d1fae5','#ede9fe','#a8a29e'), doc(224,96,'ใบสมัคร','#047857',3,38,44), SIGN(286,72,40,'อายุ 15+','#047857','#fff',8), SQUIRREL(330,140,.32),
  STEPCARD(10,84,'1','รับผิดคุณสมบัติ','ปรับ ≤ 1,000 (ม.149)','#047857',ICON('pen','#047857')), ARROW(70,102,'#047857'),
  STEPCARD(80,84,'2','สมาคมนายจ้าง','ปรับ ≤ 1,000 (ม.145)','#7c3aed',ICON('shield','#7c3aed')),
  NOTEBAR(10,128,'หัวหน้าที่มีอำนาจลงโทษ เป็นสมาชิกไม่ได้','#047857',136,-2),
  FLOOR('#064e3b',.05), DUST(7,803,'#fff',.45), vignette('u43')]+person('M',292,'#10b981','#c99a74','focus'))
open('/home/claude/work/s931.js','w').write(o)
