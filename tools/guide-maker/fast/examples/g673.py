import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wmgarage','[ภาพประกอบนิทาน เช้าที่อู่ซ่อมรถ โทนส้มเทา] ประแจ ซองค่าจ้างเต็มจำนวน',
 [bg('q1','#ffedd5','#e2e8f0','#9a8a7a',wall_tex=False), '<g transform="translate(150 98) rotate(-30)"><rect x="-4" y="-26" width="8" height="40" rx="3" fill="#64748b"/><circle cy="-28" r="9" fill="none" stroke="#64748b" stroke-width="6"/></g>', '<g transform="translate(240 100)"><rect x="-34" y="-20" width="68" height="40" rx="3" fill="#fde68a" stroke="#a16207" stroke-width="2"/><path d="M-34 -20l34 22 34 -22" stroke="#a16207" stroke-width="2" fill="none"/><text y="14" font-size="8" font-weight="900" text-anchor="middle" fill="#92400e">จ่ายเต็ม</text></g>',
  FLOOR('#7c2d12',.06), DUST(7,673,'#fff',.5), vignette('q1')]+person('W',318,'#ea580c','#e8b896','star'))
o+=P('wmdrawer','[ภาพประกอบนิทาน บ่ายที่ลิ้นชักเงิน โทนแดงม่วง] เงินภาษีที่หักค้างในลิ้นชัก ป้ายรับผิดฝ่ายเดียว',
 [bg('q2','#fee2e2','#f3e8ff','#a87a8a'), '<g transform="translate(236 108)"><rect x="-40" y="-20" width="80" height="34" rx="3" fill="#a16207"/><rect x="-34" y="-8" width="68" height="20" rx="2" fill="#78350f"/><rect x="-6" y="-14" width="12" height="4" rx="2" fill="#fde68a"/>'+''.join(f'<rect x="{-26+i*14}" y="{-30-(i%2)*4}" width="18" height="10" rx="1" fill="#86efac" stroke="#15803d"/>' for i in range(4))+'</g>', SEAL(146,96,'ไม่นำส่ง','#b91c1c',-8,52),
  FLOOR('#7f1d1d',.07), vignette('q2')]+person('M',60,'#b91c1c','#d8a882','wink'))
o+=P('wmoffice','[ภาพประกอบนิทาน เย็นที่สรรพากร โทนเขียวฟ้า] สองลูกศรเรียกเก็บ ม้าลาย',
 [bg('q3','#dcfce7','#e0f2fe','#6a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(246 92)"><circle r="10" fill="#15803d"/><text y="3" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">สรรพากร</text><path d="M-12 6l-24 16M12 6l24 16" stroke="#15803d" stroke-width="2.4"/><rect x="-52" y="20" width="32" height="14" rx="3" fill="#bbf7d0"/><text x="-36" y="30" font-size="6.5" font-weight="900" text-anchor="middle" fill="#14532d">ผู้จ่าย</text><rect x="20" y="20" width="32" height="14" rx="3" fill="#bbf7d0"/><text x="36" y="30" font-size="6.5" font-weight="900" text-anchor="middle" fill="#14532d">ผู้รับ</text></g>', TURTLE(96,124,.72),
  FLOOR('#14532d',.06), vignette('q3')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s673.js','w').write(o)
