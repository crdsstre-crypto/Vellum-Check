import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('n29before','[ภาพประกอบนิทาน เช้าหน้าทาวน์เฮาส์ให้เช่า ครัวต่อเติม ใบแจ้งค้างค่าเช่า คำร้องขอไกล่เกลี่ย โทนส้มพีชกับเขียวเซจ แสงเช้า] ทาวน์เฮาส์ ครัวต่อเติม ใบค้างค่าเช่า คำร้อง ลูกกระรอก หญิงลังเล (น้องม้วนขวา)',
 [bg('z47','#ffedd5','#dcfce7','#a8a29e'), '<g transform="translate(276 66)"><path d="M0 22l26 -20l26 20z" fill="#fdba74"/><rect x="4" y="22" width="44" height="40" fill="#fff" stroke="#c2410c" stroke-width="2"/><rect x="48" y="36" width="16" height="26" fill="#fed7aa" stroke="#c2410c" stroke-dasharray="3 2"/></g>', doc(222,88,'ขอไกล่เกลี่ย','#15803d',-5,42,44), SQUIRREL(214,150,.24),
  LETTER(122,132,'ผู้เช่าค้าง ไม่อยากฟ้องยาว',['ขอศาลตั้งผู้ประนีประนอม (ม.20 ตรี)'],'#15803d',138,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,897,'#fff',.45), vignette('z47')]+person('W',60,'#22c55e','#e8b88f','hmm'))
o+=P('n29private','[ภาพประกอบนิทาน บ่ายในห้องไกล่เกลี่ยของศาล โต๊ะกลมเล็ก ประตูปิดป้ายห้องลับ ค้อนศาลเล็ก รั้วบ้านจำลอง โทนน้ำเงินกับครีม แสงบ่าย] ห้องลับ โต๊ะกลม ค้อน รั้วจำลอง ลูกหมี ชายตื่นตัว (น้องม้วนซ้าย)',
 [bg('z48','#dbeafe','#fefce8','#a8a29e'), '<g transform="translate(222 64)"><rect width="34" height="64" fill="#78350f"/><rect x="4" y="6" width="26" height="14" rx="2" fill="#fef3c7"/><text x="17" y="16" text-anchor="middle" font-size="6" fill="#78350f" font-family="sans-serif" font-weight="900">ห้องลับ</text></g><g transform="translate(270 104)"><ellipse cx="30" cy="10" rx="32" ry="10" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/></g>', PANDA(170,144,.26),
  LETTER(56,64,'ไกล่เกลี่ยแบบลับในคดี',['ขอให้ทำเป็นการลับได้','ศาลตั้งผู้ประนีประนอม (ม.20 ทวิ)','เหมาะกับเรื่องเพื่อนบ้าน'],'#1d4ed8',136,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,898,'#fff',.4), vignette('z48')]+person('M',318,'#3b82f6','#d8a882','alert',glasses=True))
o+=P('n29venue','[ภาพประกอบนิทาน เย็นหน้าศาลจังหวัด บ้านมรดก เครื่องบินลำเล็กบนฟ้า หมุดตำแหน่งที่ดิน โทนม่วงอ่อนกับเหลือง แสงเย็น] อาคารศาล บ้านมรดก เครื่องบิน หมุดแผนที่ ลูกเป็ด หญิงตกใจ (น้องม้วนกลาง)',
 [bg('z49','#ede9fe','#fef9c3','#a8a29e'), COURTHOUSE(244,70,.5), '<g transform="translate(300 64)"><path d="M0 8l30 -6l4 4l-26 8z" fill="#94a3b8"/><path d="M12 6l6 -8h4l-2 8z" fill="#64748b"/></g><g transform="translate(306 104)"><path d="M0 0a10 10 0 0 1 20 0c0 8 -10 18 -10 18s-10 -10 -10 -18z" fill="#dc2626"/><circle cx="10" cy="0" r="4" fill="#fff"/></g>', DUCK(170,146,.26),
  STEPCARD(10,84,'1','ตั้งผู้จัดการมรดก','ศาลภูมิลำเนาผู้ตาย','#6d28d9',ICON('pen','#6d28d9')), ARROW(70,102,'#6d28d9'),
  STEPCARD(80,84,'2','อยู่ต่างประเทศ','ศาลที่ทรัพย์อยู่ (ม.4 ฉ)','#ca8a04',ICON('mag','#ca8a04')),
  NOTEBAR(10,128,'เตรียมเอกสารสิทธิ์และสัญญาให้ครบ','#6d28d9',128,-2),
  FLOOR('#4c1d95',.05), DUST(7,899,'#fff',.45), vignette('z49')]+person('W',292,'#8b5cf6','#e8b88f','shock'))
open('/home/claude/work/s963.js','w').write(o)
