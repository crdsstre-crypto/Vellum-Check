import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rhsign','[ภาพประกอบนิทาน เช้าหน้าบ้านเช่า โทนส้มฟ้า] ป้ายขายแล้วบนรั้ว สัญญาเช่า 2 ปี',
 [bg('zr4','#ffedd5','#e0f2fe','#a8988a',wall_tex=False), DOC(214,104,82,44,'สัญญาเช่า 2 ปี',[('ถึง ส.ค. 2570','#0369a1')],'#0284c7'), '<g transform="translate(128 104)"><rect x="-24" y="-12" width="48" height="30" fill="#fde68a" stroke="#92400e" stroke-width="2"/><path d="M-28 -12h56l-8 -12h-40z" fill="#c2410c"/><rect x="-18" y="-24" width="36" height="12" rx="2" fill="#dc2626" transform="rotate(-6)"/><text y="-15" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fff" transform="rotate(-6)">ขายแล้ว</text></g>',
  FLOOR('#7c2d12',.06), DUST(7,769,'#fff',.5), vignette('zr4')]+person('W',318,'#ea580c','#e8b896','star'))
o+=P('rhdeposit','[ภาพประกอบนิทาน บ่ายที่ประตูบ้าน โทนเขียวม่วง] ลูกศรส่งต่อสิทธิหน้าที่จากเจ้าของเดิมถึงเจ้าของใหม่',
 [bg('zr5','#dcfce7','#ede9fe','#8a9a8a'), '<g transform="translate(236 104)"><circle cx="-30" cy="-6" r="8" fill="#e8b896"/><path d="M-40 18q0 -16 10 -16t10 16z" fill="#64748b"/><circle cx="30" cy="-6" r="8" fill="#d8a882"/><path d="M20 18q0 -16 10 -16t10 16z" fill="#7c3aed"/><path d="M-16 0h30" stroke="#15803d" stroke-width="3"/><path d="M14 -5l8 5 -8 5z" fill="#15803d"/><text x="0" y="-12" font-size="5.5" font-weight="900" text-anchor="middle" fill="#15803d">สิทธิ+หน้าที่</text><text x="0" y="28" font-size="5.5" font-weight="900" text-anchor="middle" fill="#7c3aed">เงินประกัน 24,000</text></g>', SEAL(128,104,'ไม่ระงับ','#15803d',-8,50),
  FLOOR('#14532d',.07), vignette('zr5')]+person('M',60,'#16a34a','#d8a882','relief'))
o+=P('rhfolder','[ภาพประกอบนิทาน เย็นในบ้านเช่า โทนเหลืองชมพู] แฟ้มเอกสารผู้เช่า หอยทากแบกบ้าน',
 [bg('zr6','#fef9c3','#fce7f3','#a89a7a'), desk(240,134,100,'#a16207'), LETTER(204,98,'แฟ้มผู้เช่า',['สัญญาเช่า','สลิปค่าเช่า','ภาพสภาพบ้าน','ติดต่อเจ้าของใหม่'],'#a16207',82,-2,1,11), SNAIL(96,124,.8),
  FLOOR('#713f12',.06), vignette('zr6')]+person('W',292,'#ca8a04','#e8b896','cry'))
open('/home/claude/work/s769.js','w').write(o)
