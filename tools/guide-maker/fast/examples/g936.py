import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('w24object','[ภาพประกอบนิทาน เช้าในห้องพิจารณาคดีแรงงาน โต๊ะองค์คณะสามที่นั่ง ป้ายฝ่ายนายจ้าง ฝ่ายลูกจ้าง ตาชั่ง โทนน้ำเงินเข้มกับทองอ่อน แสงเช้า] โต๊ะองค์คณะ ป้ายสองฝ่าย ตาชั่ง แฟ้มคำคัดค้าน แรคคูน หญิงยิ้ม (น้องม้วนขวา)',
 [bg('u56','#dbeafe','#fef3c7','#a8a29e'), '<g transform="translate(214 74)"><rect width="120" height="20" rx="3" fill="#1e3a8a"/>'+''.join(f'<circle cx="{20+i*40}" cy="-6" r="8" fill="{c}"/>' for i,c in enumerate(['#f59e0b','#1e293b','#22c55e']))+'<text x="20" y="14" text-anchor="middle" font-size="6" fill="#fff" font-family="sans-serif" font-weight="900">นายจ้าง</text><text x="100" y="14" text-anchor="middle" font-size="6" fill="#fff" font-family="sans-serif" font-weight="900">ลูกจ้าง</text></g>', JSCALE(276,112,0,'#1d4ed8','',''), RACCOON(214,148,.3),
  LETTER(122,130,'สมทบเป็นเพื่อนนายจ้าง',['คัดค้านตาม ป.วิ.พ. ได้ (ม.19)'],'#1d4ed8',130,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,816,'#fff',.45), vignette('u56')]+person('W',60,'#3b82f6','#e8b88f','smile'))
o+=P('w24bench','[ภาพประกอบนิทาน บ่ายหน้าห้องพิจารณา ป้ายชื่อผู้พิพากษาสมทบถูกเปลี่ยน เก้าอี้ว่าง ปฏิทิน 60 วัน โทนเขียวขี้ม้ากับครีม แสงบ่าย] ป้ายชื่อ เก้าอี้ว่าง ปฏิทิน 60 วัน แฟ้ม ลูกเพนกวิน ชายครุ่นคิด (น้องม้วนซ้าย)',
 [bg('u57','#ecfccb','#fefce8','#a8a29e'), '<g transform="translate(226 86)"><rect width="34" height="40" rx="4" fill="#a3a3a3"/><rect y="40" width="34" height="8" fill="#737373"/><rect x="4" y="52" width="4" height="14" fill="#525252"/><rect x="26" y="52" width="4" height="14" fill="#525252"/></g>', DAYRING(296,98,'60','วัน',.55,'#4d7c0f',14), PENGUIN(170,142,.32),
  LETTER(56,64,'สมทบเปลี่ยนกลางคดี',['ต้องนั่งจนเสร็จ (ม.20)','ป่วย/จำเป็น → ตัวสำรองแทน','ครบวาระ นั่งต่อ ≤ 60 วัน (ม.22)'],'#4d7c0f',138,-2,1,12),
  FLOOR('#365314',.05), DUST(7,817,'#fff',.4), vignette('u57')]+person('M',318,'#65a30d','#d8a882','think',glasses=True))
o+=P('w24mail','[ภาพประกอบนิทาน เย็นหน้าตู้ไปรษณีย์ ซองหมายศาลลงทะเบียนตอบรับ เครื่องโทรสาร ซองเงินถูกขีดฆ่า โทนแดงไปรษณีย์กับฟ้าอ่อน แสงเย็น] ตู้ไปรษณีย์ ซองหมาย เครื่องแฟกซ์ ซองเงิน ลูกหมาป่า หญิงตกใจ (น้องม้วนกลาง)',
 [bg('u58','#fee2e2','#e0f2fe','#a8a29e'), '<g transform="translate(222 84)"><rect width="30" height="44" rx="6" fill="#dc2626"/><rect x="6" y="10" width="18" height="4" fill="#fff"/></g><g transform="translate(270 104)"><rect width="40" height="26" rx="3" fill="#fff" stroke="#b91c1c" stroke-width="2"/><path d="M0 0l20 14l20 -14" stroke="#b91c1c" fill="none" stroke-width="2"/></g>', dog(330,152,'#94a3b8',.45),
  STEPCARD(10,84,'1','เสนอเงินสมทบ','เจ้าพนักงานตุลาการ','#b91c1c',ICON('shield','#b91c1c')), ARROW(70,102,'#b91c1c'),
  STEPCARD(80,84,'2','ส่งหมาย','ไปรษณีย์/โทรสาร','#0369a1',ICON('pen','#0369a1')),
  NOTEBAR(10,128,'อัปเดตที่อยู่ให้ศาล (ม.25)','#b91c1c',122,-2),
  FLOOR('#7f1d1d',.05), DUST(7,818,'#fff',.45), vignette('u58')]+person('W',292,'#ef4444','#e8b88f','shock'))
open('/home/claude/work/s936.js','w').write(o)
