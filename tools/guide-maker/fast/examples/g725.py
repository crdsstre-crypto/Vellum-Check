import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cifeed','[ภาพประกอบนิทาน เช้าที่บ้านป้า โทนชมพูเทา] มือถือโพสต์ประกัน 8% ป้ายบริษัทเลิกแล้ว',
 [bg('rr1','#fce7f3','#e2e8f0','#9a8a8a',wall_tex=False), '<g transform="translate(212 112)"><rect x="-18" y="-32" width="36" height="60" rx="5" fill="#0f172a"/><rect x="-14" y="-26" width="28" height="46" rx="2" fill="#fff"/><rect x="-11" y="-22" width="22" height="12" rx="2" fill="#fbcfe8"/><text y="-13" font-size="7" font-weight="900" text-anchor="middle" fill="#be185d">8%</text><rect x="-11" y="-6" width="22" height="3" fill="#e2e8f0"/><rect x="-11" y="0" width="18" height="3" fill="#e2e8f0"/></g>', '<g transform="translate(130 104)"><rect x="-22" y="-14" width="44" height="28" rx="3" fill="#fff" stroke="#64748b" stroke-width="2"/><text y="-2" font-size="6.5" font-weight="900" text-anchor="middle" fill="#64748b">บริษัท</text><text y="8" font-size="6.5" font-weight="900" text-anchor="middle" fill="#dc2626">เลิกแล้ว</text></g>',
  FLOOR('#831843',.06), DUST(7,725,'#fff',.5), vignette('rr1')]+person('W',318,'#db2777','#e8b896','star'))
o+=P('cisign','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเหลืองแดง] ธงแดง 3 ผืน บัญชีส่วนตัว',
 [bg('rr2','#fef9c3','#fee2e2','#a8987a'), '<g transform="translate(236 104)">'+''.join(f'<g transform="translate({-28+i*28} 0)"><path d="M0 22v-44" stroke="#78350f" stroke-width="2.4"/><path d="M1 -22h20l-5 7 5 7h-20z" fill="#ef4444"/></g>' for i in range(3))+'</g>', SEAL(136,104,'บัญชีส่วนตัว','#dc2626',-8,64),
  FLOOR('#7f1d1d',.07), vignette('rr2')]+person('M',60,'#dc2626','#d8a882','laugh'))
o+=P('citransfer','[ภาพประกอบนิทาน เย็นที่ธนาคาร โทนเขียวฟ้า] โทรศัพท์สายด่วนธนาคาร ป้ายระงับบัญชี นกฮูก',
 [bg('rr3','#dcfce7','#e0f2fe','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 112)"><rect x="-16" y="-26" width="32" height="50" rx="5" fill="#0f172a"/><rect x="-12" y="-20" width="24" height="36" rx="2" fill="#bbf7d0"/><text y="-6" font-size="6" font-weight="900" text-anchor="middle" fill="#15803d">ระงับ</text><text y="4" font-size="6" font-weight="900" text-anchor="middle" fill="#15803d">บัญชี</text></g>', OWL(96,122,.75),
  FLOOR('#14532d',.06), vignette('rr3')]+person('W',292,'#16a34a','#e8b896','shock'))
open('/home/claude/work/s725.js','w').write(o)
