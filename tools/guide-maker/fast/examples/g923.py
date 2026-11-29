import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('n21evict','[ภาพประกอบนิทาน เช้าหน้าทาวน์เฮาส์ที่ประมูลได้ ป้ายกรมบังคับคดี ผ้าม่านยังแขวน กุญแจในมือ โทนพีชกับฟ้าคราม แสงเช้า] ทาวน์เฮาส์ ป้ายขายทอดตลาด กุญแจ รองเท้าหน้าประตู ลูกสุนัข หญิงตรวจสอบถือกุญแจ (น้องม้วนขวา)',
 [bg('n11','#ffedd5','#e0f2fe','#a8a29e'), '<g transform="translate(280 66)"><path d="M0 24l30 -22l30 22z" fill="#fb923c"/><rect x="6" y="24" width="48" height="56" fill="#fff7ed" stroke="#c2410c" stroke-width="2"/><rect x="22" y="48" width="16" height="32" fill="#c2410c"/><rect x="12" y="32" width="12" height="10" fill="#bae6fd"/><rect x="36" y="32" width="12" height="10" fill="#bae6fd"/></g>', SIGN(214,96,56,'ขายทอดตลาด','#0369a1','#fff',7), dog(230,152,'#d6a46a',.5),
  LETTER(122,122,'เจ้าของเดิมไม่ยอมออก',['ยื่นคำขอฝ่ายเดียว ออกหมาย (ม.334)'],'#c2410c',136,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,767,'#fff',.45), vignette('n11')]+person('W',60,'#f97316','#e8b88f','inspect'))
o+=P('n21condo','[ภาพประกอบนิทาน บ่ายในล็อบบี้คอนโด ใบแจ้งหนี้ค่าส่วนกลาง ประตูห้องชุด ตู้จดหมาย โทนม่วงลาเวนเดอร์กับเหลืองนวล แสงล็อบบี้] ใบแจ้งหนี้ ตู้จดหมาย ประตูห้อง ปากกา ลูกโคอาล่า ชายจดจ่อ (น้องม้วนซ้าย)',
 [bg('n12','#ede9fe','#fef9c3','#a8a29e'), '<g transform="translate(286 70)"><rect width="40" height="70" fill="#c4b5fd" stroke="#6d28d9" stroke-width="2"/><circle cx="32" cy="38" r="2.4" fill="#6d28d9"/><text x="20" y="16" text-anchor="middle" font-size="7" fill="#4c1d95" font-family="sans-serif" font-weight="900">1203</text></g><g transform="translate(222 92) rotate(-6)"><rect width="40" height="34" rx="2" fill="#fff" stroke="#6d28d9"/><text x="20" y="14" text-anchor="middle" font-size="6" fill="#6d28d9" font-family="sans-serif" font-weight="900">ค่าส่วนกลาง</text><text x="20" y="26" text-anchor="middle" font-size="8" fill="#dc2626" font-family="sans-serif" font-weight="900">ค้าง</text></g>', KOALA(170,98,.35),
  LETTER(56,64,'คอนโดค้างค่าส่วนกลาง',['นิติบุคคลแจ้งหนี้ก่อนขาย','เจ้าพนักงานแจ้งแก้ทะเบียน (ม.335)'],'#6d28d9',140,-2,1,12),
  FLOOR('#4c1d95',.05), DUST(7,768,'#fff',.4), vignette('n12')]+person('M',318,'#8b5cf6','#d8a882','focus'))
o+=P('n21online','[ภาพประกอบนิทาน เย็นในบ้าน แล็ปท็อปเปิดหน้าประมูลออนไลน์ ค้อนประมูล ตราประทับ โทนเขียวเซจกับทองอ่อน แสงจอ] แล็ปท็อป ค้อนประมูล ตราประทับ คำเตือนเพจปลอม เต่า หญิงโล่งใจ (น้องม้วนกลาง)',
 [bg('n13','#dcfce7','#fef3c7','#a8a29e'), '<g transform="translate(226 84)"><rect width="66" height="40" rx="3" fill="#1e293b"/><rect x="4" y="4" width="58" height="32" fill="#bbf7d0"/><text x="33" y="24" text-anchor="middle" font-size="8" fill="#15803d" font-family="sans-serif" font-weight="900">ประมูล</text><rect x="-6" y="40" width="78" height="5" rx="2" fill="#475569"/></g>', TURTLE(330,140,.32),
  STEPCARD(10,84,'1','ขายทอดตลาด','หรือขายออนไลน์ (ม.331)','#15803d',ICON('coin','#15803d')), ARROW(70,102,'#15803d'),
  STEPCARD(80,84,'2','ระวังเพจปลอม','ใช้ช่องทางทางการ','#dc2626',ICON('shield','#dc2626')),
  NOTEBAR(10,128,'ห้ามเปลี่ยนกุญแจ/ขนของเอง','#15803d',124,-2),
  FLOOR('#14532d',.05), DUST(7,769,'#fff',.45), vignette('n13')]+person('W',292,'#22c55e','#e8b88f','relief'))
open('/home/claude/work/s923.js','w').write(o)
