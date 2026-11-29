import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o25mediate','[ภาพประกอบนิทาน เช้าที่ศูนย์ไกล่เกลี่ยอำเภอ โต๊ะกลม สองฝ่ายนั่งตรงข้าม แบบครัวกางบนโต๊ะ มือจับกัน โทนเขียวเซจกับพีช แสงเช้า] โต๊ะกลม แบบครัว มือจับกัน ต้นไม้ ลูกโคอาล่า ชายโล่งใจ (น้องม้วนขวา)',
 [bg('v53','#dcfce7','#ffedd5','#a8a29e'), '<g transform="translate(216 100)"><ellipse cx="50" cy="12" rx="52" ry="12" fill="#a3e635" stroke="#4d7c0f" stroke-width="2"/><rect x="30" y="2" width="40" height="18" rx="2" fill="#fff" stroke="#4d7c0f" transform="rotate(-4 50 10)"/></g><g transform="translate(266 72)"><path d="M0 10h14l6 -6l6 6h14" stroke="#c2410c" stroke-width="5" fill="none" stroke-linecap="round"/></g>', KOALA(330,92,.28),
  LETTER(122,132,'ผู้ไกล่เกลี่ยตัดสินไหม',['ช่วยให้เข้าใจ ผ่อนปรน (ม.25)'],'#4d7c0f',128,-2,1,12),
  FLOOR('#365314',.05), DUST(7,843,'#fff',.45), vignette('v53')]+person('M',60,'#65a30d','#d8a882','relief',glasses=True))
o+=P('o25appeal','[ภาพประกอบนิทาน บ่ายหน้าศาลอุทธรณ์ ป้ายแผนกคดีผู้บริโภค ใบเสร็จค่าใช้จ่าย ฟองคำถาม โทนน้ำเงินกับชมพูอ่อน แสงบ่าย] อาคารศาล ป้ายแผนก ใบเสร็จ ฟองแชท ลูกเต่า หญิงลังเล (น้องม้วนซ้าย)',
 [bg('v54','#dbeafe','#fce7f3','#a8a29e'), COURTHOUSE(250,66,.55), SIGN(222,118,58,'แผนกผู้บริโภค','#1d4ed8','#fff',7), TURTLE(170,144,.32),
  LETTER(56,64,'ค่าไกล่เกลี่ย/อุทธรณ์',['ค่าตอบแทนตามระเบียบ (ม.19)','แพ้ → แผนกผู้บริโภคศาลอุทธรณ์','ใช้วิธีคดีผู้บริโภค'],'#1d4ed8',136,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,844,'#fff',.4), vignette('v54')]+person('W',318,'#3b82f6','#e8b88f','curious'))
o+=P('o25supreme','[ภาพประกอบนิทาน เย็นบันไดศาลฎีกา แฟ้มคำพิพากษา ฟองแชทสองฝ่าย นาฬิกา โทนทองกับม่วงเข้ม แสงเย็น] บันได แฟ้ม ฟองแชท นาฬิกา ลูกหมู หญิงกังวล (น้องม้วนกลาง)',
 [bg('v55','#fef3c7','#ede9fe','#a8a29e'), '<g transform="translate(216 106)">'+''.join(f'<rect x="{i*8}" y="{-i*8}" width="{84-i*16}" height="8" fill="#d6d3d1" stroke="#a8a29e"/>' for i in range(4))+'</g>', CHAT(240,62,[('l','ไกล่เกลี่ยต่อ?'),('l','ไปฎีกา?')],54,40,'#7c3aed'), PIGLET(330,142,.34),
  STEPCARD(10,84,'1','ไกล่เกลี่ย','เร็ว ยืดหยุ่น','#7c3aed',ICON('pen','#7c3aed')), ARROW(70,102,'#7c3aed'),
  STEPCARD(80,84,'2','ฟ้อง/ฎีกา','บังคับได้แต่ยาว','#ca8a04',ICON('clock','#ca8a04')),
  NOTEBAR(10,128,'เก็บสำเนาคำพิพากษาและวันที่อ่าน','#7c3aed',130,-2),
  FLOOR('#4c1d95',.05), DUST(7,845,'#fff',.45), vignette('v55')]+person('W',292,'#8b5cf6','#e8b88f','worried'))
open('/home/claude/work/s945.js','w').write(o)
