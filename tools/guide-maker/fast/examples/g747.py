import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lwcourt','[ภาพประกอบนิทาน เช้าที่ศาลแรงงาน โทนฟ้าเขียว] หมายเรียกพยาน ตึกศาล',
 [bg('zp1','#e0f2fe','#dcfce7','#7a9a9a',wall_tex=False), DOC(214,104,82,44,'หมายเรียกพยาน',[('ศาลแรงงาน','#0369a1'),('12 ม.ค. 09:00','#15803d')],'#0284c7'), '<g transform="translate(128 106)"><path d="M-22 -10l22 -14 22 14z" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>'+''.join(f'<rect x="{-18+i*10}" y="-8" width="5" height="22" fill="#f8fafc" stroke="#94a3b8"/>' for i in range(4))+'<rect x="-24" y="14" width="48" height="5" fill="#cbd5e1"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,747,'#fff',.5), vignette('zp1')]+person('W',318,'#0284c7','#e8b896','relief'))
o+=P('lwdaylight','[ภาพประกอบนิทาน บ่ายหน้าที่ทำงานใหม่ โทนเหลืองส้ม] พระอาทิตย์ นาฬิกา ซองหมาย',
 [bg('zp2','#fef9c3','#ffedd5','#a89a7a'), '<g transform="translate(236 96)"><circle r="18" fill="#fde047" stroke="#f59e0b" stroke-width="3"/>'+''.join(f'<path d="M0 -24v-7" stroke="#f59e0b" stroke-width="3" transform="rotate({a})"/>' for a in range(0,360,45))+'<text y="40" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">ส่งตอนกลางวัน</text></g>', SEAL(130,104,'ส่งถึงตัว','#ea580c',-8,54),
  FLOOR('#7c2d12',.07), vignette('zp2')]+person('M',60,'#ea580c','#d8a882','shock'))
o+=P('lwproof','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงชมพู] มือถือถ่ายรูปการส่ง ใบรับ เม่น',
 [bg('zp3','#ede9fe','#fce7f3','#8a7aa8'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 112)"><rect x="-34" y="-26" width="28" height="48" rx="5" fill="#0f172a"/><rect x="-31" y="-21" width="22" height="34" rx="2" fill="#c4b5fd"/><circle cx="-20" cy="-4" r="6" fill="#fff"/><rect x="2" y="-16" width="32" height="32" rx="2" fill="#fff" stroke="#7c3aed" stroke-width="2"/><path d="M6 6q6 -8 10 0t10 -4" stroke="#7c3aed" fill="none" stroke-width="2"/><text x="18" y="-6" font-size="5.5" font-weight="900" text-anchor="middle" fill="#7c3aed">ลงชื่อรับ</text></g>', HEDGEHOG(96,122,.78),
  FLOOR('#3b0764',.06), vignette('zp3')]+person('W',292,'#7c3aed','#e8b896','wink'))
open('/home/claude/work/s747.js','w').write(o)
