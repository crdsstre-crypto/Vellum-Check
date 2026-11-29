import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('n27apply','[ภาพประกอบนิทาน เช้าหน้าตึกแถวเก่าย่านเมืองเก่า ป้ายห้องพักรายวัน ใบรับคำขอใบอนุญาต กระเป๋าเดินทาง โทนเขียวเซจกับส้มอิฐ แสงเช้า] ตึกแถว ป้ายห้องพัก ใบรับคำขอ กระเป๋า ลูกเต่า หญิงลังเล (น้องม้วนขวา)',
 [bg('x47','#dcfce7','#ffedd5','#a8a29e'), '<g transform="translate(276 60)"><rect width="52" height="70" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>'+''.join(f'<rect x="{6+(i%3)*15}" y="{16+(i//3)*16}" width="10" height="10" fill="#fff"/>' for i in range(9))+'<rect x="6" y="2" width="40" height="10" rx="2" fill="#c2410c"/><text x="26" y="10" text-anchor="middle" font-size="6" fill="#fff" font-family="sans-serif" font-weight="900">ห้องพักรายวัน</text></g>', doc(222,92,'ใบรับคำขอ','#15803d',-5,40,40), TURTLE(214,150,.28),
  LETTER(122,132,'กำลังขอใบอนุญาต',['ยื่นแล้วทำต่อได้ระหว่างรอ (ม.63)'],'#15803d',132,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,867,'#fff',.45), vignette('x47')]+person('W',60,'#22c55e','#e8b88f','hmm'))
o+=P('n27refuse','[ภาพประกอบนิทาน บ่ายที่ล็อบบี้เล็ก หนังสือแจ้งไม่อนุญาต ปฏิทิน 30 วัน ลูกศรชี้ไปโรงแรมใกล้เคียง โทนแดงอิฐกับฟ้าอ่อน แสงบ่าย] หนังสือแจ้ง ปฏิทิน 30 วัน ลูกศร กุญแจห้อง ลูกแมว ชายสงบ (น้องม้วนซ้าย)',
 [bg('x48','#fee2e2','#e0f2fe','#a8a29e'), doc(222,72,'ไม่อนุญาต','#b91c1c',-3,42,46), DAYRING(250,130,'30','วัน',.45,'#b91c1c',13), '<g transform="translate(286 86)"><path d="M0 10h26l-6 -8M26 10l-6 8" stroke="#0369a1" stroke-width="3" fill="none"/><rect x="30" y="-6" width="20" height="30" fill="#bae6fd" stroke="#0369a1"/></g>', KITTEN(170,146,.3),
  LETTER(56,64,'ถูกปฏิเสธกลางทริป',['เลิกภายใน 30 วัน (ม.63)','นายทะเบียนสั่งหาที่พักแทน','อุทธรณ์ → คณะกรรมการ (ม.10)'],'#b91c1c',140,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,868,'#fff',.4), vignette('x48')]+person('M',318,'#ef4444','#d8a882','calm',glasses=True))
o+=P('n27manager','[ภาพประกอบนิทาน เย็นที่เคาน์เตอร์โรงแรมเก่า ใบอนุญาตปี 2478 ใส่กรอบ ป้ายชื่อผู้จัดการ กระดิ่งเรียก โทนน้ำเงินกับทอง แสงโคม] กรอบใบอนุญาต ป้ายผู้จัดการ กระดิ่ง กุญแจแขวน ลูกฮิปโป หญิงโล่งใจ (น้องม้วนกลาง)',
 [bg('x49','#dbeafe','#fef3c7','#a8a29e'), doc(222,70,'ใบอนุญาต 2478','#1d4ed8',0,50,40), '<g transform="translate(288 112)"><path d="M0 16a14 14 0 0 1 28 0z" fill="#fbbf24"/><rect x="-2" y="16" width="32" height="4" fill="#a16207"/><circle cx="14" cy="0" r="2" fill="#a16207"/></g>', HIPPO(330,150,.22),
  STEPCARD(10,84,'1','ใบปี 2478','ใช้จนสิ้นอายุ (ม.62)','#1d4ed8',ICON('pen','#1d4ed8')), ARROW(70,102,'#1d4ed8'),
  STEPCARD(80,84,'2','ผู้จัดการเดิม','แจ้งใน 30 วัน (ม.64)','#ca8a04',ICON('clock','#ca8a04')),
  NOTEBAR(10,128,'จองผ่านช่องทางที่ขอเงินคืนได้','#1d4ed8',126,-2),
  FLOOR('#1e3a8a',.05), DUST(7,869,'#fff',.45), vignette('x49')]+person('W',292,'#3b82f6','#e8b88f','relief'))
open('/home/claude/work/s953.js','w').write(o)
