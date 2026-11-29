import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bdlaundry','[ภาพประกอบนิทาน เช้าที่ร้านซักรีด โทนฟ้าครีม] โต๊ะกรรมการ 13 ที่นั่ง ป้ายนายจ้าง 3 ลูกจ้าง 3',
 [bg('x1','#e0f2fe','#fef3c7','#7a8aa8',wall_tex=False), '<g transform="translate(216 108)"><rect x="-50" y="-6" width="100" height="14" rx="7" fill="#a16207"/>'+''.join(f'<circle cx="{-44+i*8}" cy="-12" r="3.4" fill="{"#f59e0b" if i<3 else ("#3b82f6" if i>9 else "#94a3b8")}"/>' for i in range(12))+'<text x="-34" y="22" font-size="6.5" font-weight="900" text-anchor="middle" fill="#b45309">นายจ้าง 3</text><text x="34" y="22" font-size="6.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">ลูกจ้าง 3</text></g>',
  FLOOR('#0c4a6e',.06), DUST(7,705,'#fff',.5), vignette('x1')]+person('W',318,'#0284c7','#e8b896','laugh'))
o+=P('bdcommittee','[ภาพประกอบนิทาน บ่ายที่ห้องอนุกรรมการ โทนม่วงเหลือง] ปฏิทินวาระ 2 ปี ×2',
 [bg('x2','#ede9fe','#fef9c3','#8a7aa8'), '<g transform="translate(232 98)">'+''.join(f'<g transform="translate({-26+i*52} 0)"><rect x="-22" y="-20" width="44" height="40" rx="4" fill="#fff" stroke="#7c3aed" stroke-width="2"/><rect x="-22" y="-20" width="44" height="10" rx="4" fill="#7c3aed"/><text y="8" font-size="10" font-weight="900" text-anchor="middle" fill="#7c3aed">2 ปี</text></g>' for i in range(2))+'</g>', SEAL(136,104,'สูงสุด 2 วาระ','#7c3aed',-8,72),
  FLOOR('#3b0764',.07), vignette('x2')]+person('M',60,'#7c3aed','#d8a882','firm'))
o+=P('bdprepare','[ภาพประกอบนิทาน เย็นที่โต๊ะทำงาน โทนชมพูเขียว] แฟ้มสรุป 1 หน้า ลูกแมวน้ำ',
 [bg('x3','#fce7f3','#dcfce7','#9a8a8a'), desk(240,134,100,'#be185d'), DOC(200,100,76,40,'สรุป 1 หน้า',[('แนบสัญญา+บันทึก','#be185d')],'#db2777'), SQUIRREL(98,122,.75),
  FLOOR('#831843',.06), vignette('x3')]+person('W',292,'#db2777','#e8b896','sad'))
open('/home/claude/work/s705.js','w').write(o)
