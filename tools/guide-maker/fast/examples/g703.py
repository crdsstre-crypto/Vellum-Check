import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rtplant','[ภาพประกอบนิทาน เช้าที่ร้านต้นไม้ โทนเขียวครีม] บัตรบำนาญมีป้ายพักจ่าย',
 [bg('v1','#dcfce7','#fef9c3','#8a9a7a',wall_tex=False), '<g transform="translate(214 106)"><rect x="-34" y="-22" width="68" height="40" rx="4" fill="#fff" stroke="#15803d" stroke-width="2"/><text y="-8" font-size="7" font-weight="900" text-anchor="middle" fill="#15803d">บำนาญชราภาพ</text><g transform="rotate(-10)"><rect x="-24" y="0" width="48" height="12" rx="3" fill="#fde68a" stroke="#a16207"/><text y="9" font-size="7" font-weight="900" text-anchor="middle" fill="#713f12">พักจ่าย</text></g></g>', '<g transform="translate(128 112)">'+''.join(f'<g transform="translate({i*14} 0)"><path d="M-5 0h10l-2 12h-6z" fill="#c2410c"/><path d="M0 0q-6 -10 0 -16q6 6 0 16" fill="#4ade80"/></g>' for i in range(3))+'</g>',
  FLOOR('#14532d',.06), DUST(7,703,'#fff',.5), vignette('v1')]+person('W',318,'#16a34a','#e8b896','sad'))
o+=P('rtjobless','[ภาพประกอบนิทาน บ่ายที่สำนักงาน โทนส้มฟ้า] ลูกศรว่างงาน+บำนาญ เปลี่ยนเป็นบำเหน็จ',
 [bg('v2','#ffedd5','#e0f2fe','#a8988a'), '<g transform="translate(232 98)"><rect x="-48" y="-22" width="34" height="18" rx="3" fill="#fed7aa"/><text x="-31" y="-10" font-size="6.5" font-weight="900" text-anchor="middle" fill="#c2410c">ว่างงาน</text><rect x="-48" y="4" width="34" height="18" rx="3" fill="#bfdbfe"/><text x="-31" y="16" font-size="6.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">บำนาญ</text><path d="M-10 0h18l-5 -4M8 0l-5 4" stroke="#334155" stroke-width="2.4" fill="none"/><rect x="12" y="-22" width="38" height="18" rx="3" fill="#fed7aa"/><text x="31" y="-10" font-size="6.5" font-weight="900" text-anchor="middle" fill="#c2410c">ว่างงาน</text><rect x="12" y="4" width="38" height="18" rx="3" fill="#bbf7d0"/><text x="31" y="16" font-size="6.5" font-weight="900" text-anchor="middle" fill="#15803d">บำเหน็จ</text></g>',
  FLOOR('#7c2d12',.07), vignette('v2')]+person('M',60,'#ea580c','#d8a882','hmm'))
o+=P('rtcontract','[ภาพประกอบนิทาน เย็นที่โต๊ะเจ้าของร้าน โทนชมพูฟ้า] เช็กลิสต์ก่อนจ้าง ลูกแมวน้ำ',
 [bg('v3','#fce7f3','#e0f2fe','#9a8aa8'), desk(240,134,100,'#be185d'), DOC(200,100,76,40,'คุยก่อนจ้าง',[('✓ บำนาญ ✓ แจ้งเข้า','#be185d')],'#db2777'), OWL(98,122,.75),
  FLOOR('#831843',.06), vignette('v3')]+person('W',292,'#db2777','#e8b896','star'))
open('/home/claude/work/s703.js','w').write(o)
