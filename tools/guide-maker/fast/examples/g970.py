import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o30death','[ภาพประกอบนิทาน เช้าหน้าโกดังสร้างไม่เสร็จ สัญญาจ้างก่อสร้างมีข้ออนุญาโตตุลาการ พวงมาลัยไว้อาลัย ลูกศรโอนสิทธิ โทนน้ำตาลอ่อนกับฟ้า แสงเช้า] โกดัง สัญญา พวงมาลัย ลูกศร ลูกเต่า ชายหัวเราะ (น้องม้วนขวา)',
 [bg('a53','#f5e6d3','#dbeafe','#a8a29e'), '<g transform="translate(276 64)"><path d="M0 20l26 -18l26 18z" fill="#94a3b8"/><rect x="4" y="20" width="44" height="40" fill="#e2e8f0" stroke="#64748b" stroke-dasharray="4 3"/></g>', doc(222,82,'ข้ออนุญาโตฯ','#92400e',-4,44,46), TURTLE(214,150,.22),
  LETTER(122,132,'คู่สัญญาตาย/โอนสิทธิ',['ข้ออนุญาโตฯ ไม่เสียไป (ม.12 ม.13)'],'#92400e',134,-2,1,12),
  FLOOR('#78350f',.05), DUST(7,918,'#fff',.45), vignette('a53')]+person('M',60,'#d97706','#d8a882','laugh',glasses=True))
o+=P('o30waive','[ภาพประกอบนิทาน บ่ายในห้องพิจารณาอนุญาโตตุลาการ ปากปิดด้วยเทป หนังสือคัดค้านว่างเปล่า ซองไปรษณีย์ตอบรับ โทนม่วงอ่อนกับเหลือง แสงบ่าย] หนังสือคัดค้าน ซองตอบรับ นาฬิกา โต๊ะยาว ลูกแกะ หญิงยิ้ม (น้องม้วนซ้าย)',
 [bg('a54','#ede9fe','#fef9c3','#a8a29e'), doc(222,72,'คัดค้าน?','#6d28d9',-3,42,46), '<g transform="translate(276 100)"><rect width="40" height="26" rx="2" fill="#fff" stroke="#6d28d9" stroke-width="2"/><path d="M0 0l20 14l20 -14" stroke="#6d28d9" fill="none" stroke-width="2"/><circle cx="36" cy="22" r="6" fill="#16a34a"/></g>', LAMB(170,146,.24),
  LETTER(56,64,'เงียบไม่คัดค้าน',['ดำเนินต่อไม่ค้าน = สละสิทธิ (ม.8)','ส่งที่อยู่สุดท้าย = ได้รับ (ม.7)','ย้ายบ้านแจ้งคู่สัญญา'],'#6d28d9',138,-2,1,12),
  FLOOR('#4c1d95',.05), DUST(7,919,'#fff',.4), vignette('a54')]+person('W',318,'#8b5cf6','#e8b88f','smile'))
o+=P('o30court','[ภาพประกอบนิทาน เย็นหน้าศาลทรัพย์สินทางปัญญาและการค้าระหว่างประเทศ ป้ายศาล ค้อน หมุดภูมิลำเนา โทนน้ำเงินครามกับทอง แสงเย็น] อาคารศาล ค้อน หมุดแผนที่ แฟ้มคำชี้ขาด ลูกวัว ชายภูมิใจ (น้องม้วนกลาง)',
 [bg('a55','#dbeafe','#fef3c7','#a8a29e'), COURTHOUSE(250,66,.55), '<g transform="translate(300 108)"><path d="M0 0a10 10 0 0 1 20 0c0 8 -10 18 -10 18s-10 -10 -10 -18z" fill="#dc2626"/><circle cx="10" cy="0" r="4" fill="#fff"/></g>', CALF(330,96,.22),
  STEPCARD(10,84,'1','ศาลที่มีอำนาจ','ทรัพย์สินทางปัญญาฯ','#1d4ed8',ICON('pen','#1d4ed8')), ARROW(70,102,'#1d4ed8'),
  STEPCARD(80,84,'2','หรือศาล','ภูมิลำเนาคู่พิพาท','#ca8a04',ICON('mag','#ca8a04')),
  NOTEBAR(10,128,'รัฐกับเอกชนตกลงอนุญาโตฯ ได้ (ม.15)','#1d4ed8',134,-2),
  FLOOR('#1e3a8a',.05), DUST(7,920,'#fff',.45), vignette('a55')]+person('M',292,'#3b82f6','#c99a74','proud'))
open('/home/claude/work/s970.js','w').write(o)
