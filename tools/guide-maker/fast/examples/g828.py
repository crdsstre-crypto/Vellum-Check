import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ecdoor','[ภาพประกอบนิทาน เช้าหน้าบ้านในตลาด โทนครีมฟ้า] เล่มใบเสร็จร้าน ตู้เย็น',
 [bg('zl1x','#fef3c7','#e0f2fe','#a8987a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-44" y="-24" width="40" height="48" rx="3" fill="#fff" stroke="#a16207" stroke-width="2"/><rect x="-44" y="-24" width="40" height="10" fill="#a16207"/><text x="-24" y="-17" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">ใบเสร็จร้าน</text><text x="-24" y="-2" font-size="5.5" font-weight="900" text-anchor="middle" fill="#78350f">เลขที่ 0457</text><text x="-24" y="10" font-size="6" font-weight="900" text-anchor="middle" fill="#15803d">1,800 บาท</text><rect x="8" y="-30" width="30" height="58" rx="4" fill="#e0f2fe" stroke="#64748b" stroke-width="2"/><path d="M8 -6h30M32 -24v12M32 0v14" stroke="#64748b" stroke-width="2"/></g>', SEAL(128,104,'จ่ายแล้ว','#a16207',-8,42),
  FLOOR('#78350f',.06), DUST(7,828,'#fff',.5), vignette('zl1x')]+person('W',318,'#ca8a04','#e8b896','star'))
o+=P('ecreply','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนชมพูเทา] โทรศัพท์ ร้านบอกจ่ายซ้ำ รูปใบเสร็จ',
 [bg('zl2x','#fce7f3','#e2e8f0','#a88a9a'), CHAT(198,62,[('l','คนนั้นลาออกแล้ว'),('l','ป้ายังค้างงวดนี้'),('r','มีใบเสร็จเล่มร้าน')],84,92,'#be185d'), '<g transform="translate(128 106)"><rect x="-14" y="-24" width="28" height="48" rx="5" fill="#0f172a"/><rect x="-10" y="-19" width="20" height="32" rx="2" fill="#fef3c7"/><rect x="-6" y="-14" width="12" height="16" fill="#fff" stroke="#a16207"/></g>',
  FLOOR('#831843',.07), vignette('zl2x')]+person('M',60,'#db2777','#d8a882','cry'))
o+=P('ecsafe','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวฟ้า] เช็กลิสต์ผ่อนกับร้าน นาก',
 [bg('zl3x','#dcfce7','#e0f2fe','#8a9a8a'), desk(240,134,100,'#0f766e'), LETTER(204,98,'ผ่อนกับร้าน',['โอนเข้าบัญชีร้าน','ใบเสร็จทุกงวด','คนเก็บใหม่ โทรถาม'],'#0f766e',84,-2,1,11), OTTER(96,122,.75),
  FLOOR('#134e4a',.06), vignette('zl3x')]+person('W',292,'#0d9488','#e8b896','laugh'))
open('/home/claude/work/s828.js','w').write(o)
