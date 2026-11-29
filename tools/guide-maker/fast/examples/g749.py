import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('saplot','[ภาพประกอบนิทาน เช้าที่แปลงที่ดิน โทนเขียวฟ้า] ใบจอง หลักหมุดแปลง',
 [bg('zr1','#dcfce7','#e0f2fe','#8a9a8a',wall_tex=False), DOC(214,104,80,42,'ใบจอง',[('ที่ดินของรัฐ','#15803d')],'#16a34a'), '<g transform="translate(128 112)"><path d="M-30 10l30 -14 30 14 -30 14z" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>'+''.join(f'<path d="M{a} {b}v-14" stroke="#dc2626" stroke-width="3"/><circle cx="{a}" cy="{b-14}" r="2.5" fill="#dc2626"/>' for a,b in [(-30,10),(0,-4),(30,10),(0,24)])+'</g>',
  FLOOR('#14532d',.06), DUST(7,749,'#fff',.5), vignette('zr1')]+person('W',318,'#16a34a','#e8b896','sleepy'))
o+=P('safarm','[ภาพประกอบนิทาน บ่ายในสวน โทนเหลืองส้ม] บ้านไม้ แปลงผัก กล้องถ่ายรูป',
 [bg('zr2','#fef9c3','#ffedd5','#a89a7a'), '<g transform="translate(236 106)"><path d="M-34 0l20 -18 20 18z" fill="#b45309"/><rect x="-30" y="0" width="32" height="24" fill="#fde68a" stroke="#92400e"/><rect x="-18" y="8" width="8" height="16" fill="#92400e"/>'+''.join(f'<path d="M{10+i*8} 24v-10M{10+i*8} 16l-4 -4M{10+i*8} 16l4 -4" stroke="#16a34a" stroke-width="2.4"/>' for i in range(4))+'</g>', '<g transform="translate(130 104)"><rect x="-18" y="-12" width="36" height="24" rx="4" fill="#334155"/><circle r="8" fill="#94a3b8" stroke="#0f172a" stroke-width="2"/><rect x="-14" y="-16" width="10" height="5" rx="2" fill="#334155"/></g>',
  FLOOR('#7c2d12',.07), vignette('zr2')]+person('M',60,'#ea580c','#d8a882','sad'))
o+=P('salock','[ภาพประกอบนิทาน เย็นที่บ้าน โทนชมพูฟ้า] โฉนดติดป้ายห้ามโอน 10 ปี คาปิบารา',
 [bg('zr3','#fce7f3','#e0f2fe','#a88a9a'), desk(240,134,100,'#be185d'), DOC(198,104,64,40,'โฉนด',[('จากใบจอง','#be185d')],'#db2777'), DAYRING(262,104,'10','ปี',.5,'#be185d',18), CAPY(96,124,.72),
  FLOOR('#831843',.06), vignette('zr3')]+person('W',292,'#db2777','#e8b896','hmm'))
open('/home/claude/work/s749.js','w').write(o)
