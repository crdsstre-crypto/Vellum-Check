import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wftea','[ภาพประกอบนิทาน เช้าที่ร้านชานม โทนชมพูฟ้า] แก้วชานม โลโก้แบรนด์ ลูกโลก',
 [bg('s1','#fce7f3','#e0f2fe','#9a7a9a',wall_tex=False), GLOBEPIN(150,96,'#db2777'), '<g transform="translate(240 104)"><path d="M-14 -24h28l-4 44h-20z" fill="#fde68a" stroke="#a16207"/>'+''.join(f'<circle cx="{-6+i*6}" cy="14" r="2.6" fill="#422006"/>' for i in range(3))+'<path d="M4 -24l6 -14" stroke="#db2777" stroke-width="3"/><text y="-2" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">royalty</text></g>',
  FLOOR('#831843',.06), DUST(7,675,'#fff',.5), vignette('s1')]+person('W',318,'#db2777','#e8b896','laugh'))
o+=P('wfbank','[ภาพประกอบนิทาน บ่ายที่ธนาคาร โทนฟ้าครีม] แบบนำส่ง ปฏิทินสิ้นเดือน +7',
 [bg('s2','#e0f2fe','#fef9c3','#7a9aa8'), CALGRID(150,88,'เมษายน',{7:'#dc2626'},None,'#0284c7',62), DOC(246,82,82,40,'แบบนำส่ง',[('นิติบุคคลต่างประเทศ','#0369a1')],'#0284c7'),
  FLOOR('#0c4a6e',.07), vignette('s2')]+person('M',60,'#0284c7','#d8a882','relief'))
o+=P('wfprofit','[ภาพประกอบนิทาน เย็นที่สนามบิน โทนม่วงทอง] ถุงกำไรบินออกนอกประเทศ ม้าลาย',
 [bg('s3','#f3e8ff','#fef9c3','#8a7aa8'), desk(240,134,100,'#7e22ce'), '<g transform="translate(250 90)"><path d="M-14 -4q-6 20 14 24q20 -4 14 -24z" fill="#fcd34d" stroke="#a16207" stroke-width="2"/><text y="12" font-size="7" font-weight="900" text-anchor="middle" fill="#92400e">กำไร</text><path d="M18 -10l26 -14l-4 10l8 2z" fill="#7e22ce"/></g>', SQUIRREL(96,124,.72),
  CHIP(170,84,'หัก 7 วันหลังส่ง','#7e22ce'), FLOOR('#3b0764',.06), vignette('s3')]+person('W',292,'#9333ea','#e8b896','sleepy'))
open('/home/claude/work/s675.js','w').write(o)
