import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vpshelf','[ภาพประกอบนิทาน เช้าที่ร้านขายส่ง โทนชมพูครีม] ป้ายราคารวม VAT ชั้นขนม',
 [bg('f1','#ffe4e6','#fef9c3','#9a7a7a',wall_tex=False), '<g transform="translate(236 104)"><rect x="-44" y="-30" width="88" height="56" rx="3" fill="#fde68a" stroke="#a16207"/><path d="M-44 -2h88" stroke="#a16207" stroke-width="2"/>'+''.join(f'<rect x="{-38+i*20}" y="-24" width="14" height="20" rx="2" fill="{["#f472b6","#60a5fa","#34d399","#fbbf24"][i]}"/><rect x="{-38+i*20}" y="4" width="14" height="18" rx="2" fill="{["#a78bfa","#fb923c","#f87171","#22d3ee"][i]}"/>' for i in range(4))+'</g>', PRICETAG(150,96),
  FLOOR('#881337',.06), DUST(7,662,'#fff',.5), vignette('f1')]+person('W',318,'#e11d48','#e8b896','cry'))
o+=P('vpveg','[ภาพประกอบนิทาน บ่ายที่ร้าน โทนเขียวส้ม] ตะกร้าผักสด vs ขนม ตาชั่งเฉลี่ย',
 [bg('f2','#dcfce7','#ffedd5','#7a9a7a'), JSCALE(240,98,6,'#15803d','เสีย VAT','ไม่เสีย'), '<g transform="translate(150 118)"><path d="M-20 0h40l-6 18h-28z" fill="#a16207"/>'+''.join(f'<circle cx="{-12+i*8}" cy="{-4-(i%2)*4}" r="5" fill="{["#22c55e","#f97316","#ef4444","#84cc16"][i]}"/>' for i in range(4))+'</g>',
  FLOOR('#14532d',.07), vignette('f2')]+person('M',60,'#16a34a','#d8a882','shock'))
o+=P('vpbad','[ภาพประกอบนิทาน เย็นที่โต๊ะบัญชี โทนม่วงฟ้า] ใบแจ้งหนี้ค้าง ป้ายหนี้สูญ หนูน้อย',
 [bg('f3','#ede9fe','#e0f2fe','#7a7aa8'), desk(240,134,100,'#6d28d9'), DOC(240,84,84,42,'ใบแจ้งหนี้',[('85,000 ค้าง','#dc2626')],'#7c3aed'), SEAL(282,118,'หนี้สูญ','#6d28d9',10,44), MOUSE(96,122,.78),
  FLOOR('#3b0764',.06), vignette('f3')]+person('W',292,'#7c3aed','#e8b896','think'))
open('/home/claude/work/s662.js','w').write(o)
