import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('epshelf','[ภาพประกอบนิทาน เช้าในคลังสินค้า โทนครีมฟ้า] ชั้นวางกล่อง รถยกเดียวกัน ป้ายค่าจ้าง 400/450',
 [bg('zp1x','#fef3c7','#e0f2fe','#a8987a',wall_tex=False), '<g transform="translate(214 106)"><rect x="-44" y="-30" width="50" height="56" fill="none" stroke="#64748b" stroke-width="2"/>'+''.join(f'<path d="M-44 {-30+i*18}h50" stroke="#64748b" stroke-width="2"/><rect x="{-40+(i%2)*14}" y="{-26+i*18}" width="14" height="12" fill="#e7b98a" stroke="#92400e" stroke-width=".8"/>' for i in range(3))+'<rect x="14" y="-24" width="16" height="14" rx="3" fill="#fecaca"/><text x="22" y="-14" font-size="6" font-weight="900" text-anchor="middle" fill="#b91c1c">400</text><rect x="32" y="-24" width="16" height="14" rx="3" fill="#bfdbfe"/><text x="40" y="-14" font-size="6" font-weight="900" text-anchor="middle" fill="#1d4ed8">450</text></g>', SEAL(128,104,'งานเท่ากัน','#0369a1',-8,48),
  FLOOR('#0c4a6e',.06), DUST(7,832,'#fff',.5), vignette('zp1x')]+person('W',318,'#0369a1','#e8b896','firm'))
o+=P('epclaim','[ภาพประกอบนิทาน บ่ายที่ห้องพัก โทนส้มม่วง] ยอดงานต่อวัน 310 กล่องเท่ากัน',
 [bg('zp2x','#ffedd5','#ede9fe','#a8988a'), DOC(236,104,84,46,'ยอดงานต่อวัน',[('หญิง 310 กล่อง','#be185d'),('ชาย 305 กล่อง','#1d4ed8')],'#c2410c'), '<g transform="translate(128 108)"><path d="M0 -24v40" stroke="#475569" stroke-width="3"/><path d="M-24 -16h48" stroke="#475569" stroke-width="3"/><path d="M-24 -16l-8 18h16zM24 -16l-8 18h16z" fill="#fde68a" stroke="#a16207"/><rect x="-6" y="16" width="12" height="4" fill="#475569"/></g>',
  FLOOR('#7c2d12',.07), vignette('zp2x')]+person('M',60,'#ea580c','#d8a882','laugh'))
o+=P('eplog','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวฟ้า] เช็กลิสต์หลักฐาน ม้าลาย',
 [bg('zp3x','#dcfce7','#e0f2fe','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'หลักฐาน',['สลิปตัวเอง','ตารางกะหน้าที่','ยอดงานรายวัน','พยานที่ยินยอม'],'#15803d',84,-2,1,11), ZEBRA(96,116,.6),
  FLOOR('#14532d',.06), vignette('zp3x')]+person('W',292,'#16a34a','#e8b896','hmm'))
open('/home/claude/work/s832.js','w').write(o)
