import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('unsushi','[ภาพประกอบนิทาน เช้าที่ร้านซูชิ โทนแดงครีม] ธงสหภาพแรงงาน ใบสำคัญจดทะเบียน',
 [bg('q1','#fee2e2','#fef3c7','#a88a7a',wall_tex=False), UNIONFLAG(236,96,'สหภาพแรงงาน','#dc2626'), '<g transform="translate(146 104)"><rect x="-22" y="-18" width="44" height="34" rx="2" fill="#fffbeb" stroke="#a16207" stroke-width="2"/><text y="-6" font-size="6.5" font-weight="900" text-anchor="middle" fill="#a16207">ใบสำคัญ</text><circle cy="6" r="5" fill="#dc2626"/></g>',
  FLOOR('#7f1d1d',.06), DUST(7,698,'#fff',.5), vignette('q1')]+person('W',318,'#dc2626','#e8b896','sad'))
o+=P('unmeeting','[ภาพประกอบนิทาน บ่ายที่ห้องประชุมใหญ่ โทนฟ้าเหลือง] เก้าอี้เรียงแถว วง 120 วัน',
 [bg('q2','#e0f2fe','#fef9c3','#7a8aa8'), '<g transform="translate(240 110)">'+''.join(f'<rect x="{-40+(i%5)*18}" y="{-16+(i//5)*16}" width="12" height="10" rx="2" fill="#93c5fd" stroke="#1d4ed8"/>' for i in range(10))+'</g>', DAYRING(146,100,'120','วัน',.75,'#1d4ed8',16),
  FLOOR('#1e3a8a',.07), vignette('q2')]+person('M',60,'#2563eb','#d8a882','hmm'))
o+=P('unrules','[ภาพประกอบนิทาน เย็นที่โต๊ะเลขา โทนชมพูเขียว] ข้อบังคับแก้ไข วง 14 วัน เม่น',
 [bg('q3','#fce7f3','#dcfce7','#9a8a8a'), desk(240,134,100,'#be185d'), DOC(186,102,76,40,'แก้ข้อบังคับ',[('มติประชุมใหญ่','#be185d')],'#db2777'), DAYRING(250,112,'14','วัน',.45,'#be185d',16), HEDGEHOG(96,122,.75),
  FLOOR('#831843',.06), vignette('q3')]+person('W',292,'#db2777','#e8b896','smile'))
open('/home/claude/work/s698.js','w').write(o)
