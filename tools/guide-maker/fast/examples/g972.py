import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('b31notice','[ภาพประกอบนิทาน เช้าหน้าสาขาสถาบันการเงิน ประตูกระจกมีประกาศคำสั่งควบคุม เชือกกั้น ป้ายราชกิจจา โทนเทาฟ้ากับแดงเตือน แสงเช้า] ประตูกระจก ประกาศ เชือกกั้น ป้ายราชกิจจา ลูกแพะ หญิงโล่งใจ (น้องม้วนขวา)',
 [bg('b44','#e2e8f0','#fee2e2','#a8a29e'), '<g transform="translate(270 62)"><rect width="56" height="72" fill="#bae6fd" stroke="#475569" stroke-width="2"/><path d="M28 0v72" stroke="#475569"/><rect x="8" y="16" width="20" height="26" fill="#fff" stroke="#b91c1c"/><text x="18" y="30" text-anchor="middle" font-size="5" fill="#b91c1c" font-family="sans-serif" font-weight="900">ควบคุม</text></g>', '<path d="M214 120h50" stroke="#dc2626" stroke-width="3" stroke-dasharray="6 3"/>', GOAT(214,148,.22),
  LETTER(122,132,'เห็นประกาศคำสั่งควบคุม',['ต้องปิดประกาศ+ราชกิจจาฯ (ม.101)'],'#b91c1c',134,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,924,'#fff',.45), vignette('b44')]+person('W',60,'#ef4444','#e8b88f','relief'))
o+=P('b31rate','[ภาพประกอบนิทาน บ่ายในบ้าน สมุดบัญชี ปฏิทินนับ 7 วัน ลูกศรดอกเบี้ยลง ประกาศถึงผู้ฝาก โทนเขียวมิ้นต์กับเหลือง แสงบ่าย] สมุดบัญชี ปฏิทิน 7 วัน ลูกศรลง ประกาศ ลูกหมีแพนด้า ชายดีใจ (น้องม้วนซ้าย)',
 [bg('b45','#d1fae5','#fef9c3','#a8a29e'), DAYRING(240,92,'7','วัน',.55,'#047857',16), '<g transform="translate(282 70)"><path d="M0 0l20 30l20 -10l20 30" stroke="#dc2626" stroke-width="3" fill="none"/><path d="M56 44l4 6l-8 0z" fill="#dc2626"/></g>', PANDA(170,146,.24),
  LETTER(56,64,'ดอกเบี้ยถูกลด',['ลดได้ถ้าสูงเกินสมควร','ประกาศก่อน เริ่มหลัง 7 วัน (ม.105)','สัญญาภาระเกินควร เจรจาได้'],'#047857',138,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,925,'#fff',.4), vignette('b45')]+person('M',318,'#10b981','#d8a882','joy',glasses=True))
o+=P('b31cd','[ภาพประกอบนิทาน เย็นที่โต๊ะคุณป้า บัตรเงินฝากใบใหญ่ แว่นขยายส่องรายการ แม่กุญแจ ตู้เซฟเล็ก โทนทองอ่อนกับน้ำเงิน แสงโคม] บัตรเงินฝาก แว่นขยาย แม่กุญแจ ตู้เซฟ ลูกเต่า หญิงมีหวัง (น้องม้วนกลาง)',
 [bg('b46','#fef3c7','#dbeafe','#a8a29e'), doc(222,72,'บัตรเงินฝาก','#1d4ed8',-3,52,40), '<g transform="translate(290 96)"><rect width="34" height="32" rx="3" fill="#94a3b8"/><circle cx="17" cy="16" r="7" fill="none" stroke="#1e293b" stroke-width="2"/></g>', TURTLE(330,148,.22),
  STEPCARD(10,84,'1','บัตรเงินฝาก','ชื่อ ผู้ออก จังหวัด วันที่','#1d4ed8',ICON('mag','#1d4ed8')), ARROW(70,102,'#1d4ed8'),
  STEPCARD(80,84,'2','วงเงินคุ้มครอง','ถามสถาบันคุ้มครอง','#ca8a04',ICON('shield','#ca8a04')),
  NOTEBAR(10,128,'ระวังคนแอบอ้างรับเรื่องคืนเงินฝาก','#1d4ed8',132,-2),
  FLOOR('#1e3a8a',.05), DUST(7,926,'#fff',.45), vignette('b46')]+person('W',292,'#3b82f6','#e8b88f','hopeful'))
open('/home/claude/work/s972.js','w').write(o)
