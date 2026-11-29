import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('n23ban','[ภาพประกอบนิทาน เช้าหน้าบ้านเดี่ยวสวนมะม่วง หนังสือยกให้ ช่องชื่อผู้รับแทน กุญแจบ้าน โทนเขียวใบตองกับชมพูพีช แสงเช้า] บ้านเดี่ยว หนังสือยกให้ กุญแจ ต้นมะม่วง ฮิปโป หญิงกังวล (น้องม้วนขวา)',
 [bg('u47','#dcfce7','#ffe4e6','#a8a29e'), '<g transform="translate(286 70)"><path d="M0 24l24 -20l24 20z" fill="#f9a8d4"/><rect x="4" y="24" width="40" height="30" fill="#fff" stroke="#15803d" stroke-width="2"/><rect x="18" y="34" width="10" height="20" fill="#bbf7d0"/></g>', doc(222,82,'ยกให้','#15803d',-5,42,50), HIPPO(214,148,.28),
  LETTER(122,130,'ห้ามลูกขายบ้าน',['ต้องระบุคนรับแทนถ้าฝ่าฝืน (ม.1700)'],'#15803d',134,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,807,'#fff',.45), vignette('u47')]+person('W',60,'#22c55e','#e8b88f','worried'))
o+=P('n23term','[ภาพประกอบนิทาน บ่ายในห้องทำงานทนาย ปฏิทินพลิก 30 ปี ไม้บรรทัดวัดเวลา โทนฟ้าเทอร์ควอยซ์กับส้มอ่อน แสงบ่าย] ปฏิทิน 30 ปี ไม้บรรทัด แฟ้ม แก้วชา เม่น ชายตื่นตัว (น้องม้วนซ้าย)',
 [bg('u48','#ccfbf1','#ffedd5','#a8a29e'), DAYRING(250,92,'30','ปี',.6,'#0f766e',14), '<g transform="translate(220 128)"><rect width="80" height="10" rx="2" fill="#fde68a" stroke="#a16207"/>'+''.join(f'<path d="M{8+i*8} 0v5" stroke="#a16207"/>' for i in range(9))+'</g>', HEDGEHOG(170,144,.34),
  LETTER(56,64,'ห้ามขายตลอดไป',['กำหนดเวลา ≤ 30 ปี (ม.1701)','เกิน → ลดเหลือ 30 ปี','ไม่เขียน → ตลอดชีวิตผู้รับ'],'#0f766e',136,-2,1,12),
  FLOOR('#134e4a',.05), DUST(7,808,'#fff',.4), vignette('u48')]+person('M',318,'#14b8a6','#d8a882','alert',glasses=True))
o+=P('n23reg','[ภาพประกอบนิทาน เย็นหน้าสำนักงานที่ดิน โฉนดมีตราจดทะเบียน แม่กุญแจ รถเก๋งมีเครื่องหมายคำถาม โทนน้ำตาลอ่อนกับฟ้า แสงเย็น] โฉนด แม่กุญแจ รถเก๋ง ป้ายสำนักงาน ลูกวัว ชายหัวเราะ (น้องม้วนกลาง)',
 [bg('u49','#f5e6d3','#dbeafe','#a8a29e'), doc(222,72,'โฉนด','#92400e',-3,44,52), '<g transform="translate(290 96)"><rect y="10" width="18" height="16" rx="3" fill="#92400e"/><path d="M3 10v-6a6 6 0 0 1 12 0v6" stroke="#92400e" stroke-width="3" fill="none"/></g>', CALF(330,144,.3),
  STEPCARD(10,84,'1','บ้าน/ที่ดิน','หนังสือ + จดทะเบียน','#92400e',ICON('pen','#92400e')), ARROW(70,102,'#92400e'),
  STEPCARD(80,84,'2','จดทะเบียนไม่ได้','ข้อห้ามไม่มีผล','#0369a1',ICON('shield','#0369a1')),
  NOTEBAR(10,128,'ขอสำเนาโฉนดที่มีรายการจด (ม.1702)','#92400e',132,-2),
  FLOOR('#78350f',.05), DUST(7,809,'#fff',.45), vignette('u49')]+person('M',292,'#d97706','#c99a74','laugh'))
open('/home/claude/work/s933.js','w').write(o)
