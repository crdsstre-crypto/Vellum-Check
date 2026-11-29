import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('opcoconut','[ภาพประกอบนิทาน เช้าที่สวนมะพร้าว โทนเขียวครีม] บ้านไม้กลางสวน ป้าย ส.ค.1 กากบาท',
 [bg('cc1','#dcfce7','#fef3c7','#8a9a7a',wall_tex=False), '<g transform="translate(214 112)"><path d="M-26 -6l26 -20 26 20z" fill="#a16207"/><rect x="-22" y="-6" width="44" height="30" fill="#d6a06a" stroke="#78350f"/><rect x="-5" y="6" width="10" height="18" fill="#78350f"/>'+''.join(f'<g transform="translate({-46+i*84} -10)"><path d="M0 34v-40" stroke="#92400e" stroke-width="3"/><path d="M0 -6q-12 -4 -16 4M0 -6q12 -4 16 4M0 -6q-6 -12 -14 -12M0 -6q6 -12 14 -12" stroke="#16a34a" stroke-width="3" fill="none"/></g>' for i in range(2))+'</g>', '<g transform="translate(126 104)"><rect x="-18" y="-12" width="36" height="24" rx="2" fill="#fff" stroke="#64748b"/><text y="3" font-size="7" font-weight="900" text-anchor="middle" fill="#64748b">ส.ค.1</text><path d="M-18 -12l36 24M18 -12l-36 24" stroke="#dc2626" stroke-width="2.4"/></g>',
  FLOOR('#14532d',.06), DUST(7,734,'#fff',.5), vignette('cc1')]+person('W',318,'#16a34a','#e8b896','smile'))
o+=P('opproof','[ภาพประกอบนิทาน บ่ายที่ศาลาหมู่บ้าน โทนส้มฟ้า] ผู้สูงอายุให้การ ภาพถ่ายเก่า',
 [bg('cc2','#ffedd5','#e0f2fe','#a8988a'), '<g transform="translate(236 104)"><rect x="-36" y="-22" width="34" height="26" fill="#fef3c7" stroke="#92400e" stroke-width="2" transform="rotate(-6)"/><rect x="-32" y="-18" width="26" height="16" fill="#d6d3d1"/><rect x="4" y="-16" width="34" height="38" rx="2" fill="#fff" stroke="#c2410c" stroke-width="2"/><text x="21" y="-4" font-size="6" font-weight="900" text-anchor="middle" fill="#c2410c">บันทึก</text><text x="21" y="6" font-size="6" font-weight="900" text-anchor="middle" fill="#c2410c">พยาน</text></g>', '<g transform="translate(128 106)"><circle cy="-12" r="9" fill="#e8b896"/><path d="M-9 -16q9 -10 18 0" fill="#e5e7eb"/><rect x="-10" y="-3" width="20" height="22" rx="5" fill="#a16207"/><path d="M14 -2v22" stroke="#78350f" stroke-width="2.4"/></g>',
  FLOOR('#7c2d12',.07), vignette('cc2')]+person('M',60,'#ea580c','#d8a882','hmm'))
o+=P('opapply','[ภาพประกอบนิทาน เย็นที่สำนักงานที่ดิน โทนม่วงฟ้า] แฟ้มคำขอเฉพาะราย แผนที่สังเขป แพะ',
 [bg('cc3','#ede9fe','#e0f2fe','#8a7aa8'), desk(240,134,100,'#6d28d9'), DOC(204,104,76,40,'คำขอเฉพาะราย',[('แนบแผนที่สังเขป','#6d28d9')],'#7c3aed'), GOAT(96,124,.38),
  FLOOR('#3b0764',.06), vignette('cc3')]+person('W',292,'#7c3aed','#e8b896','star'))
open('/home/claude/work/s734.js','w').write(o)
