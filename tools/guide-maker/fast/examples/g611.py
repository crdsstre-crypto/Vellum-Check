import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('pcdeposit','[ภาพประกอบนิทาน โกดังผ้าขายส่ง ม้วนผ้าหลากสีตั้งเรียง ช่องการเงินศาลมีกระจก ปึกเงินหนึ่งแสนห้าหมื่นใส่ซอง ตาชั่งสองฝั่ง โทนเขียวเซจกับม่วงผ้าไหม แสงช่องการเงิน] ม้วนผ้า ช่องการเงิน ซองเงิน ลูกแมว หญิงวางเงิน (น้องม้วนขวา)',
 [bg('pc1','#dcfce7','#f3e8ff','#a8a29e'), ''.join(f'<rect x="{232+i*12}" y="{70}" width="10" height="56" rx="5" fill="{c}"/>' for i,c in enumerate(['#a78bfa','#f472b6','#34d399','#fbbf24'])), '<g transform="translate(290 66)"><rect width="50" height="44" rx="3" fill="#e2e8f0" stroke="#475569" stroke-width="2"/><rect x="8" y="8" width="34" height="18" fill="#bae6fd" opacity=".7"/><rect x="14" y="32" width="22" height="8" rx="2" fill="#475569"/><text x="25" y="20" text-anchor="middle" font-size="6.5" fill="#1e3a8a" font-family="sans-serif" font-weight="900">การเงิน</text></g>', envelope(296,116,.6,'#dcfce7','#86efac',-4), KITTEN(346,142,.36),
  LETTER(122,64,'วางเงินแล้วค่าศาล',['ค่าที่เกิดหลังวาง ไม่ต้องรับ','โจทก์รับเต็ม → จำเลยจ่าย','โจทก์สู้ต่อแล้วแพ้ → โจทก์จ่าย'],'#15803d',124,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,6111,'#fff',.4), vignette('pc1'), FG('r','#14532d',.12)]+person('W',60,'#22c55e','#e8b88f','calm'))
o+=P('pcaccept','[ภาพประกอบนิทาน รถส่งผ้าจอดหน้าบ้านลูกค้า ม้วนผ้าส่งมอบ ใบส่งของลงชื่อ หนังสือแจ้งศาล โทนฟ้าสดกับเหลืองมัสตาร์ด แสงบ่าย] รถส่งของ ม้วนผ้า ใบส่งของ ชายส่งของ (น้องม้วนซ้าย)',
 [bg('pc2','#e0f2fe','#fef08a','#a8a29e'), '<g transform="translate(232 82)"><rect width="56" height="34" rx="4" fill="#0284c7"/><rect x="56" y="10" width="22" height="24" rx="3" fill="#0369a1"/><circle cx="14" cy="38" r="7" fill="#1e293b"/><circle cx="62" cy="38" r="7" fill="#1e293b"/></g>', ''.join(f'<rect x="{296+i*10}" y="{60}" width="8" height="30" rx="4" fill="{c}"/>' for i,c in enumerate(['#fbbf24','#f87171','#a3e635'])),
  LETTER(56,64,'ส่งของแทนจ่ายเงิน',['ส่งแล้วแจ้งศาล ม.137','โจทก์พอใจ → จำเลยจ่ายค่าศาล','ศาลเห็นว่าครบ → โจทก์จ่าย'],'#0369a1',146,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(6,6112,'#fff',.4), vignette('pc2')]+person('M',318,'#0ea5e9','#d8a882','calm'))
o+=P('pcappeal','[ภาพประกอบนิทาน หน้าศาลอุทธรณ์ บันไดหินอ่อน กระปุกออมสินวางเงินเพิ่ม ปฏิทินสิบวัน หนังสือตั้งผู้แทนรับเงิน โทนครามเข้มกับชมพูกุหลาบ แสงเย็น] บันได กระปุก ปฏิทิน ชายคิด (น้องม้วนกลาง)',
 [bg('pc3','#e0e7ff','#ffe4e6','#57534e'), ''.join(f'<rect x="{228+i*8}" y="{126-i*10}" width="{120-i*16}" height="10" fill="#f1f5f9" stroke="#94a3b8"/>' for i in range(4)), PIGGY(296,88,.8,'#fda4af','เพิ่ม'),
  STEPCARD(10,84,'1','ตั้งผู้แทนรับเงิน','หนังสือยื่นศาล ม.63','#4338ca',ICON('pen','#4338ca')), ARROW(70,102,'#e0e7ff'),
  STEPCARD(80,84,'2','อุทธรณ์','วางค่าเพิ่ม ม.233','#be123c',ICON('coin','#be123c')),
  NOTEBAR(10,128,'ไม่วางเพิ่ม → ยกอุทธรณ์','#be123c',140,-2),
  FLOOR('#000',.12), DUST(7,6113,'#e0e7ff',.45), vignette('pc3')]+person('M',292,'#6366f1','#d8a882','calm'))
open('/home/claude/work/s611.js','w').write(o)
