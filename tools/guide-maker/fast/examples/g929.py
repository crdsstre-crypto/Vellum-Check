import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('f22prop','[ภาพประกอบนิทาน คืนในห้องนอน จอมือถือร้านขายแบงก์ประกอบฉากเหมือนจริง ปึกแบงก์บนโต๊ะ แว่นขยาย โทนเขียวธนบัตรกับม่วงจอ แสงจอ] จอร้านค้า ปึกแบงก์ แว่นขยาย ป้ายพร็อพ นกฮูก หญิงตรวจสอบ (น้องม้วนขวา)',
 [bg('f21','#312e81','#dcfce7','#57534e'), CHAT(220,66,[('l','แบงก์พร็อพ เหมือนจริง 100%'),('l','ส่งฟรี')],62,60,'#15803d'), '<g transform="translate(290 116)">'+''.join(f'<rect x="{i*3}" y="{-i*3}" width="38" height="20" rx="2" fill="#86efac" stroke="#15803d"/>' for i in range(3))+'</g>', OWL(214,130,.35),
  LETTER(122,104,'แบงก์ประกอบฉากเหมือนจริง',['ทำ/ขายบัตรคล้ายธนบัตร ≤ 1 ปี (ม.249)'],'#15803d',140,-2,1,12),
  FLOOR('#000',.14), DUST(7,790,'#bbf7d0',.4), vignette('f21')]+person('W',60,'#22c55e','#e8b88f','inspect'))
o+=P('f22tools','[ภาพประกอบนิทาน บ่ายในโกดังมืด เครื่องพิมพ์ใหญ่ ม้วนกระดาษพิเศษ แท่งหมึก โทนเทาเหล็กกับแดงเตือน แสงหลอดเดี่ยว] เครื่องพิมพ์ ม้วนกระดาษ ขวดหมึก เหรียญ แรคคูน ชายกังวล (น้องม้วนซ้าย)',
 [bg('f22','#e5e7eb','#fecaca','#78716c'), copier(250,146), '<g transform="translate(296 96)"><rect width="16" height="40" rx="8" fill="#f8fafc" stroke="#64748b"/><circle cx="8" cy="20" r="4" fill="#64748b"/></g>', coins(222,132,3), RACCOON(170,140,.35),
  LETTER(56,64,'ขายเครื่องพิมพ์+สอนทำ',['เครื่องมือปลอมเงิน 5–15 ปี (ม.246)','ปลอมแล้วใช้เอง กระทงเดียว (ม.248)'],'#b91c1c',140,-2,1,12),
  FLOOR('#334155',.08), DUST(7,791,'#fff',.35), vignette('f22')]+person('M',318,'#64748b','#d8a882','worried'))
o+=P('f22alter','[ภาพประกอบนิทาน เช้าที่ตลาดนัด แม่ค้าส่องแบงก์ใต้ไฟ UV ตัวเลขถูกแก้ ตราประทับแจ้งความ โทนส้มตลาดกับม่วงไฟ UV แสงเช้า] ไฟ UV ธนบัตรแก้เลข ตราประทับ เต็นท์ตลาด ลูกหมู หญิงอยากรู้ (น้องม้วนกลาง)',
 [bg('f23','#ffedd5','#ede9fe','#a8a29e'), awning(200,350,58,'#f97316','#fff'), '<g transform="translate(232 92) rotate(-6)"><rect width="50" height="24" rx="2" fill="#bbf7d0" stroke="#15803d"/><text x="25" y="16" text-anchor="middle" font-size="9" fill="#15803d" font-family="sans-serif" font-weight="900"><tspan text-decoration="line-through">20</tspan> 1000</text></g><g transform="translate(296 104)"><rect width="30" height="16" rx="3" fill="#7c3aed"/><path d="M4 16l-4 14M26 16l4 14" stroke="#a78bfa" stroke-width="2"/></g>', PIGLET(330,140,.4),
  STEPCARD(10,84,'1','แก้เลขธนบัตร','แปลงเงินตรา (ม.241)','#c2410c',ICON('mag','#c2410c')), ARROW(70,102,'#c2410c'),
  STEPCARD(80,84,'2','เงินต่างประเทศ','โทษกึ่งหนึ่ง (ม.247)','#7c3aed',ICON('coin','#7c3aed')),
  NOTEBAR(10,128,'ได้แบงก์ปลอม → แจ้งตำรวจ ไม่ใช้ต่อ','#c2410c',132,-2),
  FLOOR('#7c2d12',.05), DUST(7,792,'#fff',.45), vignette('f23')]+person('W',292,'#f97316','#e8b88f','curious'))
open('/home/claude/work/s929.js','w').write(o)
