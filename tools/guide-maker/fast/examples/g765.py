import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('mglot','[ภาพประกอบนิทาน ค่ำที่ลานจอดรถร้าง โทนม่วงเทาเข้ม] เงาสามคน ไฟถนนกะพริบ',
 [bg('zn4','#ddd6fe','#cbd5e1','#6a6a8a',wall_tex=False), '<g transform="translate(214 106)">'+''.join(f'<g transform="translate({-26+i*22} 0)"><circle cy="-18" r="7" fill="#334155"/><path d="M-9 22q0 -32 9 -32t9 32z" fill="#334155"/></g>' for i in range(3))+'<text y="34" font-size="7" font-weight="900" text-anchor="middle" fill="#dc2626">3 คนขึ้นไป</text></g>', '<g transform="translate(126 104)"><path d="M0 26v-44h12" stroke="#475569" stroke-width="3" fill="none"/><path d="M8 -18h10l-4 8h-4z" fill="#fde047"/><path d="M13 -10l-10 30h22z" fill="#fde047" opacity=".25"/></g>',
  FLOOR('#1e1b4b',.08), DUST(7,765,'#fff',.4), vignette('zn4')]+person('W',318,'#7c3aed','#e8b896','wink'))
o+=P('mgpolice','[ภาพประกอบนิทาน บ่ายที่สถานีตำรวจ โทนฟ้าเหลือง] แชตนัดหมาย โปรไฟล์ผู้ขาย แผนที่จุดนัด',
 [bg('zn5','#e0f2fe','#fef9c3','#7a8aa8'), CHAT(198,62,[('l','ขาย iPhone 8,000'),('l','เจอลานจอด 3 ทุ่ม'),('r','โอเคครับ')],84,92,'#1e3a8a'), '<g transform="translate(128 104)"><path d="M0 -20l16 6v12q0 14 -16 20q-16 -6 -16 -20v-12z" fill="#1d4ed8" stroke="#1e3a8a" stroke-width="2"/><path d="M0 -10l3 6h6l-5 4 2 6 -6 -4 -6 4 2 -6 -5 -4h6z" fill="#facc15"/></g>',
  FLOOR('#0c4a6e',.07), vignette('zn5')]+person('M',60,'#0284c7','#d8a882','laugh'))
o+=P('mgsafe','[ภาพประกอบนิทาน กลางวันหน้าห้าง โทนเขียวส้ม] กล้องวงจรปิด เช็กลิสต์นัดเจอ หนูน้อย',
 [bg('zn6','#dcfce7','#ffedd5','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'นัดเจอปลอดภัย',['กลางวัน','มีกล้อง','พาเพื่อน','ไม่พกเงินสด'],'#15803d',80,-2,1,11), '<g transform="translate(150 70)"><rect x="-10" y="-6" width="20" height="10" rx="3" fill="#334155"/><circle cx="-6" cy="-1" r="3" fill="#0ea5e9"/><path d="M8 -2l8 -8" stroke="#334155" stroke-width="3"/></g>', MOUSE(96,124,.8),
  FLOOR('#14532d',.06), vignette('zn6')]+person('W',292,'#16a34a','#e8b896','hmm'))
open('/home/claude/work/s765.js','w').write(o)
