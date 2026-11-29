import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lvbakery','[ภาพประกอบนิทาน เช้าที่โรงงานเบเกอรี่ โทนครีมฟ้า] ใบลาไปเจรจา ตรา "วันทำงาน"',
 [bg('r1','#fef9c3','#e0f2fe','#9a9a8a',wall_tex=False), DOC(228,104,80,40,'ใบลา: ไปเจรจา',[('แนบหนังสือนัด','#0369a1')],'#0284c7'), SEAL(140,100,'นับเป็นวันทำงาน','#16a34a',-8,82),
  FLOOR('#0c4a6e',.06), DUST(7,699,'#fff',.5), vignette('r1')]+person('W',318,'#0284c7','#e8b896','shock'))
o+=P('lvposter','[ภาพประกอบนิทาน บ่ายหน้าร้าน โทนส้มม่วง] ประกาศชี้แจงข้อพิพาท โล่ยกเว้น',
 [bg('r2','#ffedd5','#ede9fe','#a88a7a'), '<g transform="translate(240 92)"><rect x="-34" y="-28" width="68" height="54" rx="2" fill="#fff" stroke="#c2410c" stroke-width="2"/><text y="-14" font-size="7" font-weight="900" text-anchor="middle" fill="#c2410c">ชี้แจงข้อพิพาท</text>'+''.join(f'<rect x="-26" y="{-6+i*8}" width="{52-i*8}" height="4" rx="2" fill="#fdba74"/>' for i in range(4))+'<circle cx="-30" cy="-26" r="3" fill="#dc2626"/><circle cx="30" cy="-26" r="3" fill="#dc2626"/></g>', '<g transform="translate(146 104)"><path d="M0 -20l18 6v10q0 14 -18 22q-18 -8 -18 -22v-10z" fill="#c4b5fd" stroke="#6d28d9" stroke-width="2"/><path d="M-7 0l5 5 9 -10" stroke="#6d28d9" stroke-width="3" fill="none"/></g>',
  FLOOR('#7c2d12',.07), vignette('r2')]+person('M',60,'#ea580c','#d8a882','star'))
o+=P('lvboard','[ภาพประกอบนิทาน เย็นที่ห้องกรรมการสหภาพ โทนเขียวมิ้นต์] ป้ายคุณสมบัติกรรมการ 20+ เพนกวิน',
 [bg('r3','#ccfbf1','#ecfccb','#7a9a8a'), desk(240,134,100,'#0f766e'), '<g transform="translate(200 106)"><rect x="-38" y="-24" width="76" height="46" rx="3" fill="#fff" stroke="#0f766e" stroke-width="2"/><text y="-12" font-size="7" font-weight="900" text-anchor="middle" fill="#0f766e">กรรมการสหภาพ</text><text x="-28" y="2" font-size="6.5" font-weight="800" fill="#134e4a">✓ สมาชิก</text><text x="-28" y="12" font-size="6.5" font-weight="800" fill="#134e4a">✓ อายุ 20+</text></g>', PENGUIN(96,122,.75),
  FLOOR('#134e4a',.06), vignette('r3')]+person('W',292,'#0d9488','#e8b896','sleepy'))
open('/home/claude/work/s699.js','w').write(o)
