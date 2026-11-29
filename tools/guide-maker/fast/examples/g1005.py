import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
T='font-family="sans-serif" font-weight="900"'
o+=P('o37fs','[ภาพประกอบนิทาน เช้าโต๊ะในคาเฟ่ เปรียบเทียบใบเสนอประกันสองบริษัท งบการเงินมีตราผู้สอบบัญชี แว่นขยาย โทนฟ้าครามกับส้มพีช แสงเช้า] ใบเสนอสองใบ งบการเงิน ตราผู้สอบบัญชี แว่นขยาย ลูกกระต่าย ชายแว่นเศร้า (น้องม้วนขวา)',
 [bg('h53','#dbeafe','#ffedd5','#94a3b8'), doc(226,62,'บริษัท A','#1d4ed8',-5,36,44), doc(266,60,'บริษัท B','#ea580c',4,36,44), '<g transform="translate(306 100)"><rect width="30" height="34" rx="2" fill="#fff" stroke="#1d4ed8" stroke-width="2"/><text x="15" y="10" text-anchor="middle" font-size="5.5" fill="#1d4ed8" '+T+'>งบการเงิน</text><circle cx="15" cy="23" r="6" fill="none" stroke="#16a34a" stroke-width="2"/></g>', RABBIT(214,152,.18),
  LETTER(122,132,'ดูความมั่นคงจากอะไร',['งบไตรมาส+งบปี+รายงานประจำปี (ม.43)','ผู้สอบบัญชีรับอนุญาต'],'#1d4ed8',134,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,1023,'#fff',.4), vignette('h53')]+person('M',60,'#3b82f6','#d8a882','worried',glasses=True))
o+=P('o37branch','[ภาพประกอบนิทาน บ่ายแผนที่โลกบนผนัง สำนักงานสาขาเชื่อมเส้นไปบริษัทแม่ต่างประเทศ ปฏิทิน 5 เดือน รายงานประจำปี โทนเขียวมิ้นต์กับม่วงอ่อน แสงบ่าย] แผนที่ เส้นเชื่อม ปฏิทิน รายงาน ลูกเพนกวิน หญิงโล่งใจ (น้องม้วนซ้าย)',
 [bg('h54','#d1fae5','#ede9fe','#a8a29e'), '<g transform="translate(228 92)"><rect width="74" height="40" rx="3" fill="#ecfeff" stroke="#0e7490" stroke-width="2"/><path d="M8 26q10 -14 22 -6q12 -12 26 2" stroke="#67e8f9" stroke-width="6" fill="none"/><circle cx="16" cy="28" r="3" fill="#dc2626"/><circle cx="60" cy="14" r="3" fill="#7c3aed"/><path d="M16 28q22 -24 44 -14" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="3 2" fill="none"/></g>', DAYRING(322,104,'5','เดือน',.4,'#7c3aed',11), PENGUIN(192,150,.2),
  LETTER(56,64,'บริษัทเป็นสาขาต่างชาติ',['ส่งรายงานบริษัทแม่ใน 5 เดือน (ม.43)','ถามชื่อผู้รับประกันจริง','ขอดูรายงานล่าสุด'],'#0e7490',138,-2,1,12),
  FLOOR('#164e63',.05), DUST(7,1024,'#fff',.4), vignette('h54')]+person('W',318,'#06b6d4','#e8b88f','relief'))
o+=P('o37fix','[ภาพประกอบนิทาน เย็นสำนักงานกำกับ รายงานประจำปีมีช่องว่างวงแดง คำสั่งแก้ไข ปฏิทินกำหนดส่ง โทนเหลืองมะนาวกับแดงอ่อน แสงเย็น] รายงานวงแดง คำสั่งแก้ ปฏิทิน ลูกโคอาลา หญิงครุ่นคิด (น้องม้วนกลาง)',
 [bg('h55','#fef9c3','#fee2e2','#a8a29e'), '<g transform="translate(232 84)"><rect width="46" height="50" fill="#fff" stroke="#a16207" stroke-width="2"/>'+''.join(f'<rect x="6" y="{8+i*8}" width="34" height="3" fill="#cbd5e1"/>' for i in range(5))+'<ellipse cx="24" cy="28" rx="16" ry="6" fill="none" stroke="#dc2626" stroke-width="2"/></g>', doc(290,92,'สั่งแก้ไข','#b91c1c',6,34,34), KOALA(214,152,.18),
  STEPCARD(10,84,'1','รายงานไม่ครบ','คปภ.สั่งแก้ (ม.44)','#a16207',ICON('pen','#a16207')), ARROW(70,102,'#a16207'),
  STEPCARD(80,84,'2','ไม่แก้','ถือว่าไม่ได้ส่ง','#b91c1c',ICON('shield','#b91c1c')),
  NOTEBAR(10,128,'ก่อนเซ็นสัญญา 20 ปี อ่านเงื่อนไขเวนคืนด้วย','#a16207',140,-2),
  FLOOR('#713f12',.05), DUST(7,1025,'#fff',.45), vignette('h55')]+person('W',292,'#eab308','#e8b88f','hmm'))
open('/home/claude/work/s1005.js','w').write(o)
