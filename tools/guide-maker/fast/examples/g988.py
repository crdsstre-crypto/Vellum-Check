import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('n34access','[ภาพประกอบนิทาน เช้าซอยหมู่บ้าน ครึ่งหนึ่งมีเสาไฟและท่อประปา อีกครึ่งใช้โอ่งรองน้ำฝน ตะเกียง โทนฟ้าครามกับเหลืองอ่อน แสงเช้า] เสาไฟ ท่อประปา โอ่ง ตะเกียง ลูกเพนกวิน ชายแว่นยิ้ม (น้องม้วนขวา)',
 [bg('e47','#dbeafe','#fef9c3','#94a3b8'), '<g transform="translate(222 56)"><path d="M10 0v70M0 8h20" stroke="#64748b" stroke-width="3"/><path d="M10 8q30 10 60 0" stroke="#334155" stroke-width="1.6" fill="none"/><rect x="0" y="66" width="56" height="6" fill="#60a5fa"/><g transform="translate(76 44)"><ellipse cx="14" cy="2" rx="14" ry="5" fill="#a16207"/><path d="M0 2q0 26 14 26q14 0 14 -26" fill="#b45309"/></g><g transform="translate(112 44)"><rect x="2" y="6" width="12" height="16" fill="#fde68a" stroke="#a16207"/><path d="M8 0v6" stroke="#a16207" stroke-width="2"/></g></g>', PENGUIN(214,150,.2),
  LETTER(122,132,'ครึ่งหมู่บ้านไม่มีประปา',['รัฐต้องจัดทั่วถึง (ม.56)','ขอแผนขยายเขตเป็นหนังสือ'],'#1d4ed8',134,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,972,'#fff',.4), vignette('e47')]+person('M',60,'#3b82f6','#d8a882','joy',glasses=True))
o+=P('n34fee','[ภาพประกอบนิทาน บ่ายหน้าบ้าน บิลค่าน้ำสองใบเทียบกัน ก่อนหลัง ก๊อกน้ำ ลูกศรขึ้น โทนม่วงพาสเทลกับเขียวมิ้นต์ แสงบ่าย] บิลค่าน้ำ ก๊อก ลูกศร ลูกฮิปโป หญิงโล่งใจ (น้องม้วนซ้าย)',
 [bg('e48','#ede9fe','#d1fae5','#a8a29e'), doc(230,92,'บิลเดิม ฿180','#6d28d9',-5,40,36), doc(276,88,'บิลใหม่ ฿340','#dc2626',5,40,40), '<g transform="translate(324 100)"><path d="M0 24v-22M-6 8l6 -8l6 8" stroke="#dc2626" stroke-width="3" fill="none"/></g>', HIPPO(190,150,.2),
  LETTER(56,64,'ค่าน้ำขึ้นเกือบเท่าตัว',['ห้ามเป็นภาระเกินสมควร (ม.56)','รัฐต้องได้ผลตอบแทนเป็นธรรม','ขอสัญญา/อัตราค่าบริการ'],'#6d28d9',138,-2,1,12),
  FLOOR('#4c1d95',.05), DUST(7,973,'#fff',.4), vignette('e48')]+person('W',318,'#8b5cf6','#e8b88f','relief'))
o+=P('n34own','[ภาพประกอบนิทาน เย็นโรงสูบน้ำของรัฐ ท่อหลักใหญ่ แผนภูมิวงกลม 51% ป้ายขายถูกกากบาท โทนเขียวทะเลกับทอง แสงเย็น] โรงสูบน้ำ ท่อหลัก วงกลม 51% ลูกเต่า หญิงหัวเราะ (น้องม้วนกลาง)',
 [bg('e49','#ccfbf1','#fef3c7','#a8a29e'), '<g transform="translate(232 96)"><rect width="50" height="30" fill="#e2e8f0" stroke="#0f766e" stroke-width="2"/><rect x="-6" y="18" width="70" height="10" rx="5" fill="#64748b"/></g><g transform="translate(312 104)"><circle r="16" fill="#e2e8f0"/><path d="M0 0v-16a16 16 0 1 1 -1 32z" fill="#0f766e"/><text y="4" text-anchor="middle" font-size="7" fill="#fff" font-family="sans-serif" font-weight="900">51%</text></g>', TURTLE(214,152,.18),
  STEPCARD(10,84,'1','ให้เอกชนบริหาร','ได้ แต่ผลตอบแทนเป็นธรรม','#0f766e',ICON('coin','#0f766e')), ARROW(70,102,'#0f766e'),
  STEPCARD(80,84,'2','ขายโครงข่ายหลัก','ห้าม (ม.56)','#dc2626',ICON('shield','#dc2626')),
  NOTEBAR(10,128,'รัฐต้องเป็นเจ้าของโครงข่ายพื้นฐาน ≥ 51%','#0f766e',140,-2),
  FLOOR('#134e4a',.05), DUST(7,974,'#fff',.45), vignette('e49')]+person('W',292,'#14b8a6','#e8b88f','laugh'))
open('/home/claude/work/s988.js','w').write(o)
