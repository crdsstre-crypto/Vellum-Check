import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tpwall','[ภาพประกอบนิทาน เช้าในห้องเช่า โทนเขียวเข้มครีม] ผนังทาสีเขียว ชั้นวางลอย รูเจาะ',
 [bg('zr1x','#bbf7d0','#fef3c7','#6a8a6a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-46" y="-36" width="92" height="64" fill="#166534" opacity=".75"/>'+''.join(f'<rect x="{-36+i*26}" y="{-18+(i%2)*10}" width="22" height="4" fill="#d6a06a"/><circle cx="{-32+i*26}" cy="{-12+(i%2)*10}" r="1.4" fill="#1c1917"/><circle cx="{-20+i*26}" cy="{-12+(i%2)*10}" r="1.4" fill="#1c1917"/>' for i in range(3))+'<path d="M-46 28h92" stroke="#94a3b8" stroke-width="3"/></g>', SEAL(128,104,'ไม่ได้ขอ','#15803d',-8,42),
  FLOOR('#14532d',.07), DUST(7,834,'#fff',.5), vignette('zr1x')]+person('W',318,'#16a34a','#e8b896','hmm'))
o+=P('tprestore','[ภาพประกอบนิทาน บ่ายวันย้ายออก โทนขาวฟ้า] ลูกกลิ้งทาสีขาว ปูนอุดรู',
 [bg('zr2x','#f8fafc','#e0f2fe','#8a9aa8'), '<g transform="translate(236 104)"><rect x="-44" y="-30" width="88" height="56" fill="#fff" stroke="#cbd5e1"/><rect x="-44" y="-30" width="44" height="56" fill="#166534" opacity=".6"/><g transform="translate(6 -4) rotate(-20)"><rect x="-14" y="-6" width="28" height="12" rx="4" fill="#f1f5f9" stroke="#64748b" stroke-width="2"/><path d="M0 6v26" stroke="#a16207" stroke-width="3"/></g>'+''.join(f'<circle cx="{20+i*8}" cy="{-14+(i%2)*6}" r="2" fill="#e5e7eb" stroke="#94a3b8"/>' for i in range(3))+'</g>', SEAL(128,104,'คืนสภาพเดิม','#0369a1',-8,52),
  FLOOR('#334155',.06), vignette('zr2x')]+person('M',60,'#0369a1','#d8a882','wink'))
o+=P('tpask','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนชมพูเหลือง] เช็กลิสต์แต่งห้องเช่า หมีน้อย',
 [bg('zr3x','#fce7f3','#fef9c3','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'แต่งห้องเช่า',['ขอเป็นข้อความ+รูป','ตกลงเรื่องทำคืน','ใช้ของติดไม่เจาะ'],'#be185d',84,-2,1,11), BEAR(96,120,.65),
  FLOOR('#831843',.06), vignette('zr3x')]+person('W',292,'#db2777','#e8b896','shock'))
open('/home/claude/work/s834.js','w').write(o)
