import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('w26equal','[ภาพประกอบนิทาน เช้าในสายการผลิตโรงงาน พนักงานเสื้อสองสีทำงานเดียวกัน ซองโบนัสให้แค่สีเดียว โทนฟ้าครามกับส้ม แสงเช้าโรงงาน] สายพาน เสื้อสองสี ซองโบนัส ป้ายเท่าเทียม ลูกบีเวอร์ หญิงจริงจัง (น้องม้วนขวา)',
 [bg('v56','#dbeafe','#ffedd5','#a8a29e'), '<g transform="translate(214 116)"><rect width="110" height="10" rx="5" fill="#64748b"/>'+''.join(f'<circle cx="{10+i*22}" cy="5" r="4" fill="#cbd5e1"/>' for i in range(5))+'</g>'+''.join(f'<g transform="translate({230+i*50} 76)"><rect width="26" height="30" rx="6" fill="{c}"/><circle cx="13" cy="-6" r="8" fill="#e8b88f"/></g>' for i,c in enumerate(['#2563eb','#f97316'])), '<g transform="translate(262 62)"><rect width="22" height="14" rx="2" fill="#fde68a" stroke="#a16207"/><text x="11" y="10" text-anchor="middle" font-size="7" fill="#a16207" font-family="sans-serif" font-weight="900">฿</text></g>', BEAVER(330,150,.26),
  LETTER(122,132,'ซับไม่ได้โบนัส',['โรงงานเป็นนายจ้าง ปรับ ≤ 1 แสน (ม.144/1)'],'#1d4ed8',140,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,846,'#fff',.45), vignette('v56')]+person('W',60,'#3b82f6','#e8b88f','firm'))
o+=P('w26fund','[ภาพประกอบนิทาน บ่ายที่สำนักงานแรงงาน กระปุกกองทุนขนาดใหญ่ เหรียญค่าปรับไหลลง โต๊ะกรรมการสองฝ่าย โทนเขียวมรกตกับทอง แสงบ่าย] กระปุกกองทุน เหรียญ โต๊ะกรรมการ ป้าย 5:5 ลูกหมีแพนด้า ชายยิ้ม (น้องม้วนซ้าย)',
 [bg('v57','#d1fae5','#fef3c7','#a8a29e'), '<g transform="translate(232 74)"><ellipse cx="34" cy="34" rx="34" ry="28" fill="#fbcfe8" stroke="#be185d" stroke-width="2"/><rect x="24" y="4" width="20" height="5" rx="2" fill="#be185d"/><text x="34" y="40" text-anchor="middle" font-size="8" fill="#be185d" font-family="sans-serif" font-weight="900">กองทุน</text></g>', coins(250,62,3), SIGN(300,116,30,'5 : 5','#047857','#fff',8), PANDA(170,144,.28),
  LETTER(56,64,'ค่าปรับไปไหน',['เข้ากองทุนสงเคราะห์ลูกจ้าง','กรรมการมีลูกจ้าง 5 คน (ม.129)','ส่งเงินตามระเบียบ (ม.128)'],'#047857',136,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,847,'#fff',.4), vignette('v57')]+person('M',318,'#10b981','#d8a882','smile',glasses=True))
o+=P('w26audit','[ภาพประกอบนิทาน เย็นในห้องตรวจบัญชี แฟ้มงบดุล แว่นขยาย ปฏิทิน 120 วัน ตรา สตง. โทนม่วงพลัมกับครีม แสงเย็น] แฟ้มงบดุล แว่นขยาย ปฏิทิน 120 วัน ตราประทับ ลูกนกฮูก หญิงครุ่นคิด (น้องม้วนกลาง)',
 [bg('v58','#f3e8ff','#fefce8','#a8a29e'), doc(222,76,'งบดุล','#7e22ce',-4,42,48), DAYRING(300,96,'120','วัน',.55,'#7e22ce',12), OWL(330,146,.28),
  STEPCARD(10,84,'1','งบกองทุน','ส่ง สตง. ใน 120 วัน','#7e22ce',ICON('mag','#7e22ce')), ARROW(70,102,'#7e22ce'),
  STEPCARD(80,84,'2','ประกาศ','ราชกิจจานุเบกษา','#ca8a04',ICON('pen','#ca8a04')),
  NOTEBAR(10,128,'ซับร้องเรียนพนักงานตรวจแรงงานได้','#7e22ce',130,-2),
  FLOOR('#3b0764',.05), DUST(7,848,'#fff',.45), vignette('v58')]+person('W',292,'#a855f7','#e8b88f','think'))
open('/home/claude/work/s946.js','w').write(o)
