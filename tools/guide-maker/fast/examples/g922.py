import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('b21object','[ภาพประกอบนิทาน เช้าในฝ่ายบัญชีบริษัท ซองคำสั่งอายัด สลิปโอนครบ ปฏิทิน 15 วัน โทนส้มพีชกับเทาเงิน แสงเช้า] ซองคำสั่งอายัด สลิปโอน ปฏิทิน 15 วัน เครื่องคิดเลข นกฮูก ชายตรวจสอบ (น้องม้วนขวา)',
 [bg('b11','#ffedd5','#e5e7eb','#a8a29e'), envelope(226,72,.9,'#fff','#fed7aa',-6), DAYRING(306,90,'15','วัน',.6,'#c2410c',14), OWL(330,140,.35),
  LETTER(122,110,'ถูกอายัดเงินที่จ่ายแล้ว',['คัดค้านต่อศาลใน 15 วัน (ม.325)'],'#c2410c',130,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,764,'#fff',.45), vignette('b11')]+person('M',60,'#f97316','#d8a882','inspect'))
o+=P('b21average','[ภาพประกอบนิทาน บ่ายที่กรมบังคับคดี ทรัพย์ที่ถูกยึดติดป้าย คิวเจ้าหนี้ แม่กุญแจ โทนฟ้าครามกับเหลืองอ่อน แสงฟลูออเรสเซนต์] ทรัพย์ติดป้ายยึด แม่กุญแจ คิวเจ้าหนี้ ตาชั่งแบ่ง กระต่าย หญิงมีหวัง (น้องม้วนซ้าย)',
 [bg('b12','#dbeafe','#fef9c3','#a8a29e'), '<g transform="translate(226 96)"><rect width="50" height="40" rx="3" fill="#cbd5e1" stroke="#475569"/><rect x="10" y="-10" width="30" height="14" rx="2" fill="#dc2626"/><text x="25" y="0" text-anchor="middle" font-size="7" fill="#fff" font-family="sans-serif" font-weight="900">ยึด</text></g>', '<g transform="translate(296 104)"><rect width="22" height="20" rx="3" fill="#ca8a04"/><path d="M5 0v-6a6 6 0 0 1 12 0v6" stroke="#ca8a04" stroke-width="3" fill="none"/></g>', RABBIT(170,144,.35),
  LETTER(56,64,'เจ้าหนี้รายที่สอง',['ห้ามยึดซ้ำ → ขอเฉลี่ย (ม.326)','ยื่นช้า → ขอเงินที่เหลือ (ม.329)'],'#1d4ed8',136,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,765,'#fff',.4), vignette('b12')]+person('W',318,'#3b82f6','#e8b88f','hopeful'))
o+=P('b21fresh','[ภาพประกอบนิทาน เย็นที่ลานจอดรถ กระบะเต็มลังผลไม้สด แมลงวันบินวน ป้ายขายทันที โทนเขียวมะนาวกับชมพูอ่อน แสงเย็น] กระบะผลไม้ ลังมะม่วง ป้ายขายด่วน ตาชั่ง ลูกแกะ ชายสงบ (น้องม้วนกลาง)',
 [bg('b13','#ecfccb','#fce7f3','#a8a29e'), '<g transform="translate(214 104)"><rect width="70" height="22" rx="3" fill="#94a3b8"/><path d="M70 6h18l8 10v8h-26z" fill="#64748b"/><circle cx="14" cy="26" r="6" fill="#1e293b"/><circle cx="76" cy="26" r="6" fill="#1e293b"/>'+''.join(f'<circle cx="{8+i*10}" cy="-4" r="5" fill="{c}"/>' for i,c in enumerate(['#facc15','#fb923c','#a3e635','#facc15','#fb923c','#a3e635']))+'</g>', SIGN(296,70,48,'ขายด่วน','#65a30d','#fff',8), LAMB(330,142,.32),
  STEPCARD(10,84,'1','ของสด/เสียง่าย','ขายได้ทันที (ม.332)','#65a30d',ICON('clock','#65a30d')), ARROW(70,102,'#65a30d'),
  STEPCARD(80,84,'2','ทรัพย์อื่น','ทอดตลาด/ออนไลน์ (ม.331)','#db2777',ICON('coin','#db2777')),
  NOTEBAR(10,128,'ตรวจว่าทรัพย์ลูกหนี้ถูกยึดอยู่แล้วไหม','#65a30d',132,-2),
  FLOOR('#365314',.05), DUST(7,766,'#fff',.45), vignette('b13')]+person('M',292,'#84cc16','#c99a74','calm'))
open('/home/claude/work/s922.js','w').write(o)
