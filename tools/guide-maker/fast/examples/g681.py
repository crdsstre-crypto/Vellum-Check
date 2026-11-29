import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tpshop','[ภาพประกอบนิทาน เช้าที่ร้านผลไม้แปรรูป โทนส้มเขียว] ขวดโหลมะม่วงอบ ปฏิทินมีนาคม',
 [bg('y1','#ffedd5','#ecfccb','#9a8a6a',wall_tex=False), ''.join(f'<g transform="translate({132+i*22} 108)"><rect x="-8" y="-14" width="16" height="22" rx="3" fill="#fef9c3" stroke="#ca8a04"/><rect x="-6" y="-18" width="12" height="5" rx="1" fill="#ea580c"/><circle cy="-2" r="4" fill="#facc15"/></g>' for i in range(3)), CALGRID(250,90,'มีนาคม',{31:'#dc2626'},None,'#ea580c',62),
  FLOOR('#7c2d12',.06), DUST(7,681,'#fff',.5), vignette('y1')]+person('W',318,'#ea580c','#e8b896','star'))
o+=P('tphalf','[ภาพประกอบนิทาน บ่ายที่ห้องแถวให้เช่า โทนฟ้าครีม] ห้องแถว ปฏิทินกันยายน ครึ่งปี',
 [bg('y2','#e0f2fe','#fef3c7','#7a9aa8'), SHOPFRONT(196,64,96,'#0284c7','ให้เช่า'), CALGRID(140,90,'กันยายน',{30:'#dc2626'},None,'#0284c7',62),
  FLOOR('#0c4a6e',.07), vignette('y2')]+person('M',60,'#0284c7','#d8a882','laugh'))
o+=P('tpinstall','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวมิ้นต์] 3 กองเหรียญเท่ากัน งวด 1 2 3 นกเพนกวิน',
 [bg('y3','#dcfce7','#ccfbf1','#6a9a8a'), desk(240,134,100,'#15803d'), ''.join(f'<g transform="translate({214+i*28} 104)">'+''.join(f'<ellipse cy="{-j*5}" rx="10" ry="3.4" fill="#fcd34d" stroke="#b45309"/>' for j in range(4))+f'<text y="16" font-size="7" font-weight="900" text-anchor="middle" fill="#15803d">งวด {i+1}</text></g>' for i in range(3)), PENGUIN(96,124,.72),
  CHIP(160,84,'≥3,000 ผ่อนได้','#15803d'), FLOOR('#14532d',.06), vignette('y3')]+person('W',292,'#16a34a','#e8b896','think'))
open('/home/claude/work/s681.js','w').write(o)
