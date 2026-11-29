import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('crnoodle','[ภาพประกอบนิทาน เช้าที่โรงงานเส้น โทนเหลืองม่วง] สองบริษัทเครือเดียวกัน ราคาครึ่งเดียว',
 [bg('i1','#fef9c3','#ede9fe','#9a8a7a',wall_tex=False), GROUPCHART(236,98,'ผลิตเส้น','หน้าร้าน','#7c3aed'), '<g transform="translate(140 106)">'+''.join(f'<path d="M{-14+i*7} -14q4 14 0 28" stroke="#fde68a" stroke-width="3" fill="none"/>' for i in range(5))+'<path d="M-18 14h36l-4 8h-28z" fill="#fff" stroke="#a16207"/></g>',
  FLOOR('#3b0764',.06), DUST(7,690,'#fff',.5), vignette('i1')]+person('W',318,'#7c3aed','#e8b896','hmm'))
o+=P('crreport','[ภาพประกอบนิทาน บ่ายที่โต๊ะบัญชี โทนฟ้าครีม] แบบรายงานธุรกรรมระหว่างกัน ช่อง 0 บาท',
 [bg('i2','#e0f2fe','#fef3c7','#7a9aa8'), DOC(240,82,88,44,'รายงานบริษัทในเครือ',[('ธุรกรรม 0 บาท ก็ต้องยื่น','#0369a1')],'#0284c7'), '<g transform="translate(146 100)"><circle r="18" fill="#fff" stroke="#0284c7" stroke-width="3"/><text y="5" font-size="12" font-weight="900" text-anchor="middle" fill="#0284c7">0</text></g>',
  FLOOR('#0c4a6e',.07), vignette('i2')]+person('M',60,'#0284c7','#d8a882','shock'))
o+=P('crprice','[ภาพประกอบนิทาน เย็นที่ห้องประชุม โทนเขียวชมพู] ตารางราคาเดียวกันทุกลูกค้า นกแก้ว',
 [bg('i3','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(244 92)"><rect x="-40" y="-26" width="80" height="50" rx="3" fill="#fff" stroke="#15803d" stroke-width="2"/><text y="-14" font-size="7" font-weight="900" text-anchor="middle" fill="#15803d">ราคาขายส่ง</text>'+''.join(f'<rect x="-32" y="{-6+i*9}" width="30" height="5" rx="2" fill="#bbf7d0"/><rect x="6" y="{-6+i*9}" width="24" height="5" rx="2" fill="#86efac"/>' for i in range(3))+'</g>', PANDA(96,122,.75),
  FLOOR('#14532d',.06), vignette('i3')]+person('W',292,'#16a34a','#e8b896','cry'))
open('/home/claude/work/s690.js','w').write(o)
