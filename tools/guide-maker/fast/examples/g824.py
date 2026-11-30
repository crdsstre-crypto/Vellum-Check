import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('nlslope','[ภาพประกอบนิทาน บ่ายฝนตก โทนเทาฟ้า] ที่ดินถมสูง รางชี้มารั้ว น้ำท่วมหลังบ้าน',
 [bg('zh1x','#e2e8f0','#e0f2fe','#7a8a9a',wall_tex=False), '<g transform="translate(214 104)"><path d="M-46 -8h40v34h-40z" fill="#a16207" opacity=".75"/><path d="M-46 -8h40" stroke="#713f12" stroke-width="2"/><rect x="-40" y="-30" width="24" height="22" fill="#cbd5e1" stroke="#64748b"/><path d="M-6 -6h14l4 6" stroke="#64748b" stroke-width="3" fill="none"/><path d="M10 26h36v-8h-36z" fill="#7dd3fc"/><path d="M10 20q6 -3 12 0t12 0t12 0" stroke="#fff" stroke-width="1.6" fill="none"/><path d="M4 -34v54" stroke="#a16207" stroke-width="2" stroke-dasharray="3 2"/>'+''.join(f'<path d="M{-30+i*14} {-44+(i%2)*4}l-3 8" stroke="#60a5fa" stroke-width="1.6"/>' for i in range(6))+'</g>', SEAL(128,104,'ถมสูง 1 ม.','#475569',-8,50),
  FLOOR('#1e293b',.07), DUST(7,824,'#fff',.5), vignette('zh1x')]+person('W',318,'#475569','#e8b896','sad'))
o+=P('nldrain','[ภาพประกอบนิทาน เช้าหลังฝน โทนเขียวเหลือง] แบบทางระบายน้ำไปท่อหน้าซอย',
 [bg('zh2x','#dcfce7','#fef9c3','#8a9a7a'), '<g transform="translate(236 104)"><rect x="-44" y="-24" width="88" height="48" rx="4" fill="#fff" stroke="#15803d" stroke-width="2"/><text y="-12" font-size="6" font-weight="900" text-anchor="middle" fill="#15803d">ทางระบายน้ำ</text><path d="M-36 0h22v10h30" stroke="#38bdf8" stroke-width="4" fill="none"/><path d="M16 10l8 -4v8z" fill="#38bdf8"/><circle cx="32" cy="10" r="7" fill="#cbd5e1" stroke="#475569"/><text x="0" y="20" font-size="5" font-weight="900" text-anchor="middle" fill="#a16207">ค่าใช้จ่าย: เจ้าของที่สูง</text></g>', SEAL(128,104,'ขอทางระบาย','#15803d',-8,50),
  FLOOR('#14532d',.07), vignette('zh2x')]+person('M',60,'#16a34a','#d8a882','sleepy'))
o+=P('nlvideo','[ภาพประกอบนิทาน เย็นที่ระเบียง โทนฟ้าส้ม] เช็กลิสต์หลักฐาน คาปิบารา',
 [bg('zh3x','#e0f2fe','#ffedd5','#7a8aa8'), desk(240,134,100,'#0369a1'), LETTER(204,98,'หลักฐานน้ำท่วม',['คลิปตอนฝนตก','รูปก่อน-หลังถม','แจ้งเทศบาล'],'#0369a1',84,-2,1,11), CAPYBARA(96,122,.8),
  FLOOR('#0c4a6e',.06), vignette('zh3x')]+person('W',292,'#0284c7','#e8b896','star'))
open('/home/claude/work/s824.js','w').write(o)
