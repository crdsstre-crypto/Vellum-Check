import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wcstore','[ภาพประกอบนิทาน เช้าที่ร้านเครื่องใช้ไฟฟ้า โทนฟ้าเหลือง] เครื่องฟอกอากาศ ใบรับประกันลงชื่อ',
 [bg('ss1','#e0f2fe','#fef9c3','#7a8aa8',wall_tex=False), '<g transform="translate(212 110)"><rect x="-16" y="-30" width="32" height="54" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>'+''.join(f'<path d="M-10 {-22+i*6}h20" stroke="#cbd5e1" stroke-width="2"/>' for i in range(5))+'<circle cy="12" r="4" fill="#38bdf8"/></g>', DOC(132,98,58,34,'ใบรับประกัน',[('ลงชื่อร้าน','#0369a1')],'#0284c7'),
  FLOOR('#0c4a6e',.06), DUST(7,726,'#fff',.5), vignette('ss1')]+person('W',318,'#0284c7','#e8b896','think'))
o+=P('wcnorepair','[ภาพประกอบนิทาน บ่ายที่เคาน์เตอร์บริการ โทนแดงครีม] ป้ายไม่รับซ่อม ใบปรับ 200,000',
 [bg('ss2','#fee2e2','#fef3c7','#a88a7a'), '<g transform="translate(236 100)"><rect x="-34" y="-16" width="68" height="28" rx="4" fill="#fff" stroke="#b91c1c" stroke-width="2"/><text y="2" font-size="8" font-weight="900" text-anchor="middle" fill="#b91c1c">ไม่รับซ่อม?</text></g>', FINESLIP(136,104,'200,000','#b91c1c'),
  FLOOR('#7f1d1d',.07), vignette('ss2')]+person('M',60,'#dc2626','#d8a882','sleepy'))
o+=P('wccheck','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงเขียว] เช็กลิสต์ 4 ข้อ ถ่ายภาพใบรับประกัน ลูกแมว',
 [bg('ss3','#ede9fe','#dcfce7','#8a7aa8'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 112)"><rect x="-36" y="-24" width="72" height="44" rx="3" fill="#fff" stroke="#7c3aed" stroke-width="2"/>'+''.join(f'<rect x="-30" y="{-18+i*10}" width="7" height="7" rx="1.5" fill="#ddd6fe" stroke="#7c3aed"/><path d="M-29 {-14+i*10}l2 2 4 -5" stroke="#7c3aed" stroke-width="1.6" fill="none"/><rect x="-18" y="{-16+i*10}" width="{46-i*6}" height="4" rx="2" fill="#c4b5fd"/>' for i in range(4))+'</g>', KITTEN(96,122,.75),
  FLOOR('#3b0764',.06), vignette('ss3')]+person('W',292,'#7c3aed','#e8b896','hmm'))
open('/home/claude/work/s726.js','w').write(o)
