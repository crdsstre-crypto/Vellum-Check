import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('n32house','[ภาพประกอบนิทาน เช้าชุมชนริมคลอง บ้านไม้ยกพื้น ป้ายโครงการเขื่อน แผนที่ชุมชน โทนฟ้าคลองกับเขียวตอง แสงเช้า] บ้านริมคลอง ป้ายโครงการ แผนที่ ลูกนาก ชายแว่นตกใจ (น้องม้วนขวา)',
 [bg('c47','#cffafe','#dcfce7','#94a3b8'), '<g transform="translate(214 116)"><rect width="120" height="12" fill="#38bdf8" opacity=".7"/></g>'+''.join(f'<g transform="translate({222+i*34} 74)"><path d="M0 14l14 -14l14 14z" fill="#b45309"/><rect x="3" y="14" width="22" height="18" fill="#fde68a" stroke="#92400e"/><path d="M6 32v12M22 32v12" stroke="#78350f" stroke-width="2"/></g>' for i in range(3)), doc(300,48,'โครงการเขื่อน','#0e7490',4,44,26), OTTER(180,148,.2),
  LETTER(122,132,'ชุมชนอาจถูกย้าย',['รัฐพึงจัดที่อยู่อาศัยเหมาะสม (ม.71)','ช่วยผู้สูงอายุ คนพิการ'],'#0e7490',134,-2,1,12),
  FLOOR('#164e63',.05), DUST(7,942,'#fff',.4), vignette('c47')]+person('M',60,'#06b6d4','#d8a882','shock',glasses=True))
o+=P('n32land','[ภาพประกอบนิทาน บ่ายทุ่งนาแบ่งแปลง หมุดหลักเขต ผังเมืองสีเหลือง เขียว แดง โทนเขียวอ่อนกับเหลือง แสงบ่าย] แปลงที่ดิน ผังเมืองสี หมุดหลักเขต ลูกอัลปากา หญิงกังวล (น้องม้วนซ้าย)',
 [bg('c48','#ecfccb','#fef9c3','#a8a29e'), '<g transform="translate(224 58)">'+''.join(f'<rect x="{(i%3)*26}" y="{(i//3)*24}" width="24" height="22" fill="{c}" stroke="#fff" stroke-width="2"/>' for i,c in enumerate(['#fde047','#86efac','#fca5a5','#86efac','#fde047','#93c5fd']))+'</g><g transform="translate(316 112)"><path d="M0 0v18" stroke="#78350f" stroke-width="3"/><circle cy="0" r="4" fill="#dc2626"/></g>', ALPACA(178,148,.2),
  LETTER(56,64,'ไม่มีที่ทำกิน',['กระจายที่ดินเป็นธรรม (ม.72)','ผังเมืองทุกระดับ','แผนใช้ที่ดินยั่งยืน'],'#4d7c0f',138,-2,1,12),
  FLOOR('#365314',.05), DUST(7,943,'#fff',.4), vignette('c48')]+person('W',318,'#84cc16','#e8b88f','worried'))
o+=P('n32water','[ภาพประกอบนิทาน เย็นหอถังประปาหมู่บ้าน ท่อน้ำ ก๊อกแห้ง ถังน้ำพลาสติก โทนฟ้าน้ำกับม่วงอ่อน แสงเย็น] หอถังประปา ก๊อกแห้ง ถังน้ำ ลูกเพนกวิน หญิงสงบ (น้องม้วนกลาง)',
 [bg('c49','#dbeafe','#ede9fe','#a8a29e'), '<g transform="translate(262 42)"><rect x="0" y="0" width="40" height="26" rx="4" fill="#60a5fa" stroke="#1d4ed8" stroke-width="2"/><path d="M6 26l-4 60M34 26l4 60M4 56h32" stroke="#475569" stroke-width="2.4"/></g><g transform="translate(222 108)"><path d="M0 0h20v8" stroke="#64748b" stroke-width="4" fill="none"/><path d="M20 14q-2 4 0 6" stroke="#93c5fd" stroke-width="1.6" fill="none" stroke-dasharray="2 3"/><rect x="10" y="22" width="22" height="18" rx="3" fill="#fbbf24"/></g>', PENGUIN(334,148,.2),
  STEPCARD(10,84,'1','ไม่มีน้ำใช้','รัฐพึงจัดน้ำ (ม.72)','#1d4ed8',ICON('pen','#1d4ed8')), ARROW(70,102,'#1d4ed8'),
  STEPCARD(80,84,'2','ทำข้อเสนอ','เป็นหนังสือ','#7c3aed',ICON('shield','#7c3aed')),
  NOTEBAR(10,128,'"รัฐพึง" = แนวทาง · เรียกร้องผ่านกฎหมายเฉพาะ','#1d4ed8',140,-2),
  FLOOR('#1e3a8a',.05), DUST(7,944,'#fff',.45), vignette('c49')]+person('W',292,'#3b82f6','#e8b88f','calm'))
open('/home/claude/work/s978.js','w').write(o)
