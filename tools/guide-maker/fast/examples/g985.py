import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o33appeal','[ภาพประกอบนิทาน เช้าใต้ถุนบ้านไม้ ปฏิทินวงวันที่ 30 และ 60 ซองจดหมายคำวินิจฉัย คชก.จังหวัด โทนเหลืองมะนาวกับฟ้า แสงเช้า] ปฏิทิน ซองจดหมาย วงวัน ลูกเต่า ชายแว่นหัวเราะ (น้องม้วนขวา)',
 [bg('d53','#fef9c3','#dbeafe','#94a3b8'), CALGRID(226,58,'นับวันอุทธรณ์',{3:'#dc2626',24:'#16a34a'},None,'#2563eb',64), DAYRING(318,72,'30','วัน',.5,'#2563eb',12), '<g transform="translate(294 108)"><rect width="34" height="22" rx="2" fill="#fff" stroke="#a16207" stroke-width="2"/><path d="M0 0l17 12l17 -12" stroke="#a16207" stroke-width="1.6" fill="none"/></g>', TURTLE(214,150,.2),
  LETTER(122,132,'แพ้ที่ คชก.จังหวัด',['อุทธรณ์ศาลใน 30 วันนับแต่ทราบ','ไม่เกิน 60 วันนับแต่วินิจฉัย (ม.57)'],'#2563eb',134,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,963,'#fff',.4), vignette('d53')]+person('M',60,'#3b82f6','#d8a882','laugh',glasses=True))
o+=P('o33enforce','[ภาพประกอบนิทาน บ่ายหน้าศาลจังหวัด คำร้องบังคับ ค้อนศาล แฟ้ม คชก. โทนแดงอิฐอ่อนกับครีม แสงบ่าย] ศาล คำร้อง ค้อน แฟ้ม ลูกหนูแฮมสเตอร์ หญิงเศร้าแต่สู้ (น้องม้วนซ้าย)',
 [bg('d54','#fee2e2','#fef3c7','#a8a29e'), COURTHOUSE(262,96,.42,'#b91c1c'), doc(228,104,'คำร้องบังคับ','#b91c1c',-5,38,32), GAVEL(316,112,.35), HAMSTER(188,152,.2),
  LETTER(56,64,'ชนะแต่อีกฝ่ายไม่ทำตาม',['ร้องศาล ถือเป็นคำชี้ขาด (ม.58)','ใช้ ป.วิ.พ. โดยอนุโลม','คชก.ยื่นแทนได้'],'#b91c1c',138,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,964,'#fff',.4), vignette('d54')]+person('W',318,'#ef4444','#e8b88f','worried'))
o+=P('o33time','[ภาพประกอบนิทาน เย็นโต๊ะไม้ในบ้าน สมุดจดวันที่ ซองตอบรับ ไทม์ไลน์ 0-30-60 วัน นาฬิกาทราย โทนเขียวใบเตยกับม่วงอ่อน แสงเย็น] สมุด ซองตอบรับ ไทม์ไลน์ นาฬิกาทราย ลูกคาปิบารา หญิงสงบ (น้องม้วนกลาง)',
 [bg('d55','#dcfce7','#ede9fe','#a8a29e'), '<g transform="translate(204 80)"><path d="M0 20h110" stroke="#15803d" stroke-width="3"/>'+''.join(f'<g transform="translate({x} 20)"><circle r="6" fill="{c}"/><text y="-10" text-anchor="middle" font-size="8" fill="#14532d" font-family="sans-serif" font-weight="900">{t}</text></g>' for x,c,t in [(4,'#94a3b8','วินิจฉัย'),(52,'#f59e0b','ทราบ+30'),(100,"#dc2626","60")])+'</g><g transform="translate(236 116)"><rect width="34" height="26" rx="2" fill="#fff" stroke="#7c3aed" stroke-width="2"/><path d="M0 0l17 12l17 -12" stroke="#7c3aed" stroke-width="1.6" fill="none"/></g><g transform="translate(296 112)"><path d="M0 0h20l-10 14l10 14h-20l10 -14z" fill="#fde68a" stroke="#a16207" stroke-width="2"/></g>', CAPY(340,150,.18),
  STEPCARD(10,84,'1','จดวันวินิจฉัย','เพดาน 60 วัน','#15803d',ICON('clock','#15803d')), ARROW(70,102,'#15803d'),
  STEPCARD(80,84,'2','จดวันที่ทราบ','นับ 30 วัน','#7c3aed',ICON('mail','#7c3aed')),
  NOTEBAR(10,128,'เก็บซอง/ใบตอบรับ = หลักฐานวันที่ทราบ','#15803d',140,-2),
  FLOOR('#14532d',.05), DUST(7,965,'#fff',.45), vignette('d55')]+person('W',292,'#22c55e','#e8b88f','calm'))
open('/home/claude/work/s985.js','w').write(o)
