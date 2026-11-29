import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('znnail','[ภาพประกอบนิทาน เช้าที่คอนโด โทนชมพูครีม] ตึกคอนโดชั้นล่างโซนการค้า ป้ายห้ามค้าชั้นบน',
 [bg('hh1','#fce7f3','#fef3c7','#9a8a8a',wall_tex=False), CONDOTOWER(204,118,'#be185d','#f59e0b'), '<g transform="translate(136 98)"><circle r="16" fill="#fff" stroke="#dc2626" stroke-width="3.4"/><path d="M-11 11l22 -22" stroke="#dc2626" stroke-width="3.4"/><text y="3" font-size="6" font-weight="900" text-anchor="middle" fill="#7f1d1d">ชั้น 8</text></g>',
  FLOOR('#831843',.06), DUST(7,715,'#fff',.5), vignette('hh1')]+person('W',318,'#db2777','#e8b896','cry'))
o+=P('znfront','[ภาพประกอบนิทาน บ่ายหน้าห้องชั้นล่าง โทนฟ้าเหลือง] ผนังกำลังทุบ ป้ายรอมติ ½',
 [bg('hh2','#e0f2fe','#fef9c3','#7a8aa8'), '<g transform="translate(236 104)"><rect x="-36" y="-34" width="72" height="56" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/><path d="M-10 -34l6 14 -8 10 10 12 -6 20" stroke="#64748b" stroke-width="2" fill="none"/><rect x="4" y="-26" width="28" height="40" fill="#bfdbfe" opacity=".7"/></g>', '<g transform="translate(140 104)"><circle r="18" fill="#fff" stroke="#0369a1" stroke-width="3"/><text y="5" font-size="12" font-weight="900" text-anchor="middle" fill="#0369a1">½</text></g>',
  FLOOR('#0c4a6e',.07), vignette('hh2')]+person('M',60,'#0284c7','#d8a882','sleepy'))
o+=P('znvote','[ภาพประกอบนิทาน เย็นที่ห้องประชุมเจ้าของร่วม โทนเขียวม่วง] บัตรลงคะแนน วาระหน้าร้าน ลิงน้อย',
 [bg('hh3','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 104)"><rect x="-26" y="-14" width="52" height="30" rx="3" fill="#86efac" stroke="#15803d" stroke-width="2"/><rect x="-14" y="-14" width="28" height="4" fill="#14532d"/>'+''.join(f'<rect x="{-20+i*10}" y="{-30+(i%2)*4}" width="8" height="12" fill="#fff" stroke="#15803d" transform="rotate({-10+i*6} {-16+i*10} -24)"/>' for i in range(4))+'</g>', DUCKLING(96,124,.85),
  FLOOR('#14532d',.06), vignette('hh3')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s715.js','w').write(o)
