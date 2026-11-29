import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('b25rep','[ภาพประกอบนิทาน เช้าในบ้านไม้สองชั้น ผังครอบครัวสามรุ่น ลูกศรจากพ่อไปหาหลาน กล่องของขวัญมรดก โทนเหลืองมะนาวกับม่วงอ่อน แสงเช้า] ผังครอบครัว ลูกศร กล่องของขวัญ กรอบรูป ลูกกระต่าย หญิงตื่นตัว (น้องม้วนขวา)',
 [bg('v44','#fef9c3','#ede9fe','#a8a29e'), '<g transform="translate(222 68)"><rect width="78" height="60" rx="3" fill="#fff" stroke="#7c3aed"/><circle cx="39" cy="12" r="6" fill="#7c3aed"/><circle cx="20" cy="30" r="5" fill="#94a3b8"/><path d="M15 25l10 10M25 25l-10 10" stroke="#dc2626" stroke-width="1.6"/><circle cx="58" cy="30" r="5" fill="#a78bfa"/><circle cx="20" cy="50" r="5" fill="#facc15"/><path d="M39 18L20 25M39 18L58 25" stroke="#475569"/><path d="M20 35v10" stroke="#ca8a04" stroke-width="2.4"/></g>', box(306,112,24,22,'#fde68a','#a16207'), RABBIT(214,146,.3),
  LETTER(122,132,'พ่อตายก่อนปู่',['หลานรับแทนที่ได้ (ม.1643)'],'#7c3aed',126,-2,1,12),
  FLOOR('#4c1d95',.05), DUST(7,834,'#fff',.45), vignette('v44')]+person('W',60,'#8b5cf6','#e8b88f','alert'))
o+=P('b25funeral','[ภาพประกอบนิทาน บ่ายที่ศาลาวัด พวงหรีด กระดิ่ง ใบเสร็จค่าทำศพยาว โทนขาวนวลกับเขียวหยก แสงบ่ายสงบ] พวงหรีด กระดิ่ง ใบเสร็จ ธูปเทียน ลูกนกฮูก ชายตกใจ (น้องม้วนซ้าย)',
 [bg('v45','#f0fdf4','#f5f5f4','#a8a29e'), '<g transform="translate(228 76)"><circle r="20" fill="none" stroke="#15803d" stroke-width="6" stroke-dasharray="4 3" transform="translate(20 20)"/><circle cx="20" cy="20" r="8" fill="#fff"/></g><g transform="translate(276 72)"><path d="M0 0h30v58l-5 -4l-5 4l-5 -4l-5 4l-5 -4l-5 4z" fill="#fff" stroke="#15803d" stroke-width="2"/></g>', OWL(170,140,.3),
  LETTER(56,64,'ใครต้องจัดงานศพ',['ผู้จัดการมรดก/ได้มากสุด (ม.1649)','ค่าทำศพมีบุริมสิทธิ (ม.1650)','ตามสมควรแก่ฐานะ'],'#15803d',136,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,835,'#fff',.4), vignette('v45')]+person('M',318,'#22c55e','#d8a882','shock',glasses=True))
o+=P('b25insure','[ภาพประกอบนิทาน เย็นในบริษัทประกัน ร่มคุ้มครองเหนือกรมธรรม์ ป้ายผู้รับประโยชน์ สมุดบัญชี โทนชมพูกุหลาบกับฟ้า แสงเย็น] ร่ม กรมธรรม์ ป้ายผู้รับประโยชน์ สมุดบัญชี ลูกหมี หญิงหัวเราะ (น้องม้วนกลาง)',
 [bg('v46','#ffe4e6','#e0f2fe','#a8a29e'), '<g transform="translate(250 68)"><path d="M-30 20a30 20 0 0 1 60 0z" fill="#fb7185"/><path d="M0 20v30a5 5 0 0 1 -10 0" stroke="#be123c" stroke-width="2.4" fill="none"/></g>', doc(232,98,'กรมธรรม์','#be123c',-3,40,34), PANDA(330,146,.3),
  STEPCARD(10,84,'1','คู่สมรสผู้รับประโยชน์','ได้ทั้งหมด (ม.1637)','#be123c',ICON('shield','#be123c')), ARROW(70,102,'#be123c'),
  STEPCARD(80,84,'2','คนสาบสูญ','รับแทนที่ได้ (ม.1640)','#0369a1',ICON('clock','#0369a1')),
  NOTEBAR(10,128,'คืนเบี้ยส่วนที่เกินฐานะ ไม่เกินเงินที่ได้','#be123c',136,-2),
  FLOOR('#881337',.05), DUST(7,836,'#fff',.45), vignette('v46')]+person('W',292,'#f43f5e','#e8b88f','laugh'))
open('/home/claude/work/s942.js','w').write(o)
