import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('oltemple','[ภาพประกอบนิทาน เช้าหน้าโบสถ์ โทนเหลืองส้ม] ผ้าไตรจีวรพับ ใบขอลา',
 [bg('za4','#fef9c3','#ffedd5','#a89a7a',wall_tex=False), DOC(214,104,82,44,'ใบขอลา',[('อุปสมบท 15 วัน','#c2410c'),('5–19 ม.ค.','#a16207')],'#ea580c'), '<g transform="translate(128 108)"><rect x="-22" y="-6" width="44" height="12" rx="2" fill="#f97316"/><rect x="-20" y="-16" width="40" height="11" rx="2" fill="#fb923c"/><rect x="-18" y="-25" width="36" height="10" rx="2" fill="#fdba74"/><path d="M-26 6h52v6h-52z" fill="#a16207"/></g>',
  FLOOR('#7c2d12',.06), DUST(7,772,'#fff',.5), vignette('za4')]+person('W',318,'#ea580c','#e8b896','firm'))
o+=P('olpay','[ภาพประกอบนิทาน บ่ายที่ฝ่ายบุคคล โทนฟ้าเขียว] แถบ 15 วัน แบ่งลากิจ 3 พักร้อน 6 ไม่รับค่าจ้าง 6',
 [bg('za5','#e0f2fe','#dcfce7','#7a9a9a'), '<g transform="translate(236 104)"><text y="-22" font-size="7" font-weight="900" text-anchor="middle" fill="#0369a1">ลาบวช 15 วัน</text>'+''.join(f'<rect x="{-42+i*5.6}" y="-14" width="5" height="18" rx="1" fill="{"#16a34a" if i<3 else ("#0284c7" if i<9 else "#cbd5e1")}"/>' for i in range(15))+'<text x="-34" y="16" font-size="5.5" font-weight="900" text-anchor="middle" fill="#16a34a">ลากิจ 3</text><text x="-4" y="16" font-size="5.5" font-weight="900" text-anchor="middle" fill="#0284c7">พักร้อน 6</text><text x="28" y="16" font-size="5.5" font-weight="900" text-anchor="middle" fill="#64748b">ไม่รับเงิน 6</text></g>', DAYRING(128,104,'3','วัน',.5,'#16a34a',18),
  FLOOR('#0c4a6e',.07), vignette('za5')]+person('M',60,'#0284c7','#d8a882','wink'))
o+=P('olplan','[ภาพประกอบนิทาน เย็นที่บ้าน โทนชมพูม่วง] ปฏิทินวงวันบวช ใบส่งมอบงาน แพะน้อย',
 [bg('za6','#fce7f3','#ede9fe','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'ก่อนลา',['ขอเป็นหนังสือ','ส่งมอบงาน','ยืนยันวันกลับ','เก็บใบอนุมัติ'],'#be185d',80,-2,1,11), GOAT(96,124,.55),
  FLOOR('#831843',.06), vignette('za6')]+person('W',292,'#db2777','#e8b896','sleepy'))
open('/home/claude/work/s772.js','w').write(o)
