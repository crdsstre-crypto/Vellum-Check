import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('crmonthly','[ภาพประกอบนิทาน เช้าที่บ้านลุง โทนชมพูเทา] มือถือโพสต์ข่าวใกล้ล้ม ปฏิทิน 30 วัน',
 [bg('dd1','#fce7f3','#e2e8f0','#9a8a8a',wall_tex=False), '<g transform="translate(212 112)"><rect x="-18" y="-32" width="36" height="60" rx="5" fill="#0f172a"/><rect x="-14" y="-26" width="28" height="46" rx="2" fill="#fff"/><rect x="-11" y="-22" width="22" height="12" rx="2" fill="#fecaca"/><text y="-13" font-size="6" font-weight="900" text-anchor="middle" fill="#b91c1c">ใกล้ล้ม!</text><rect x="-11" y="-6" width="22" height="3" fill="#e2e8f0"/><rect x="-11" y="0" width="18" height="3" fill="#e2e8f0"/></g>', DAYRING(126,100,'30','วัน',.72,'#be185d',16),
  FLOOR('#831843',.06), DUST(7,735,'#fff',.5), vignette('dd1')]+person('W',318,'#db2777','#e8b896','sleepy'))
o+=P('crstop','[ภาพประกอบนิทาน บ่ายที่บริษัทประกัน โทนฟ้าเหลือง] ป้ายหยุดรับรายใหม่ แต่ประตูบริการเปิด',
 [bg('dd2','#e0f2fe','#fef9c3','#7a8aa8'), '<g transform="translate(236 104)"><rect x="-38" y="-26" width="34" height="48" rx="2" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/><text x="-21" y="0" font-size="6" font-weight="900" text-anchor="middle" fill="#0369a1">บริการปกติ</text><rect x="4" y="-16" width="38" height="20" rx="3" fill="#fff" stroke="#dc2626" stroke-width="2"/><text x="23" y="-3" font-size="6" font-weight="900" text-anchor="middle" fill="#dc2626">ห้ามขยาย</text></g>', SEAL(128,104,'ทำงานปกติ','#0369a1',-8,58),
  FLOOR('#0c4a6e',.07), vignette('dd2')]+person('M',60,'#0284c7','#d8a882','shock'))
o+=P('crcheck','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวพีช] เช็กลิสต์ข่าวปลอม 4 ข้อ แพนด้า',
 [bg('dd3','#dcfce7','#ffedd5','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 112)"><rect x="-36" y="-24" width="72" height="44" rx="3" fill="#fff" stroke="#15803d" stroke-width="2"/>'+''.join(f'<path d="M-30 {-16+i*10}l4 4 6 -7" stroke="#dc2626" stroke-width="2" fill="none"/><rect x="-18" y="{-16+i*10}" width="{44-i*6}" height="4" rx="2" fill="#bbf7d0"/>' for i in range(4))+'</g>', PANDA(96,122,.75),
  FLOOR('#14532d',.06), vignette('dd3')]+person('W',292,'#16a34a','#e8b896','hmm'))
open('/home/claude/work/s735.js','w').write(o)
