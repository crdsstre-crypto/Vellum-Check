import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('w21freezer','[ภาพประกอบนิทาน กลางคืนในห้องเย็นโรงงานอาหาร ไอเย็นลอย หมวกนิรภัย ป้ายข้อเรียกร้อง โทนฟ้าน้ำแข็งกับส้มเซฟตี้ แสงไฟห้องเย็น] ประตูห้องเย็น เกล็ดน้ำแข็ง หมวกนิรภัย ป้ายข้อเรียกร้อง เพนกวิน หญิงสงบ (น้องม้วนขวา)',
 [bg('w11','#e0f2fe','#ffedd5','#94a3b8'), '<g transform="translate(286 66)"><rect width="56" height="80" rx="3" fill="#cbd5e1" stroke="#475569" stroke-width="2"/><rect x="44" y="34" width="6" height="16" rx="2" fill="#475569"/>'+''.join(f'<path d="M{12+i*14} {12+(i%2)*14}l4 4m0 -4l-4 4" stroke="#fff" stroke-width="1.6"/>' for i in range(3))+'</g>', SIGN(214,92,58,'ข้อเรียกร้อง','#ea580c','#fff',7), PENGUIN(230,140,.35),
  LETTER(122,116,'ย้ายไปห้องเย็นหลังยื่นข้อเรียกร้อง',['กลั่นแกล้ง → จำคุก ≤ 6 เดือน (ม.121,158)'],'#0369a1',150,-2,1,12),
  FLOOR('#0c4a6e',.06), DUST(7,761,'#fff',.55), vignette('w11')]+person('W',60,'#0ea5e9','#e8b88f','calm'))
o+=P('w21threat','[ภาพประกอบนิทาน บ่ายในห้องหัวหน้างาน ใบลาออกจากสหภาพวางบนโต๊ะ ป้ายชื่อหัวหน้า โทนแดงอิฐกับครีม แสงไฟห้อง] ใบลาออก ปากกา ป้ายชื่อ นาฬิกา แมวส้ม ชายจดจ่อ (น้องม้วนซ้าย)',
 [bg('w12','#fee2e2','#fefce8','#a8a29e'), desk(204,128,110,'#7f1d1d'), '<g transform="translate(232 98) rotate(-6)"><rect width="34" height="30" rx="2" fill="#fff" stroke="#b91c1c"/><text x="17" y="13" text-anchor="middle" font-size="6" fill="#b91c1c" font-family="sans-serif" font-weight="900">ลาออก</text><text x="17" y="22" text-anchor="middle" font-size="6" fill="#b91c1c" font-family="sans-serif" font-weight="900">สหภาพ</text></g>', cat(170,150,'#fb923c',.6),
  LETTER(56,64,'ขู่ให้ออกจากสหภาพ',['ผิด ม.122 → ≤ 6 เดือน (ม.159)','ข้อตกลงมีผล ห้ามเลิกจ้าง (ม.123)'],'#b91c1c',136,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,762,'#fff',.4), vignette('w12')]+person('M',318,'#ef4444','#d8a882','focus',glasses=True))
o+=P('w21merge','[ภาพประกอบนิทาน เย็นที่ห้องประชุมใหญ่ ธงสหภาพสองผืนมาผูกรวมกัน แฟ้มข้อบังคับ โทนเขียวมรกตกับม่วงอ่อน แสงอบอุ่น] ธงสองผืน เชือกผูก แฟ้ม จับมือ หมีแพนด้า หญิงกังวลถือแฟ้ม (น้องม้วนกลาง)',
 [bg('w13','#d1fae5','#ede9fe','#a8a29e'), '<g transform="translate(224 70)"><path d="M0 0v70" stroke="#475569" stroke-width="2.4"/><path d="M0 2h30l-6 10l6 10h-30z" fill="#059669"/></g><g transform="translate(300 70)"><path d="M0 0v70" stroke="#475569" stroke-width="2.4"/><path d="M0 2h30l-6 10l6 10h-30z" fill="#7c3aed"/></g><path d="M226 120 q38 -14 76 0" stroke="#ca8a04" stroke-width="3" fill="none"/>', PANDA(330,142,.35),
  STEPCARD(10,84,'1','นายจ้าง/กิจการเดียวกัน','ควบรวมได้ (ม.109)','#059669',ICON('shield','#059669')), ARROW(70,102,'#059669'),
  STEPCARD(80,84,'2','ขั้นตอนควบ/เลิก','ม.77–85 อนุโลม','#7c3aed',ICON('pen','#7c3aed')),
  NOTEBAR(10,128,'จดลำดับเวลา: ยื่นข้อเรียกร้อง → ถูกกลั่นแกล้ง','#059669',140,-2),
  FLOOR('#064e3b',.05), DUST(7,763,'#fff',.45), vignette('w13')]+person('W',292,'#10b981','#e8b88f','worried'))
open('/home/claude/work/s921.js','w').write(o)
