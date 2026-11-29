import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('n18verbal','[ภาพประกอบนิทาน เช้าทางเดินดินผ่านสวนลุงข้างบ้าน รั้วไม้ไผ่ ป้ายขายที่ดิน โทนเขียวใบไม้กับเหลืองแดด แสงเช้ากรองใบไม้] ทางเดิน รั้วไผ่ ป้ายขาย กุญแจประตู กระรอก ชายอยากรู้ (น้องม้วนขวา)',
 [bg('n81','#dcfce7','#fef9c3','#a8a29e'), '<path d="M200 146 q40 -30 80 -36 t80 -10" stroke="#d6a46a" stroke-width="12" fill="none" stroke-linecap="round"/>'+''.join(f'<path d="M{214+i*14} 146v-34" stroke="#a16207" stroke-width="3"/>' for i in range(4)), SIGN(300,70,48,'ขายที่ดิน','#dc2626','#fff',7), SQUIRREL(330,130,.4),
  LETTER(122,64,'ลุงบอกให้ใช้ทาง',['ทรัพยสิทธิตั้งตามกฎหมาย (ม.1298)','ยกเลิก/ย้าย ต้องจดทะเบียน (ม.1301)'],'#15803d',140,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,707,'#fff',.45), vignette('n81'), FG('r','#166534',.12)]+person('M',60,'#16a34a','#d8a882','curious'))
o+=P('n18coowner','[ภาพประกอบนิทาน บ่ายหน้าบ้านมรดกสามพี่น้อง ประตูบ้านเปิด รูปครอบครัวสามคน ปฏิทิน 12 ปี โทนชมพูพีชกับฟ้าอ่อน แสงบ่ายอบอุ่น] ประตู กรอบรูปสามคน ปฏิทิน 12 ปี แมว หญิงดีใจ (น้องม้วนซ้าย)',
 [bg('n82','#fce7f3','#e0f2fe','#a8a29e'), '<g transform="translate(222 70)"><path d="M0 30l36 -26l36 26z" fill="#f9a8d4" stroke="#be185d" stroke-width="2"/><rect x="8" y="30" width="56" height="44" fill="#fff" stroke="#be185d" stroke-width="2"/><rect x="28" y="46" width="16" height="28" fill="#fbcfe8"/></g>', DAYRING(316,82,'12','ปี',.55,'#be185d',14), cat(170,150,'#fbbf24',.6),
  LETTER(56,64,'น้องใช้ทางคนเดียว',['เจ้าของรวมคนหนึ่งได้','→ ถือว่าทุกคนได้ (ม.1396)','อายุความ ใช้บททั่วไป (ม.1386)'],'#be185d',136,-2,1,12),
  FLOOR('#831843',.05), DUST(7,708,'#fff',.4), vignette('n82')]+person('W',318,'#ec4899','#e8b88f','joy'))
o+=P('n18raft','[ภาพประกอบนิทาน เย็นริมแม่น้ำ บ้านแพลอยน้ำ เสาผูกเชือก ป้าย 5 ตัน โทนฟ้าน้ำกับส้มอาทิตย์ตก แสงสะท้อนน้ำ] บ้านแพ น้ำกระเพื่อม ป้าย 5 ตัน เชือก นก ชายตั้งใจ (น้องม้วนกลาง)',
 [bg('n83','#bae6fd','#fed7aa','#78716c'), '<path d="M190 136 q20 -6 40 0 t40 0 t40 0 t40 0 t40 0 v14 h-200z" fill="#38bdf8" opacity=".7"/><g transform="translate(226 92)"><rect y="34" width="100" height="10" fill="#a16207"/><path d="M10 34v-20l40 -18l40 18v20z" fill="#fde68a" stroke="#a16207" stroke-width="2"/><rect x="42" y="16" width="16" height="18" fill="#fbbf24"/></g>', '<g transform="translate(300 70)"><circle r="12" fill="#fff" stroke="#0369a1" stroke-width="2"/><text y="3" text-anchor="middle" font-size="7" fill="#0369a1" font-family="sans-serif" font-weight="900">5ตัน</text></g>', bird(214,76,'#0ea5e9'),
  STEPCARD(10,84,'1','เรือ ≥ 5 ตัน/แพ','หลักจดทะเบียนเดียวกัน','#0369a1',ICON('pen','#0369a1')), ARROW(70,102,'#0369a1'),
  STEPCARD(80,84,'2','ตาม ม.1299–1301','โดยอนุโลม (ม.1302)','#c2410c',ICON('shield','#c2410c')),
  NOTEBAR(10,128,'ซื้อแพ → ถามหน่วยงานรับจดทะเบียน','#0369a1',128,-2),
  FLOOR('#0c4a6e',.05), DUST(7,709,'#fff',.45), vignette('n83')]+person('M',292,'#0ea5e9','#c99a74','focus',glasses=True))
open('/home/claude/work/s908.js','w').write(o)
