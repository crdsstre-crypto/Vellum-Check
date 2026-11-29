import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cpcoop','[ภาพประกอบนิทาน เช้าที่ห้องประชุมสหกรณ์ตลาด โทนเขียวเหลือง] สมุดสมาชิกสหกรณ์ ป้ายยกเว้น',
 [bg('l1','#dcfce7','#fef9c3','#8a9a7a',wall_tex=False), COOPBOOK(236,96,'#16a34a'), '<g transform="translate(144 104)">'+''.join(f'<circle cx="{-16+i*16}" cy="{(i%2)*6}" r="7" fill="{["#fda4af","#93c5fd","#fde68a"][i]}" stroke="#15803d"/>' for i in range(3))+'<text y="22" font-size="7" font-weight="900" text-anchor="middle" fill="#15803d">สมาชิก</text></g>',
  FLOOR('#14532d',.06), DUST(7,693,'#fff',.5), vignette('l1')]+person('W',318,'#16a34a','#e8b896','laugh'))
o+=P('cpcart','[ภาพประกอบนิทาน บ่ายที่ลานรถเข็น โทนส้มฟ้า] รถเข็นให้เช่า ป้าย VAT แยกกับดอกเบี้ย SBT',
 [bg('l2','#ffedd5','#e0f2fe','#a88a7a'), '<g transform="translate(236 104)"><rect x="-30" y="-24" width="60" height="30" rx="4" fill="#fb923c" stroke="#c2410c" stroke-width="2"/><rect x="-24" y="-34" width="48" height="10" fill="#fef3c7" stroke="#c2410c"/><circle cx="-18" cy="12" r="7" fill="#334155"/><circle cx="18" cy="12" r="7" fill="#334155"/><path d="M30 -16h12" stroke="#c2410c" stroke-width="3"/></g>', '<g transform="translate(146 112)"><rect x="-22" y="-20" width="44" height="16" rx="3" fill="#bfdbfe"/><text y="-9" font-size="7.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">ค่าเช่า→VAT</text><rect x="-22" y="4" width="44" height="16" rx="3" fill="#fde68a"/><text y="15" font-size="7.5" font-weight="900" text-anchor="middle" fill="#a16207">ดอกเบี้ย→SBT</text></g>',
  FLOOR('#7c2d12',.07), vignette('l2')]+person('M',60,'#ea580c','#d8a882','cry'))
o+=P('cpledger','[ภาพประกอบนิทาน เย็นที่โต๊ะบัญชี โทนม่วงชมพู] สมุดสองเล่มแยกสี ลูกกวาง',
 [bg('l3','#f3e8ff','#fce7f3','#9a8aa8'), desk(240,134,100,'#7e22ce'), '<g transform="translate(240 96)"><rect x="-40" y="-22" width="36" height="44" rx="3" fill="#fde68a" stroke="#a16207" stroke-width="2"/><text x="-22" y="2" font-size="8" font-weight="900" text-anchor="middle" fill="#a16207">SBT</text><rect x="4" y="-22" width="36" height="44" rx="3" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/><text x="22" y="2" font-size="8" font-weight="900" text-anchor="middle" fill="#1d4ed8">VAT</text></g>', TOUCAN(98,120,.75),
  FLOOR('#3b0764',.06), vignette('l3')]+person('W',292,'#9333ea','#e8b896','sleepy'))
open('/home/claude/work/s693.js','w').write(o)
