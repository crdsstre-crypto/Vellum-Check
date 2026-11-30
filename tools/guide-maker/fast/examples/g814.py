import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('raapp','[ภาพประกอบนิทาน เช้าในคอนโด โทนเขียวฟ้า] แอปจองที่พัก รูปห้องเจ้าของ คืนละ 1,500',
 [bg('zx1x','#dcfce7','#e0f2fe','#8a9a8a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-26" y="-34" width="52" height="68" rx="7" fill="#0f172a"/><rect x="-22" y="-28" width="44" height="56" rx="3" fill="#fff"/><rect x="-18" y="-24" width="36" height="22" rx="2" fill="#bae6fd"/><rect x="-12" y="-14" width="14" height="8" fill="#f9a8d4"/><rect x="6" y="-20" width="8" height="10" fill="#fde68a"/><text y="8" font-size="6" font-weight="900" text-anchor="middle" fill="#0f766e">คืนละ 1,500</text><rect x="-14" y="14" width="28" height="9" rx="3" fill="#f43f5e"/><text y="20.5" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">จองเลย</text></g>', SEAL(128,104,'เช่าช่วง','#0f766e',-8,46),
  FLOOR('#134e4a',.06), DUST(7,814,'#fff',.5), vignette('zx1x')]+person('W',318,'#0d9488','#e8b896','think'))
o+=P('racancel','[ภาพประกอบนิทาน บ่ายที่ห้อง โทนส้มม่วง] แชตเจ้าของ เลิกสัญญาใน 15 วัน',
 [bg('zx2x','#ffedd5','#ede9fe','#a8988a'), CHAT(198,62,[('l','เห็นห้องในแอป'),('l','เลิกสัญญาใน 15 วัน'),('r','ขอโทษครับ ปิดแล้ว')],84,92,'#c2410c'), '<g transform="translate(128 106)"><circle cx="-8" r="10" fill="none" stroke="#a16207" stroke-width="3.4"/><path d="M2 0h22M18 0v7M22 0v5" stroke="#a16207" stroke-width="3.4"/></g>',
  FLOOR('#7c2d12',.07), vignette('zx2x')]+person('M',60,'#ea580c','#d8a882','sleepy'))
o+=P('raask','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนฟ้าชมพู] เช็กลิสต์ปล่อยเช่าถูกต้อง อัลปากา',
 [bg('zx3x','#e0f2fe','#fce7f3','#7a8aa8'), desk(240,134,100,'#0369a1'), LETTER(204,98,'ปล่อยเช่าต่อ',['ยินยอมเป็นหนังสือ','ข้อบังคับนิติ','กฎหมายที่พัก'],'#0369a1',84,-2,1,11), ALPACA(96,116,.62),
  FLOOR('#0c4a6e',.06), vignette('zx3x')]+person('W',292,'#0284c7','#e8b896','hmm'))
open('/home/claude/work/s814.js','w').write(o)
