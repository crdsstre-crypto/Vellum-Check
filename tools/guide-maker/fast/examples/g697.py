import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('fdcafe','[ภาพประกอบนิทาน เช้าที่ร้านกาแฟ โทนน้ำตาลครีม] ป้ายสมาคม 3 จังหวัดเชื่อมกัน',
 [bg('p1','#fef3c7','#ffedd5','#a8987a',wall_tex=False), '<g transform="translate(220 104)">'+''.join(f'<g transform="translate({-40+i*40} {(i%2)*-10})"><rect x="-16" y="-14" width="32" height="26" rx="4" fill="#fff" stroke="#92400e" stroke-width="2"/><text y="3" font-size="6.5" font-weight="900" text-anchor="middle" fill="#92400e">สมาคม{i+1}</text></g>' for i in range(3))+'<path d="M-24 0h8M16 -4h8" stroke="#92400e" stroke-width="2.4" stroke-dasharray="3 2"/></g>',
  FLOOR('#78350f',.06), DUST(7,697,'#fff',.5), vignette('p1')]+person('W',318,'#b45309','#e8b896','star'))
o+=P('fdboard','[ภาพประกอบนิทาน บ่ายที่ห้องประชุมสหพันธ์ โทนม่วงฟ้า] ป้ายนิติบุคคล ผู้แทน 2 คนต่อสมาคม',
 [bg('p2','#ede9fe','#e0f2fe','#8a7aa8'), DOC(240,80,88,44,'ข้อบังคับสหพันธ์',[('ผู้แทนสมาคมละ 2 คน','#6d28d9')],'#7c3aed'), SEAL(146,104,'นิติบุคคล','#7c3aed',-8,64),
  FLOOR('#3b0764',.07), vignette('p2')]+person('M',60,'#7c3aed','#d8a882','firm'))
o+=P('fdcouncil','[ภาพประกอบนิทาน เย็นที่โถงสภาองค์การ โทนเขียวเหลือง] 5 วงรวมเป็นสภา ยีราฟ',
 [bg('p3','#dcfce7','#fef9c3','#8a9a7a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 104)"><circle r="12" fill="#15803d"/><text y="3" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fff">สภา</text>'+''.join(f'<circle cx="{round(26*__import__("math").cos(i*1.2566-1.57),1)}" cy="{round(22*__import__("math").sin(i*1.2566-1.57),1)}" r="7" fill="#bbf7d0" stroke="#15803d"/>' for i in range(5))+'</g>', GIRAFFE(96,120,.75),
  FLOOR('#14532d',.06), vignette('p3')]+person('W',292,'#16a34a','#e8b896','cry'))
open('/home/claude/work/s697.js','w').write(o)
