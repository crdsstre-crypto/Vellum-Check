import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('f24ticket','[ภาพประกอบนิทาน คืนหน้าฮอลล์คอนเสิร์ต ประตูสแกนไฟแดง บัตรบนมือถือขึ้นกากบาท แท่งไฟ โทนม่วงนีออนกับชมพู แสงไฟเวที] ประตูสแกน มือถือบัตร แท่งไฟ ไฟเวที นกฮูก หญิงมีหวัง (น้องม้วนขวา)',
 [bg('u65','#3b0764','#fce7f3','#57534e'), '<g transform="translate(228 70)"><rect width="16" height="60" rx="3" fill="#a78bfa"/><rect x="44" width="16" height="60" rx="3" fill="#a78bfa"/><circle cx="30" cy="12" r="7" fill="#ef4444"/><path d="M26 8l8 8M34 8l-8 8" stroke="#fff" stroke-width="2"/></g><g transform="translate(300 94)"><rect width="26" height="44" rx="4" fill="#1e293b"/><rect x="3" y="5" width="20" height="30" fill="#f9a8d4"/></g>', OWL(214,140,.32),
  LETTER(122,106,'บัตรสแกนไม่ผ่าน',['ปลอมตั๋วเข้างาน ≤ 1 ปี (ม.259)','ขายต่อ ≤ 1 ปี (ม.260)'],'#a21caf',128,-2,1,12),
  FLOOR('#000',.14), DUST(7,825,'#f5d0fe',.4), vignette('u65')]+person('W',60,'#d946ef','#e8b88f','hopeful'))
o+=P('f24bus','[ภาพประกอบนิทาน บ่ายสถานีขนส่ง รถทัวร์สองชั้น ตั๋วถูกแก้วันที่ ตราใช้แล้วถูกลบ โทนเหลืองมัสตาร์ดกับฟ้า แสงบ่าย] รถทัวร์ ตั๋วแก้วันที่ ยางลบ ป้ายชานชาลา ลูกวัว ชายครุ่นคิด (น้องม้วนซ้าย)',
 [bg('u66','#fef3c7','#dbeafe','#a8a29e'), '<g transform="translate(214 74)"><rect width="90" height="44" rx="8" fill="#0ea5e9"/>'+''.join(f'<rect x="{8+i*20}" y="8" width="14" height="12" rx="2" fill="#e0f2fe"/>' for i in range(4))+'<circle cx="20" cy="46" r="7" fill="#1e293b"/><circle cx="70" cy="46" r="7" fill="#1e293b"/></g>', doc(262,120,'ตั๋ว','#ca8a04',6,40,24), CALF(170,142,.28),
  LETTER(56,64,'แก้วันที่ตั๋วรถ',['ปลอม/แปลงตั๋ว ≤ 2 ปี (ม.258)','ลบตรา ใช้แล้ว ก็ผิด','คนใช้ตั๋ว ≤ 1 ปี (ม.260)'],'#ca8a04',134,-2,1,12),
  FLOOR('#713f12',.05), DUST(7,826,'#fff',.4), vignette('u66')]+person('M',318,'#eab308','#d8a882','think',glasses=True))
o+=P('f24tool','[ภาพประกอบนิทาน เย็นในห้องเก็บของ เครื่องพิมพ์บัตร ม้วนกระดาษลายน้ำ กล่องแสตมป์จากต่างประเทศ โทนเทาเขียวกับส้ม แสงไฟนีออน] เครื่องพิมพ์ ม้วนกระดาษ กล่องพัสดุนอก แสตมป์ ลูกแกะ หญิงตกใจ (น้องม้วนกลาง)',
 [bg('u67','#e2e8f0','#ffedd5','#78716c'), copier(244,146), box(292,108,40,30,'#fdba74','#c2410c'), '<g transform="translate(300 90)"><rect width="24" height="16" fill="#fff" stroke="#c2410c" stroke-dasharray="2 2"/></g>', LAMB(330,146,.28),
  STEPCARD(10,84,'1','มีเครื่องปลอมตั๋ว','≤ 2 ปี (ม.261)','#475569',ICON('pen','#475569')), ARROW(70,102,'#475569'),
  STEPCARD(80,84,'2','นำเข้าแสตมป์ปลอม','1–10 ปี (ม.255)','#c2410c',ICON('mag','#c2410c')),
  NOTEBAR(10,128,'ซื้อจากช่องทางทางการเท่านั้น','#475569',124,-2),
  FLOOR('#334155',.08), DUST(7,827,'#fff',.35), vignette('u67')]+person('W',292,'#64748b','#e8b88f','shock'))
open('/home/claude/work/s939.js','w').write(o)
