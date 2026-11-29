import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
T='font-family="sans-serif" font-weight="900"'
o+=P('n39buyback','[ภาพประกอบนิทาน เช้าหน้าบ้านเดี่ยวเก่า ป้ายทรัพย์สินรอการขายของบริษัทประกัน ปฏิทินวง 5 ปี กุญแจบ้าน โทนเขียวอ่อนกับครีม แสงเช้า] บ้าน ป้ายรอการขาย ปฏิทิน กุญแจ ลูกวัว ชายแว่นเศร้า (น้องม้วนขวา)',
 [bg('j47','#dcfce7','#fef9c3','#94a3b8'), '<g transform="translate(226 62)"><path d="M0 28l34 -28l34 28z" fill="#b45309"/><rect x="6" y="28" width="56" height="40" fill="#fde68a" stroke="#92400e" stroke-width="2"/><rect x="26" y="44" width="16" height="24" fill="#92400e"/></g><g transform="translate(300 80)"><path d="M10 0v44" stroke="#475569" stroke-width="3"/><rect width="36" height="22" rx="2" fill="#fff" stroke="#15803d" stroke-width="2"/><text x="18" y="9" text-anchor="middle" font-size="5" fill="#15803d" '+T+'>รอการขาย</text><text x="18" y="18" text-anchor="middle" font-size="5" fill="#334155" '+T+'>บ.ประกัน</text></g>', CALF(214,152,.17),
  LETTER(122,132,'อยากซื้อบ้านเดิมคืน',['บริษัทต้องขายใน 5 ปี (ม.34)','ไม่มีสิทธิก่อน แต่เสนอซื้อได้'],'#15803d',134,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,1047,'#fff',.4), vignette('j47')]+person('M',60,'#22c55e','#d8a882','worried',glasses=True))
o+=P('n39extend','[ภาพประกอบนิทาน บ่ายบ้านพักพนักงานเก่าที่ปิดร้าง ร่มกันฝน ปฏิทินถูกต่อเวลา ตรานายทะเบียน โทนฟ้าหม่นกับชมพูอ่อน แสงบ่าย] บ้านพักร้าง ร่ม ปฏิทินต่อเวลา ตรา ลูกแกะ หญิงร้องไห้ (น้องม้วนซ้าย)',
 [bg('j48','#e0f2fe','#ffe4e6','#a8a29e'), '<g transform="translate(228 90)"><rect width="66" height="42" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>'+''.join(f'<rect x="{6+i*20}" y="10" width="14" height="12" fill="#cbd5e1"/><path d="M{6+i*20} 10l14 12M{20+i*20} 10l-14 12" stroke="#94a3b8"/>' for i in range(3))+'</g><g transform="translate(306 96)"><path d="M0 14q16 -20 32 0z" fill="#f472b6"/><path d="M16 14v24" stroke="#831843" stroke-width="2"/></g>', LAMB(192,150,.17),
  LETTER(56,64,'ครบ 5 ปียังไม่ขาย',['นายทะเบียนขยายเวลาได้ (ม.34)','เลิกใช้ → ขายใน 5 ปี','ร้อง คปภ.ถ้าสงสัย'],'#be185d',138,-2,1,12),
  FLOOR('#831843',.05), DUST(7,1048,'#fff',.4), vignette('j48')]+person('W',318,'#f472b6','#e8b88f','worried'))
o+=P('n39npa','[ภาพประกอบนิทาน เย็นสำนักงานที่ดิน โฉนดวางบนโต๊ะ แว่นขยายส่อง ใบประเมินราคา ถุงเหรียญ โทนส้มอิฐอ่อนกับฟ้า แสงเย็น] โฉนด แว่นขยาย ใบประเมิน ถุงเหรียญ ลูกนกฮูก หญิงโล่งใจ (น้องม้วนกลาง)',
 [bg('j49','#ffedd5','#dbeafe','#a8a29e'), doc(234,86,'โฉนด','#c2410c',-4,40,44), '<g transform="translate(290 104)"><circle r="10" fill="#fff" fill-opacity=".6" stroke="#c2410c" stroke-width="3"/><path d="M7 7l10 10" stroke="#c2410c" stroke-width="4"/></g><g transform="translate(316 112)"><path d="M0 8q10 -14 20 0v14h-20z" fill="#facc15" stroke="#a16207" stroke-width="2"/></g>', OWL(342,150,.18),
  STEPCARD(10,84,'1','ค้นโฉนด','ภาระ/ผู้อยู่อาศัย','#c2410c',ICON('mag','#c2410c')), ARROW(70,102,'#c2410c'),
  STEPCARD(80,84,'2','เสนอซื้อ','เป็นหนังสือ','#0369a1',ICON('pen','#0369a1')),
  NOTEBAR(10,128,'ทรัพย์จากบังคับจำนอง บริษัทต้องจำหน่าย (ม.34)','#c2410c',140,-2),
  FLOOR('#7c2d12',.05), DUST(7,1049,'#fff',.45), vignette('j49')]+person('W',292,'#f97316','#e8b88f','relief'))
open('/home/claude/work/s1013.js','w').write(o)
