import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('n25license','[ภาพประกอบนิทาน เช้าหน้าหอในมหาวิทยาลัย ป้ายหอพัก ใบอนุญาตใส่กรอบ กุญแจห้อง กระเป๋าเดินทาง โทนเขียวมะนาวกับน้ำเงิน แสงเช้า] อาคารหอ ใบอนุญาต กุญแจ กระเป๋า ลูกแพะ หญิงดีใจ (น้องม้วนขวา)',
 [bg('v47','#ecfccb','#dbeafe','#a8a29e'), '<g transform="translate(276 62)"><rect width="50" height="66" fill="#fff" stroke="#4d7c0f" stroke-width="2"/>'+''.join(f'<rect x="{6+(i%3)*14}" y="{8+(i//3)*14}" width="10" height="9" fill="#bfdbfe"/>' for i in range(12))+'</g>', doc(222,84,'ใบอนุญาต','#4d7c0f',-5,42,46), GOAT(214,148,.26),
  LETTER(122,132,'หอในต้องมีใบอนุญาต',['ขอจากนายทะเบียน (ม.27)'],'#4d7c0f',126,-2,1,12),
  FLOOR('#365314',.05), DUST(7,837,'#fff',.45), vignette('v47')]+person('W',60,'#84cc16','#e8b88f','smile'))
o+=P('n25standard','[ภาพประกอบนิทาน บ่ายในห้องพักนักศึกษา เตียง ห้องน้ำ กล้องวงจรปิด เครื่องสแกนคีย์การ์ด โทนม่วงพาสเทลกับครีม แสงบ่าย] เตียง ประตูห้องน้ำ กล้องวงจรปิด คีย์การ์ด แมวน้อย ชายโล่งใจ (น้องม้วนซ้าย)',
 [bg('v48','#f3e8ff','#fefce8','#a8a29e'), '<g transform="translate(222 104)"><rect width="56" height="16" rx="3" fill="#c4b5fd"/><rect y="-10" width="16" height="12" rx="2" fill="#fff" stroke="#7e22ce"/></g><g transform="translate(290 68)"><rect width="22" height="12" rx="3" fill="#475569"/><circle cx="24" cy="6" r="5" fill="#1e293b"/></g><g transform="translate(296 100)"><rect width="16" height="24" rx="3" fill="#7e22ce"/><rect x="3" y="4" width="10" height="6" fill="#86efac"/></g>', KITTEN(170,146,.32),
  LETTER(56,64,'มาตรฐานขั้นต่ำ',['ห้องนอน ห้องน้ำ ห้องส้วม','ที่ทานอาหาร/รับแขก','ระบบรักษาความปลอดภัย (ม.28)'],'#7e22ce',134,-2,1,12),
  FLOOR('#3b0764',.05), DUST(7,838,'#fff',.4), vignette('v48')]+person('M',318,'#a855f7','#d8a882','relief',glasses=True))
o+=P('n25close','[ภาพประกอบนิทาน เย็นช่วงปิดเทอม หอในว่าง นักท่องเที่ยวลากกระเป๋า ป้ายปิดภาค ป้ายประกาศเลิกกิจการ โทนส้มพระอาทิตย์ตกกับฟ้า แสงเย็น] กระเป๋าเดินทาง ป้ายปิดภาค ป้ายประกาศ ต้นไม้ ลูกเป็ด หญิงอยากรู้ (น้องม้วนกลาง)',
 [bg('v49','#ffedd5','#e0f2fe','#a8a29e'), SIGN(222,70,46,'ปิดภาค','#c2410c','#fff',8), '<g transform="translate(286 100)"><rect width="26" height="32" rx="4" fill="#38bdf8"/><path d="M8 0v-8h10v8" stroke="#0369a1" stroke-width="2.4" fill="none"/><circle cx="6" cy="34" r="3" fill="#1e293b"/><circle cx="20" cy="34" r="3" fill="#1e293b"/></g>', DUCK(330,144,.3),
  STEPCARD(10,84,'1','ปิดภาคไม่มีผู้พัก','คนนอกพักได้ (ม.30)','#c2410c',ICON('clock','#c2410c')), ARROW(70,102,'#c2410c'),
  STEPCARD(80,84,'2','มหาลัยเลิก','ยื่นเป็นหอเอกชน','#0369a1',ICON('pen','#0369a1')),
  NOTEBAR(10,128,'ใบอนุญาตหอในสิ้นผลเมื่อสถานศึกษาเลิก','#c2410c',138,-2),
  FLOOR('#7c2d12',.05), DUST(7,839,'#fff',.45), vignette('v49')]+person('W',292,'#f97316','#e8b88f','curious'))
open('/home/claude/work/s943.js','w').write(o)
