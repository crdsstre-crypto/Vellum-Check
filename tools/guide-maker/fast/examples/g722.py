import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ljwarehouse','[ภาพประกอบนิทาน เช้าที่คลังสินค้า โทนเหลืองน้ำเงิน] ชั้นวางกล่อง ป้ายคุณสมบัติ 30+',
 [bg('oo1','#fef9c3','#dbeafe','#9a9a8a',wall_tex=False), '<g transform="translate(214 112)">'+''.join(f'<rect x="{-36+(i%3)*24}" y="{-30+(i//3)*20}" width="20" height="16" fill="#d6a06a" stroke="#92400e"/>' for i in range(6))+'<path d="M-40 -12h72M-40 8h72" stroke="#64748b" stroke-width="3"/></g>', '<g transform="translate(128 102)"><circle r="18" fill="#fff" stroke="#1d4ed8" stroke-width="3.4"/><text y="5" font-size="12" font-weight="900" text-anchor="middle" fill="#1d4ed8">30+</text></g>',
  FLOOR('#1e3a8a',.06), DUST(7,722,'#fff',.5), vignette('oo1')]+person('W',318,'#1d4ed8','#e8b896','cry'))
o+=P('ljcourtday','[ภาพประกอบนิทาน บ่ายที่ศาลแรงงาน โทนเขียวม่วง] ปฏิทินกะงานมีวันศาลไฮไลต์ ป้ายวันทำงาน',
 [bg('oo2','#dcfce7','#ede9fe','#8a9a8a'), CALGRID(236,92,'ธันวาคม',{3:'#7c3aed',10:'#7c3aed',17:'#7c3aed'},None,'#15803d',70), SEAL(136,104,'= วันทำงาน','#16a34a',-8,64),
  FLOOR('#14532d',.07), vignette('oo2')]+person('M',60,'#16a34a','#d8a882','smile'))
o+=P('ljterm','[ภาพประกอบนิทาน เย็นในห้องพักผู้พิพากษาสมทบ โทนส้มชมพู] ป้ายวาระ 3 ปี ซองค่าตอบแทน หมีขาว',
 [bg('oo3','#ffedd5','#fce7f3','#a88a8a'), desk(240,134,100,'#c2410c'), '<g transform="translate(206 112)"><rect x="-34" y="-16" width="30" height="30" rx="3" fill="#fff" stroke="#c2410c" stroke-width="2"/><text x="-19" y="4" font-size="9" font-weight="900" text-anchor="middle" fill="#c2410c">3 ปี</text><rect x="4" y="-10" width="32" height="22" rx="2" fill="#fde68a" stroke="#a16207"/><path d="M4 -10l16 12 16 -12" stroke="#a16207" fill="none"/></g>', POLARBEAR(96,120,.9),
  FLOOR('#7c2d12',.06), vignette('oo3')]+person('W',292,'#ea580c','#e8b896','hmm'))
open('/home/claude/work/s722.js','w').write(o)
