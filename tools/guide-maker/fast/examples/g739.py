import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rdroom','[ภาพประกอบนิทาน เช้าที่ห้องแถว โทนพีชฟ้า] ปฏิทินสิ้นเดือนวง ซองค่าเช่า',
 [bg('hh1','#ffedd5','#e0f2fe','#a8988a',wall_tex=False), CALGRID(214,92,'ค่าเช่า',{30:'#16a34a'},None,'#c2410c',70), '<g transform="translate(126 106)"><rect x="-20" y="-12" width="40" height="26" rx="2" fill="#fde68a" stroke="#a16207"/><path d="M-20 -12l20 14 20 -14" stroke="#a16207" fill="none"/><text y="10" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">3,500</text></g>',
  FLOOR('#7c2d12',.06), DUST(7,739,'#fff',.5), vignette('hh1')]+person('W',318,'#ea580c','#e8b896','relief'))
o+=P('rdleak','[ภาพประกอบนิทาน บ่ายใต้ซิงก์ โทนฟ้าเขียว] ท่อรั่ว น้ำซึมพื้น',
 [bg('hh2','#e0f2fe','#dcfce7','#7a8aa8'), '<g transform="translate(236 104)"><rect x="-36" y="-30" width="72" height="20" rx="2" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/><path d="M0 -10v20h16v10" stroke="#94a3b8" stroke-width="6" fill="none"/>'+''.join(f'<path d="M{10+i*6} {14+i*4}q-3 5 0 8q3 -3 0 -8" fill="#38bdf8"/>' for i in range(3))+'<ellipse cx="14" cy="34" rx="28" ry="5" fill="#7dd3fc" opacity=".6"/></g>', SEAL(130,104,'แจ้งโดยพลัน','#0369a1',-8,64),
  FLOOR('#0c4a6e',.07), vignette('hh2')]+person('M',60,'#0284c7','#d8a882','star'))
o+=P('rdnotice','[ภาพประกอบนิทาน เย็นที่ห้อง โทนม่วงเหลือง] มือถือแชตแจ้งซ่อมพร้อมรูป กระรอก',
 [bg('hh3','#ede9fe','#fef9c3','#8a7aa8'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 112)"><rect x="-16" y="-28" width="32" height="54" rx="5" fill="#0f172a"/><rect x="-12" y="-22" width="24" height="40" rx="2" fill="#fff"/><rect x="-10" y="-18" width="16" height="8" rx="3" fill="#ddd6fe"/><rect x="-6" y="-6" width="16" height="12" rx="2" fill="#bae6fd"/><rect x="-10" y="10" width="14" height="5" rx="2" fill="#ddd6fe"/></g>', SQUIRREL(96,122,.75),
  FLOOR('#3b0764',.06), vignette('hh3')]+person('W',292,'#7c3aed','#e8b896','cry'))
open('/home/claude/work/s739.js','w').write(o)
