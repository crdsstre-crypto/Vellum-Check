import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cbserum','[ภาพประกอบนิทาน เช้าที่ร้านเครื่องสำอางออนไลน์ โทนชมพูม่วง] ขวดเซรั่ม ป้ายวัตถุห้ามใช้',
 [bg('cc1','#fce7f3','#ede9fe','#9a8aa8',wall_tex=False), '<g transform="translate(222 112)">'+''.join(f'<g transform="translate({-24+i*24} 0)"><rect x="-3" y="-34" width="6" height="8" fill="#334155"/><circle cy="-36" r="4" fill="#334155"/><rect x="-8" y="-26" width="16" height="30" rx="4" fill="{["#fbcfe8","#ddd6fe","#fde68a"][i]}" stroke="#9d174d"/></g>' for i in range(3))+'</g>', DOC(132,96,58,32,'วัตถุห้ามใช้',[('ประกาศใหม่','#be185d')],'#db2777'),
  FLOOR('#831843',.06), DUST(7,710,'#fff',.5), vignette('cc1')]+person('W',318,'#db2777','#e8b896','smile'))
o+=P('cbpenalty','[ภาพประกอบนิทาน บ่ายที่สำนักงาน โทนแดงเหลือง] สองระดับโทษ ผู้ผลิต/ผู้ขาย',
 [bg('cc2','#fee2e2','#fef9c3','#a88a7a'), '<g transform="translate(232 96)"><rect x="-48" y="-24" width="42" height="48" rx="4" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/><text x="-27" y="-10" font-size="6.5" font-weight="900" text-anchor="middle" fill="#7f1d1d">ผู้ผลิต</text><text x="-27" y="6" font-size="8" font-weight="900" text-anchor="middle" fill="#b91c1c">2 แสน</text><rect x="6" y="-12" width="42" height="36" rx="4" fill="#fef3c7" stroke="#a16207" stroke-width="2"/><text x="27" y="2" font-size="6.5" font-weight="900" text-anchor="middle" fill="#713f12">ผู้ขาย</text><text x="27" y="16" font-size="8" font-weight="900" text-anchor="middle" fill="#a16207">5 หมื่น</text></g>',
  FLOOR('#7f1d1d',.07), vignette('cc2')]+person('M',60,'#dc2626','#d8a882','laugh'))
o+=P('cbstock','[ภาพประกอบนิทาน เย็นที่ห้องสต็อก โทนเขียวฟ้า] กล่องแยกเก็บติดป้ายหยุดขาย ปูน้อย',
 [bg('cc3','#dcfce7','#e0f2fe','#7a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(210 104)"><rect x="-30" y="-20" width="60" height="38" rx="3" fill="#d6a06a" stroke="#92400e"/><path d="M-30 -8h60" stroke="#92400e"/><g transform="rotate(-8)"><rect x="-24" y="-4" width="48" height="14" rx="3" fill="#fff" stroke="#dc2626" stroke-width="2"/><text y="6" font-size="7" font-weight="900" text-anchor="middle" fill="#dc2626">หยุดขาย</text></g></g>', FOX(96,122,.75),
  FLOOR('#14532d',.06), vignette('cc3')]+person('W',292,'#16a34a','#e8b896','firm'))
open('/home/claude/work/s710.js','w').write(o)
