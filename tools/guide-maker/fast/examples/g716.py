import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('dfbakery','[ภาพประกอบนิทาน เช้าที่ห้องชั้นล่างคอนโด โทนครีมน้ำตาล] หนังสือรับรองปลอดหนี้ วง 15 วัน',
 [bg('ii1','#fef3c7','#ffedd5','#a8987a',wall_tex=False), DOC(204,110,78,40,'หนังสือปลอดหนี้',[('ห้อง G03','#92400e')],'#b45309'), DAYRING(130,100,'15','วัน',.75,'#b45309',16),
  FLOOR('#78350f',.06), DUST(7,716,'#fff',.5), vignette('ii1')]+person('W',318,'#b45309','#e8b896','sad'))
o+=P('dfaccount','[ภาพประกอบนิทาน บ่ายที่บอร์ดประกาศนิติบุคคล โทนเขียวมิ้นต์] บัญชีรายเดือนติดบอร์ด',
 [bg('ii2','#ccfbf1','#fef9c3','#7a9a8a'), '<g transform="translate(236 96)"><rect x="-44" y="-32" width="88" height="60" rx="3" fill="#d6a06a" stroke="#92400e" stroke-width="2"/>'+''.join(f'<g transform="translate({-26+i*26} 0)"><rect x="-11" y="-22" width="22" height="30" fill="#fff"/><circle cy="-22" r="2" fill="#dc2626"/>'+''.join(f'<rect x="-8" y="{-16+j*6}" width="16" height="2.4" fill="#5eead4"/>' for j in range(4))+'</g>' for i in range(3))+'</g>', FINESLIP(140,102,'+500/วัน','#0f766e'),
  FLOOR('#134e4a',.07), vignette('ii2')]+person('M',60,'#0d9488','#d8a882','wink'))
o+=P('dfbrochure','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนฟ้าชมพู] โบรชัวร์โครงการภาพที่จอดรถหน้าร้าน แมวน้ำ',
 [bg('ii3','#e0f2fe','#fce7f3','#7a8aa8'), desk(240,134,100,'#0369a1'), '<g transform="translate(206 112)"><path d="M-34 -22l22 -4v48l-22 4zM-12 -26l22 4v48l-22 -4zM10 -22l22 -4v48l-22 4z" fill="#fff" stroke="#0369a1" stroke-width="1.6"/><rect x="-30" y="-12" width="14" height="10" fill="#bfdbfe"/><rect x="-8" y="-14" width="14" height="10" fill="#fde68a"/><text x="-1" y="8" font-size="5" font-weight="900" text-anchor="middle" fill="#0369a1">P</text><rect x="14" y="-12" width="14" height="10" fill="#bbf7d0"/></g>', GOAT(96,122,.75),
  FLOOR('#0c4a6e',.06), vignette('ii3')]+person('W',292,'#0284c7','#e8b896','hmm'))
open('/home/claude/work/s716.js','w').write(o)
