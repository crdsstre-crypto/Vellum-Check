import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('w30friend','[ภาพประกอบนิทาน เช้าที่เคาน์เตอร์สาขาธนาคาร จอคอมแสดงยอดบัญชีถูกเบลอ แม่กุญแจ บัตรพนักงาน โทนน้ำเงินกับฟ้าอ่อน แสงเช้า] เคาน์เตอร์ จอเบลอ แม่กุญแจ บัตรพนักงาน ลูกหมีแพนด้า หญิงขยิบตา (น้องม้วนขวา)',
 [bg('a41','#dbeafe','#e0f2fe','#a8a29e'), '<g transform="translate(220 104)"><rect width="76" height="24" rx="3" fill="#1d4ed8"/></g><g transform="translate(240 64)"><rect width="50" height="36" rx="3" fill="#1e293b"/><rect x="4" y="4" width="42" height="26" fill="#94a3b8"/><rect x="18" y="12" width="14" height="12" rx="2" fill="#facc15"/><path d="M21 12v-4a4 4 0 0 1 8 0v4" stroke="#facc15" stroke-width="2" fill="none"/></g>', PANDA(320,148,.24),
  LETTER(122,132,'เพื่อนขอให้เช็กบัญชีแฟน',['พนักงานเปิดเผยความลับ ≤ 1 ปี (ม.155)'],'#1d4ed8',140,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,906,'#fff',.45), vignette('a41')]+person('W',60,'#3b82f6','#e8b88f','wink'))
o+=P('w30audit','[ภาพประกอบนิทาน บ่ายในห้องประชุมผู้ตรวจ แฟ้มงบธนาคาร แว่นขยาย ฟองแชทเล่าต่อถูกขีด โทนเขียวมรกตกับครีม แสงบ่าย] แฟ้มงบ แว่นขยาย ฟองแชทถูกขีด ถ้วยกาแฟ ลูกจิ้งจอก ชายยิ้ม (น้องม้วนซ้าย)',
 [bg('a42','#d1fae5','#fefce8','#a8a29e'), doc(222,72,'งบธนาคาร','#047857',-4,42,50), CHAT(268,66,[('l','รู้ไหมธนาคารนี้')],50,26,'#b91c1c'), '<path d="M266 66l54 28" stroke="#dc2626" stroke-width="3"/>', cup(292,118,'#fff','#92400e'), FOX(170,142,.26),
  LETTER(56,64,'ผู้ตรวจภายนอกเล่าต่อ',['รู้เพราะหน้าที่ ห้ามเปิดเผย','≤ 1 ปี (ม.154)','เก็บเอกสารในระบบมีรหัส'],'#047857',136,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,907,'#fff',.4), vignette('a42')]+person('M',318,'#10b981','#d8a882','smile',glasses=True))
o+=P('w30allowed','[ภาพประกอบนิทาน เย็นที่ฝ่ายกฎหมายธนาคาร หมายศาลมีตราครุฑ ซองเอกสารส่งตำรวจ ตราอนุมัติ โทนม่วงอ่อนกับทอง แสงเย็น] หมายศาล ซองเอกสาร ตราประทับ แฟ้ม ลูกนกฮูก ชายครุ่นคิด (น้องม้วนกลาง)',
 [bg('a43','#ede9fe','#fef3c7','#a8a29e'), doc(222,72,'หมายศาล','#6d28d9',-3,42,50), '<g transform="translate(282 96)"><rect width="40" height="28" rx="2" fill="#fde68a" stroke="#a16207" stroke-width="2"/><path d="M0 0l20 14l20 -14" stroke="#a16207" fill="none" stroke-width="2"/></g>', OWL(330,146,.24),
  STEPCARD(10,84,'1','ตามหมาย/หน้าที่','เปิดเผยได้','#6d28d9',ICON('shield','#6d28d9')), ARROW(70,102,'#6d28d9'),
  STEPCARD(80,84,'2','หน่วยงานกำกับ','เปิดเผยได้','#ca8a04',ICON('pen','#ca8a04')),
  NOTEBAR(10,128,'ส่งผ่านฝ่ายกฎหมาย ช่องทางทางการ','#6d28d9',126,-2),
  FLOOR('#4c1d95',.05), DUST(7,908,'#fff',.45), vignette('a43')]+person('M',292,'#8b5cf6','#c99a74','think'))
open('/home/claude/work/s966.js','w').write(o)
