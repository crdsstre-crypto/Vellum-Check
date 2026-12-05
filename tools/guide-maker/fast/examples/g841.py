import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cbcat','[ภาพประกอบนิทาน เช้าหน้าบ้านรับเลี้ยงสัตว์ โทนชมพูครีม] ป้ายรับเลี้ยงสัตว์ กรงแมว',
 [bg('zm1x','#fce7f3','#fef3c7','#a88a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-44" y="-34" width="50" height="22" rx="3" fill="#be185d"/><text x="-19" y="-24" font-size="5.5" font-weight="900" text-anchor="middle" fill="#fff">รับเลี้ยงสัตว์</text><text x="-19" y="-16" font-size="4.6" text-anchor="middle" fill="#fce7f3">หมา แมว รายวัน</text><rect x="-4" y="-6" width="46" height="32" rx="3" fill="none" stroke="#64748b" stroke-width="2"/>'+''.join(f'<path d="M{2+i*8} -6v32" stroke="#64748b" stroke-width="1.4"/>' for i in range(5))+'<ellipse cx="18" cy="18" rx="10" ry="6" fill="#fdba74"/><circle cx="10" cy="12" r="5" fill="#fdba74"/></g>', SEAL(128,104,'ค่าฝาก?','#be185d',-8,42),
  FLOOR('#831843',.06), DUST(7,841,'#fff',.5), vignette('zm1x')]+person('W',318,'#db2777','#e8b896','shock'))
o+=P('cbcollar','[ภาพประกอบนิทาน บ่ายรับแมวกลับ โทนฟ้าเหลือง] บิล 3,500 ปลอกคอหาย',
 [bg('zn2x','#e0f2fe','#fef9c3','#7a8aa8'), DOC(236,104,84,46,'ค่าฝากแมว',[('10 วัน 3,500','#0369a1'),('ปลอกคอหาย -450','#b91c1c')],'#0284c7'), '<g transform="translate(128 108)"><circle r="14" fill="none" stroke="#f472b6" stroke-width="4" stroke-dasharray="6 4"/><circle cy="14" r="4" fill="#facc15"/><text y="-20" font-size="10" font-weight="900" text-anchor="middle" fill="#b91c1c">?</text></g>',
  FLOOR('#0c4a6e',.07), vignette('zn2x')]+person('M',60,'#0284c7','#d8a882','smile'))
o+=P('cbnext','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวม่วง] เช็กลิสต์ฝากสัตว์ ลูกแมว',
 [bg('zo3x','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ฝากสัตว์เลี้ยง',['ราคาต่อวัน','อาหารและยา','รูปของที่ฝาก','รายงานทุกวัน'],'#15803d',84,-2,1,11), KITTEN(96,124,.8),
  FLOOR('#14532d',.06), vignette('zo3x')]+person('W',292,'#16a34a','#e8b896','wink'))
open('/home/claude/work/s841.js','w').write(o)
