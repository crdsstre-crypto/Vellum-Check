import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('b22creditor','[ภาพประกอบนิทาน เช้าที่สำนักงานเขต แบบหนังสือสละมรดก บิลบัตรเครดิตกองโต โฉนดที่ดินของพ่อ โทนเขียวมิ้นต์กับแดงอิฐ แสงเช้า] หนังสือสละมรดก บิลบัตร โฉนด กุญแจ จิ้งจอก ชายจดจ่อ (น้องม้วนขวา)',
 [bg('b21','#d1fae5','#fee2e2','#a8a29e'), '<g transform="translate(222 74)">'+''.join(f'<rect x="{i*5}" y="{i*-5}" width="34" height="24" rx="2" fill="#fecaca" stroke="#b91c1c" transform="rotate({-6+i*4})"/>' for i in range(3))+'</g><g transform="translate(286 92)"><rect width="40" height="30" rx="2" fill="#fff" stroke="#047857" stroke-width="2"/><text x="20" y="18" text-anchor="middle" font-size="8" fill="#047857" font-family="sans-serif" font-weight="900">สละ</text></g>', FOX(330,140,.35),
  LETTER(122,126,'สละมรดกหนีหนี้บัตร',['เจ้าหนี้ขอเพิกถอนได้ (ม.1614)'],'#047857',122,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,784,'#fff',.45), vignette('b21')]+person('M',60,'#10b981','#d8a882','focus'))
o+=P('b22partial','[ภาพประกอบนิทาน บ่ายในบ้านพ่อแม่ ผังครอบครัวสามรุ่น ลูกศรส่งต่อจากพ่อไปหลาน โทนชมพูพีชกับฟ้าอ่อน แสงบ่ายอุ่น] ผังครอบครัว ลูกศร โฉนดครึ่งใบ กรรไกร กระต่าย หญิงโล่งใจ (น้องม้วนซ้าย)',
 [bg('b22','#ffe4e6','#e0f2fe','#a8a29e'), '<g transform="translate(226 70)"><rect width="80" height="56" rx="3" fill="#fff" stroke="#be123c"/><circle cx="40" cy="12" r="6" fill="#be123c"/><circle cx="20" cy="30" r="5" fill="#fb7185"/><circle cx="60" cy="30" r="5" fill="#94a3b8"/><circle cx="60" cy="48" r="5" fill="#fb7185"/><path d="M40 18L20 25M40 18L60 25M60 35v8" stroke="#475569"/><path d="M54 24l12 12M66 24l-12 12" stroke="#dc2626" stroke-width="2"/></g>', RABBIT(170,144,.32),
  LETTER(56,64,'สละบางส่วน/ลูกรับแทน',['บางส่วน/มีเงื่อนไขไม่ได้ (ม.1613)','ทายาทโดยธรรมสละ → ลูกรับแทน','ผู้รับพินัยกรรมสละ → ลูกไม่ได้'],'#be123c',140,-2,1,12),
  FLOOR('#881337',.05), DUST(7,785,'#fff',.4), vignette('b22')]+person('W',318,'#f43f5e','#e8b88f','relief'))
o+=P('b22minor','[ภาพประกอบนิทาน เย็นหน้าศาลเยาวชนและครอบครัว เด็กกับพ่อแม่ถือคำร้อง กล่องของขวัญมรดก โทนเหลืองนวลกับม่วงอ่อน แสงเย็น] อาคารศาล คำร้อง กล่องของขวัญ ป้ายห้าม ลูกเป็ด หญิงกังวล (น้องม้วนกลาง)',
 [bg('b23','#fef9c3','#ede9fe','#a8a29e'), COURTHOUSE(280,66,.5), box(222,112,30,26,'#c4b5fd','#6d28d9'), DUCK(330,140,.32),
  STEPCARD(10,84,'1','ผู้เยาว์สละ','ต้องอนุมัติศาล (ม.1611)','#6d28d9',ICON('shield','#6d28d9')), ARROW(70,102,'#6d28d9'),
  STEPCARD(80,84,'2','ขายสิทธิล่วงหน้า','ทำไม่ได้ (ม.1619)','#dc2626',ICON('pen','#dc2626')),
  NOTEBAR(10,128,'สละแล้วถอนไม่ได้ คิดให้ดี','#6d28d9',124,-2),
  FLOOR('#4c1d95',.05), DUST(7,786,'#fff',.45), vignette('b23')]+person('W',292,'#8b5cf6','#e8b88f','worried'))
open('/home/claude/work/s927.js','w').write(o)
