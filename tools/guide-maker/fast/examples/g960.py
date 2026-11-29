import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o28agent','[ภาพประกอบนิทาน เช้าบ้านคุณลุง ซองเงินสดค่าเบี้ย ใบรับเงินเขียนมือ คอมพิวเตอร์ขึ้นไม่พบกรมธรรม์ โทนน้ำตาลอ่อนกับฟ้า แสงเช้า] ซองเงิน ใบรับเขียนมือ จอไม่พบข้อมูล แว่นตา ลูกเต่า ชายจริงจัง (น้องม้วนขวา)',
 [bg('y53','#f5e6d3','#dbeafe','#a8a29e'), '<g transform="translate(276 66)"><rect width="56" height="38" rx="3" fill="#1e293b"/><rect x="4" y="4" width="48" height="28" fill="#fee2e2"/><text x="28" y="22" text-anchor="middle" font-size="6" fill="#b91c1c" font-family="sans-serif" font-weight="900">ไม่พบกรมธรรม์</text><rect x="20" y="38" width="16" height="6" fill="#475569"/></g><g transform="translate(222 100)"><rect width="38" height="22" rx="2" fill="#fde68a" stroke="#a16207" stroke-width="2"/><text x="19" y="15" text-anchor="middle" font-size="10" fill="#a16207" font-family="sans-serif" font-weight="900">฿</text></g>', TURTLE(214,150,.24),
  LETTER(122,132,'ตัวแทนเก็บเบี้ยไว้เอง',['หลอกไม่ทำสัญญา ≤ 3 ปี (ม.114/3)'],'#92400e',134,-2,1,12),
  FLOOR('#78350f',.05), DUST(7,888,'#fff',.45), vignette('y53')]+person('M',60,'#d97706','#d8a882','firm',glasses=True))
o+=P('o28claim','[ภาพประกอบนิทาน บ่ายที่ร้านถ่ายเอกสาร ใบรับรองแพทย์ปลอมมีตราประทับเพี้ยน แว่นขยาย แบบฟอร์มเคลม โทนชมพูอ่อนกับเขียวเซจ แสงบ่าย] ใบรับรองแพทย์ ตราเพี้ยน แว่นขยาย แบบฟอร์มเคลม ลูกแมว หญิงดีใจ (น้องม้วนซ้าย)',
 [bg('y54','#fce7f3','#dcfce7','#a8a29e'), doc(222,72,'ใบรับรองแพทย์','#be185d',-4,46,50), seal(290,110,'#be185d','?'), KITTEN(170,146,.28),
  LETTER(56,64,'เคลมด้วยใบแพทย์ปลอม',['เคลมโดยทุจริต ≤ 3 ปี','ผู้ช่วยทำเอกสารโทษเท่ากัน','ม.114/4'],'#be185d',134,-2,1,12),
  FLOOR('#831843',.05), DUST(7,889,'#fff',.4), vignette('y54')]+person('W',318,'#ec4899','#e8b88f','joy'))
o+=P('o28bribe','[ภาพประกอบนิทาน เย็นในบริษัทประกัน ซองเงินยื่นใต้โต๊ะถูกขีดฆ่า ตราอนุมัติเคลม ห้องเปรียบเทียบปรับ โทนม่วงเข้มกับทอง แสงเย็น] ซองเงินใต้โต๊ะ ตราอนุมัติ โต๊ะกรรมการ 3 ที่ ลูกแพนด้า ชายลังเล (น้องม้วนกลาง)',
 [bg('y55','#ede9fe','#fef3c7','#a8a29e'), '<g transform="translate(220 104)"><rect width="74" height="18" rx="3" fill="#6d28d9"/><rect x="10" y="20" width="30" height="16" rx="2" fill="#fde68a" stroke="#a16207"/><path d="M6 16l40 26" stroke="#dc2626" stroke-width="3"/></g>', seal(300,84,'#6d28d9','อนุมัติ'), PANDA(330,148,.24),
  STEPCARD(10,84,'1','ให้/รับใต้โต๊ะ','≤ 5 ปี (ม.114/5)','#6d28d9',ICON('shield','#6d28d9')), ARROW(70,102,'#6d28d9'),
  STEPCARD(80,84,'2','เปรียบเทียบปรับ','กรรมการ 3 คน','#ca8a04',ICON('pen','#ca8a04')),
  NOTEBAR(10,128,'จ่ายเบี้ยเข้าบัญชีบริษัทโดยตรง','#6d28d9',126,-2),
  FLOOR('#4c1d95',.05), DUST(7,890,'#fff',.45), vignette('y55')]+person('M',292,'#8b5cf6','#c99a74','hmm'))
open('/home/claude/work/s960.js','w').write(o)
