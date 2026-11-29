import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tsfamily','[ภาพประกอบนิทาน เช้าที่บ้านสวน โทนเขียวเหลือง] แปลงที่ดินสองกรอบ เก่าเล็กใหม่ใหญ่',
 [bg('vv1','#dcfce7','#fef9c3','#8a9a7a',wall_tex=False), '<g transform="translate(214 110)"><rect x="-40" y="-26" width="80" height="50" fill="#bbf7d0" stroke="#15803d" stroke-width="2.4" stroke-dasharray="5 3"/><rect x="-30" y="-18" width="52" height="34" fill="#fef9c3" stroke="#a16207" stroke-width="2"/><text x="-4" y="2" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">ส.ค.1 = 1 ไร่</text><text x="28" y="20" font-size="6.5" font-weight="900" text-anchor="middle" fill="#15803d">ใหม่ 1-2</text></g>',
  FLOOR('#14532d',.06), DUST(7,729,'#fff',.5), vignette('vv1')]+person('W',318,'#16a34a','#e8b896','smile'))
o+=P('tssurvey','[ภาพประกอบนิทาน บ่ายวันรังวัด โทนส้มฟ้า] กล้องรังวัดสามขา หมุดแดง',
 [bg('vv2','#ffedd5','#e0f2fe','#a8988a'), '<g transform="translate(236 104)"><path d="M0 -10l-16 34M0 -10l16 34M0 -10v34" stroke="#92400e" stroke-width="3"/><rect x="-10" y="-24" width="20" height="14" rx="3" fill="#facc15" stroke="#a16207"/><circle cx="6" cy="-17" r="3" fill="#0f172a"/></g>', ''.join(f'<g transform="translate({118+i*22} {118-(i%2)*6})"><path d="M0 0v-14" stroke="#dc2626" stroke-width="3"/><circle cy="-15" r="3" fill="#dc2626"/></g>' for i in range(3)),
  FLOOR('#7c2d12',.07), vignette('vv2')]+person('M',60,'#ea580c','#d8a882','firm'))
o+=P('tsproof','[ภาพประกอบนิทาน เย็นที่ระเบียงบ้าน โทนม่วงเขียว] อัลบั้มภาพเก่า ใบเสร็จภาษี เต่า',
 [bg('vv3','#ede9fe','#dcfce7','#8a7aa8'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 112)"><rect x="-36" y="-18" width="34" height="28" rx="2" fill="#fde68a" stroke="#a16207"/><rect x="-32" y="-14" width="26" height="16" fill="#bbf7d0"/><path d="M-30 0l8 -8 6 5 8 -6" stroke="#15803d" fill="none"/><rect x="4" y="-16" width="30" height="30" rx="2" fill="#fff" stroke="#7c3aed"/><path d="M8 -10h20M8 -4h16M8 2h18" stroke="#c4b5fd" stroke-width="2"/></g>', TURTLE(96,124,.8),
  FLOOR('#3b0764',.06), vignette('vv3')]+person('W',292,'#7c3aed','#e8b896','hmm'))
open('/home/claude/work/s729.js','w').write(o)
