import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('raheat','[ภาพประกอบนิทาน บ่ายร้อนในห้องเช่า โทนส้มแดง] แอร์ไม่เย็น เทอร์โมมิเตอร์ 35 องศา',
 [bg('zg1x','#ffedd5','#fee2e2','#a8887a',wall_tex=False), '<g transform="translate(214 98)"><rect x="-40" y="-22" width="80" height="22" rx="4" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/><path d="M-32 -4h64" stroke="#cbd5e1" stroke-width="2"/><text y="-9" font-size="6" font-weight="900" text-anchor="middle" fill="#dc2626">ไม่เย็น</text>'+''.join(f'<path d="M{-24+i*16} 6q4 6 0 12q-4 6 0 12" stroke="#f97316" stroke-width="2" fill="none"/>' for i in range(4))+'</g>', '<g transform="translate(128 104)"><rect x="-4" y="-26" width="8" height="40" rx="4" fill="#fff" stroke="#dc2626" stroke-width="2"/><rect x="-2" y="-10" width="4" height="22" fill="#dc2626"/><circle cy="18" r="7" fill="#dc2626"/><text x="14" y="-14" font-size="8" font-weight="900" fill="#dc2626">35°</text></g>',
  FLOOR('#7c2d12',.07), DUST(7,839,'#fff',.4), vignette('zg1x')]+person('W',318,'#ea580c','#e8b896','laugh'))
o+=P('racall','[ภาพประกอบนิทาน เย็นที่ห้อง โทนฟ้าเขียว] แชตแจ้งเจ้าของพร้อมคลิป ขอช่างใน 3 วัน',
 [bg('zh2x','#e0f2fe','#dcfce7','#7a8aa8'), CHAT(198,62,[('r','แอร์ไม่เย็นตั้งแต่ 12 เม.ย.'),('r','ขอช่างใน 3 วันครับ'),('l','พรุ่งนี้ช่างเข้าค่ะ')],84,92,'#0369a1'), '<g transform="translate(128 106)"><rect x="-18" y="-14" width="36" height="28" rx="3" fill="#0f172a"/><path d="M-4 -6v12l10 -6z" fill="#fff"/></g>',
  FLOOR('#0c4a6e',.07), vignette('zh2x')]+person('M',60,'#0284c7','#d8a882','think'))
o+=P('rachat','[ภาพประกอบนิทาน กลางคืนเย็นสบาย โทนม่วงฟ้า] เช็กลิสต์ของในห้องเช่าเสีย วอลรัส',
 [bg('zi3x','#ede9fe','#e0f2fe','#8a7aa8'), desk(240,134,100,'#7c3aed'), LETTER(204,98,'ของในห้องเสีย',['แจ้งเป็นข้อความ+คลิป','ขอวันช่างเข้า','เก็บใบเสร็จ'],'#7c3aed',86,-2,1,11), WALRUS(96,122,.8),
  FLOOR('#3b0764',.06), vignette('zi3x')]+person('W',292,'#7c3aed','#e8b896','shock'))
open('/home/claude/work/s839.js','w').write(o)
