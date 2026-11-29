import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ahled','[ภาพประกอบนิทาน เช้าที่ห้องขายทอดตลาด โทนน้ำตาลฟ้า] ป้ายประมูลทาวน์เฮาส์ วง 30 วัน',
 [bg('qq1','#ffedd5','#e0f2fe','#a8987a',wall_tex=False), '<g transform="translate(214 112)"><rect x="-40" y="-26" width="26" height="40" fill="#fde68a" stroke="#92400e"/><rect x="-14" y="-26" width="26" height="40" fill="#fed7aa" stroke="#92400e"/><rect x="12" y="-26" width="26" height="40" fill="#fde68a" stroke="#92400e"/><path d="M-42 -26h82" stroke="#7c2d12" stroke-width="3"/><rect x="-8" y="0" width="14" height="14" fill="#b45309"/></g>', DAYRING(128,98,'30','วัน',.72,'#b45309',16),
  FLOOR('#78350f',.06), DUST(7,724,'#fff',.5), vignette('qq1')]+person('W',318,'#b45309','#e8b896','firm'))
o+=P('ahcheck','[ภาพประกอบนิทาน บ่ายที่เทศบาล โทนเขียวชมพู] ใบแจ้งภาษีค้าง ลูกศรจากเงินประมูลไปท้องถิ่น',
 [bg('qq2','#dcfce7','#fce7f3','#8a9a8a'), '<g transform="translate(236 100)"><rect x="-44" y="-16" width="34" height="30" rx="3" fill="#fde68a" stroke="#a16207" stroke-width="2"/><text x="-27" y="3" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">เงินประมูล</text><path d="M-8 0h16l-5 -4M8 0l-5 4" stroke="#334155" stroke-width="2.4" fill="none"/><rect x="12" y="-16" width="34" height="30" rx="3" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><text x="29" y="3" font-size="7" font-weight="900" text-anchor="middle" fill="#15803d">ภาษีค้าง</text></g>', SEAL(136,106,'กันเงินไว้','#15803d',-8,60),
  FLOOR('#14532d',.07), vignette('qq2')]+person('M',60,'#16a34a','#d8a882','star'))
o+=P('ahfile','[ภาพประกอบนิทาน เย็นที่บ้านใหม่ โทนฟ้าเหลือง] แฟ้มหลักฐาน 3 ใบ บีเวอร์',
 [bg('qq3','#e0f2fe','#fef9c3','#7a8aa8'), desk(240,134,100,'#0369a1'), '<g transform="translate(206 114)">'+''.join(f'<rect x="{-34+i*24}" y="{-20+i*3}" width="20" height="28" rx="2" fill="#fff" stroke="#0369a1"/><path d="M{-30+i*24} {-12+i*3}h12M{-30+i*24} {-6+i*3}h10" stroke="#93c5fd" stroke-width="2"/>' for i in range(3))+'</g>', BEAVER(96,122,.75),
  FLOOR('#0c4a6e',.06), vignette('qq3')]+person('W',292,'#0284c7','#e8b896','smile'))
open('/home/claude/work/s724.js','w').write(o)
