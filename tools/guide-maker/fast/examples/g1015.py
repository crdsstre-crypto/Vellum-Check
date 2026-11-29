import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
T='font-family="sans-serif" font-weight="900"'
o+=P('o39presume','[ภาพประกอบนิทาน เช้าทุ่งนาเขียวติดบ้านเพื่อนบ้าน กระสอบข้าวแบ่งให้เจ้าของ รูปถ่ายทำนา 4 ฤดู ปฏิทิน โทนเขียวข้าวกับฟ้าใส แสงเช้า] ทุ่งนา กระสอบข้าว รูปถ่าย ปฏิทิน ลูกเป็ด ชายแว่นขยิบตา (น้องม้วนขวา)',
 [bg('j53','#dcfce7','#dbeafe','#94a3b8'), '<g transform="translate(222 100)">'+''.join(f'<path d="M{i*12} 24q4 -18 8 -24" stroke="#16a34a" stroke-width="3" fill="none"/>' for i in range(9))+'</g>', SACKS(240,70,3,'#fef9c3','ข้าว'), '<g transform="translate(306 62)">'+''.join(f'<rect x="{i*4}" y="{i*4}" width="22" height="18" fill="#fff" stroke="#15803d" stroke-width="1.6"/>' for i in range(4))+'</g>', DUCK(214,152,.18),
  LETTER(122,132,'ไม่มีสัญญา แค่ให้ยืม?',['ทำ ≥ 1 ฤดู สันนิษฐานว่าเช่า (ม.25)','เจ้าของต้องพิสูจน์เป็นอื่น'],'#15803d',134,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,1053,'#fff',.4), vignette('j53')]+person('M',60,'#22c55e','#d8a882','joy',glasses=True))
o+=P('o39harvest','[ภาพประกอบนิทาน บ่ายนาข้าวที่เพิ่งหว่าน ต้นกล้าเล็ก ป้าย "เอาที่คืนเดือนหน้า" เคียวรอเกี่ยว โทนเหลืองอ่อนกับฟ้า แสงบ่าย] ต้นกล้า ป้ายไล่ เคียว ลูกหมู หญิงโล่งใจ (น้องม้วนซ้าย)',
 [bg('j54','#fef9c3','#e0f2fe','#a8a29e'), '<g transform="translate(226 112)"><rect width="110" height="22" fill="#a3e635" opacity=".4"/>'+''.join(f'<path d="M{6+i*12} 18v-8M{6+i*12} 12l-3 -4M{6+i*12} 12l3 -4" stroke="#16a34a" stroke-width="2"/>' for i in range(9))+'</g><g transform="translate(294 76)"><path d="M10 0v32" stroke="#78350f" stroke-width="2"/><rect width="40" height="18" rx="2" fill="#fff" stroke="#b91c1c" stroke-width="2"/><text x="20" y="12" text-anchor="middle" font-size="5" fill="#b91c1c" '+T+'>คืนที่เดือนหน้า</text></g>', PIGLET(194,150,.2),
  LETTER(56,64,'จะเอาที่คืนหลังหว่าน',['อยู่จนเก็บเกี่ยวเสร็จ (ม.39)','จ่ายค่าเช่าตามส่วน','ผู้ให้เช่าเลิกได้ตามเหตุ ม.31'],'#a16207',138,-2,1,12),
  FLOOR('#713f12',.05), DUST(7,1054,'#fff',.4), vignette('j54')]+person('W',318,'#eab308','#e8b88f','relief'))
o+=P('o39quit','[ภาพประกอบนิทาน เย็นที่ว่าการอำเภอ หนังสือบอกเลิกเช่านา ปฏิทินวง 3 เดือนก่อนฤดู นายอำเภอเป็นพยาน โทนม่วงพาสเทลกับครีม แสงเย็น] อำเภอ หนังสือบอกเลิก ปฏิทิน ลูกนกกระเรียน หญิงยิ้มมั่นใจ (น้องม้วนกลาง)',
 [bg('j55','#ede9fe','#fef3c7','#a8a29e'), '<g transform="translate(228 82)"><rect width="56" height="46" fill="#f5f3ff" stroke="#6d28d9" stroke-width="2"/><path d="M-4 0l32 -12l32 12z" fill="#7c3aed"/><text x="28" y="18" text-anchor="middle" font-size="6" fill="#6d28d9" '+T+'>อำเภอ</text><rect x="20" y="24" width="16" height="22" fill="#a78bfa"/></g>', DAYRING(312,100,'3','เดือน',.25,'#6d28d9',11), CRANE(342,150,.15),
  STEPCARD(10,84,'1','ผู้เช่าเลิก','หนังสือ ≥ 3 เดือนก่อนฤดู','#6d28d9',ICON('pen','#6d28d9')), ARROW(70,102,'#6d28d9'),
  STEPCARD(80,84,'2','ตกลงเลิก','ต่อหน้านายอำเภอ','#a16207',ICON('shield','#a16207')),
  NOTEBAR(10,128,'เซ็นเลิกไว้ล่วงหน้าเกิน 6 เดือน = ไม่มีผล (ม.30)','#6d28d9',140,-2),
  FLOOR('#4c1d95',.05), DUST(7,1055,'#fff',.45), vignette('j55')]+person('W',292,'#8b5cf6','#e8b88f','joy'))
open('/home/claude/work/s1015.js','w').write(o)
