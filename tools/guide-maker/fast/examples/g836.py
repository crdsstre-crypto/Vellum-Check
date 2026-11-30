import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bflot','[ภาพประกอบนิทาน เช้าที่เต็นท์รถ โทนฟ้าเทา] ลานจอดน้ำท่วม หลังคารถกระบะโผล่',
 [bg('zt1x','#e0f2fe','#e2e8f0','#7a8a9a',wall_tex=False), '<g transform="translate(214 108)"><path d="M-30 -10h44l10 10h12v8h-66z" fill="#ef4444" stroke="#991b1b" stroke-width="1.6"/><rect x="-22" y="-8" width="16" height="8" fill="#bfdbfe"/><path d="M-46 0h92v26h-92z" fill="#7dd3fc" opacity=".9"/><path d="M-46 2q8 -4 15 0t15 0t15 0t15 0t15 0t15 0" stroke="#fff" stroke-width="2" fill="none"/><rect x="-34" y="-36" width="44" height="12" rx="3" fill="#0369a1"/><text x="-12" y="-27.5" font-size="5.5" font-weight="900" text-anchor="middle" fill="#fff">ขายแล้ว 420,000</text></g>', SEAL(128,104,'ใครรับภัย?','#0369a1',-8,48),
  FLOOR('#0c4a6e',.07), DUST(7,836,'#fff',.4), vignette('zt1x')]+person('W',318,'#0369a1','#e8b896','firm'))
o+=P('bfwarn','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนเหลืองแดง] ประกาศเตือนน้ำท่วมตั้งแต่บ่าย แชตนัดรับรถ',
 [bg('zt2x','#fef9c3','#fee2e2','#a8987a'), CHAT(198,62,[('l','ประกาศเตือนน้ำท่วม 14:00'),('r','ย้ายรถขึ้นที่สูงไหมครับ'),('l','ไม่เป็นไรหรอก')],84,92,'#c2410c'), '<g transform="translate(128 104)"><path d="M0 -22l22 38h-44z" fill="#facc15" stroke="#a16207" stroke-width="2"/><text y="10" font-size="16" font-weight="900" text-anchor="middle" fill="#a16207">!</text></g>',
  FLOOR('#7c2d12',.07), vignette('zt2x')]+person('M',60,'#ea580c','#d8a882','relief'))
o+=P('bfnext','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวม่วง] เช็กลิสต์ซื้อของใหญ่ เป็ดน้อย',
 [bg('zt3x','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ซื้อของชิ้นใหญ่',['เขียนใครรับภัย','จ่ายเต็มตอนรับ','ประกันจนส่งมอบ'],'#15803d',86,-2,1,11), DUCK(96,124,.8),
  FLOOR('#14532d',.06), vignette('zt3x')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s836.js','w').write(o)
