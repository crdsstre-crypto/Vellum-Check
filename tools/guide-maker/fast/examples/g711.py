import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('adsoap','[ภาพประกอบนิทาน เช้าที่ร้านสบู่ทำมือ โทนเขียวมิ้นต์] จอโฆษณา แถบคำเตือน',
 [bg('dd1','#ccfbf1','#fef3c7','#7a9a8a',wall_tex=False), '<g transform="translate(212 114)"><rect x="-40" y="-28" width="80" height="54" rx="4" fill="#0f172a"/><rect x="-36" y="-24" width="72" height="34" rx="2" fill="#99f6e4"/><rect x="-14" y="-18" width="28" height="20" rx="8" fill="#fde68a" stroke="#a16207"/><rect x="-36" y="12" width="72" height="10" fill="#fde047"/><text y="20" font-size="6.5" font-weight="900" text-anchor="middle" fill="#713f12">⚠ คำเตือน</text></g>', '<g transform="translate(134 106)">'+''.join(f'<rect x="{-14+i*9}" y="{-8-i*2}" width="8" height="{16+i*2}" rx="3" fill="{["#a7f3d0","#fde68a","#fbcfe8"][i]}" stroke="#0f766e"/>' for i in range(3))+'</g>',
  FLOOR('#134e4a',.06), DUST(7,711,'#fff',.5), vignette('dd1')]+person('W',318,'#0d9488','#e8b896','hmm'))
o+=P('adsample','[ภาพประกอบนิทาน บ่ายที่บูธงานแสดงสินค้า โทนม่วงส้ม] ตะกร้าตัวอย่าง ป้ายไม่ขาย',
 [bg('dd2','#ede9fe','#ffedd5','#8a7aa8'), '<g transform="translate(232 106)"><path d="M-30 -6h60l-6 26h-48z" fill="#d6a06a" stroke="#92400e"/>'+''.join(f'<rect x="{-24+i*12}" y="-16" width="10" height="12" rx="3" fill="{["#a7f3d0","#fde68a","#fbcfe8","#c4b5fd","#a7f3d0"][i]}"/>' for i in range(5))+'<path d="M-30 -6q30 -30 60 0" stroke="#92400e" stroke-width="2" fill="none"/></g>', SEAL(140,102,'ตัวอย่าง ไม่ขาย','#7c3aed',-8,74),
  FLOOR('#3b0764',.07), vignette('dd2')]+person('M',60,'#7c3aed','#d8a882','sad'))
o+=P('adauction','[ภาพประกอบนิทาน เย็นที่ห้องประมูล โทนน้ำเงินเหลือง] ค้อนประมูล ของใกล้หมดอายุ แรด',
 [bg('dd3','#dbeafe','#fef9c3','#7a8aa8'), desk(240,134,100,'#1d4ed8'), '<g transform="translate(206 104)"><rect x="-22" y="-12" width="44" height="24" rx="3" fill="#fff" stroke="#1d4ed8" stroke-width="2"/><text y="-2" font-size="6" font-weight="900" text-anchor="middle" fill="#1d4ed8">ใกล้หมดอายุ</text><text y="8" font-size="6" font-weight="900" text-anchor="middle" fill="#dc2626">EXP 12/25</text></g><g transform="translate(268 98) rotate(-25)"><rect x="-4" y="-2" width="30" height="5" rx="2" fill="#92400e"/><rect x="-12" y="-8" width="14" height="16" rx="3" fill="#78350f"/></g>', TURTLE(96,124,.75),
  FLOOR('#1e3a8a',.06), vignette('dd3')]+person('W',292,'#2563eb','#e8b896','sleepy'))
open('/home/claude/work/s711.js','w').write(o)
