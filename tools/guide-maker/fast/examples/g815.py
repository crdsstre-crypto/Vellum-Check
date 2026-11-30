import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sphour','[ภาพประกอบนิทาน ค่ำบนรถไฟฟ้า โทนน้ำเงินเหลือง] กระเป๋าเปิด ช่องมือถือว่าง นาฬิกา',
 [bg('zy1x','#dbeafe','#fef9c3','#5a6a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-44" y="-30" width="88" height="34" rx="6" fill="#e2e8f0" stroke="#64748b"/>'+''.join(f'<rect x="{-38+i*26}" y="-24" width="22" height="22" rx="3" fill="#1e3a8a" opacity=".55"/>' for i in range(3))+'<path d="M-44 4h88" stroke="#facc15" stroke-width="3"/><g transform="translate(0 22)"><path d="M-16 -6h32l-4 18h-24z" fill="#7c3aed"/><rect x="-6" y="-10" width="12" height="8" rx="2" fill="none" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="2 2"/></g></g>', '<g transform="translate(128 98)"><circle r="16" fill="#fff" stroke="#1d4ed8" stroke-width="3"/><path d="M0 0v-10M0 0l-7 4" stroke="#1e1b4b" stroke-width="2.4" stroke-linecap="round"/><text y="28" font-size="7" font-weight="900" text-anchor="middle" fill="#1d4ed8">20:30</text></g>',
  FLOOR('#1e3a8a',.08), DUST(7,815,'#fff',.5), vignette('zy1x')]+person('W',318,'#1d4ed8','#e8b896','star'))
o+=P('spbank','[ภาพประกอบนิทาน บ่ายที่ธนาคาร โทนเขียวชมพู] รายการโอน 2 รายการ 46,000',
 [bg('zy2x','#dcfce7','#fce7f3','#8a9a8a'), DOC(236,104,84,46,'รายการที่ไม่ได้ทำ',[('20:41 โอน 30,000','#b91c1c'),('20:44 โอน 16,000','#b91c1c')],'#16a34a'), FINESLIP(128,104,'ใบแจ้งความ','#15803d'),
  FLOOR('#14532d',.07), vignette('zy2x')]+person('M',60,'#16a34a','#d8a882','smile'))
o+=P('splock','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงฟ้า] เช็กลิสต์ตั้งค่ามือถือ เพนกวิน',
 [bg('zy3x','#ede9fe','#e0f2fe','#8a7aa8'), desk(240,134,100,'#7c3aed'), LETTER(204,98,'ตั้งค่ามือถือ',['รหัสแอปคนละชุด','สแกนหน้าในแอป','วงเงินโอนต่ำ','เปิดค้นหาเครื่อง'],'#7c3aed',86,-2,1,11), PENGUIN(96,122,.75),
  FLOOR('#3b0764',.06), vignette('zy3x')]+person('W',292,'#7c3aed','#e8b896','sleepy'))
open('/home/claude/work/s815.js','w').write(o)
