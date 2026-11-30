import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bicalendar','[ภาพประกอบนิทาน เช้าในคอนโด โทนครีมฟ้า] ปฏิทินวันที่ 40 จาก 45 กล่องไม้ยังไม่แกะ',
 [bg('zp1x','#fef3c7','#e0f2fe','#a8987a',wall_tex=False), DAYRING(214,92,'40','/45 วัน',.5,'#c2410c',13), '<g transform="translate(128 110)"><rect x="-26" y="-14" width="34" height="28" fill="#d6a06a" stroke="#92400e" stroke-width="2"/><rect x="-6" y="-26" width="30" height="24" fill="#e7b98a" stroke="#92400e" stroke-width="2"/><path d="M-26 0h34M-6 -14h30" stroke="#92400e"/></g>',
  FLOOR('#78350f',.06), DUST(7,806,'#fff',.5), vignette('zp1x')]+person('W',318,'#c2410c','#e8b896','laugh'))
o+=P('bicolor','[ภาพประกอบนิทาน บ่ายที่ห้องครัว โทนเทาม่วง] บานตู้สีเทาเข้ม เทียบแบบสีขาวด้าน',
 [bg('zp2x','#e2e8f0','#ede9fe','#8a8aa8'), '<g transform="translate(236 104)"><rect x="-40" y="-26" width="30" height="50" rx="2" fill="#fff" stroke="#94a3b8" stroke-width="2"/><text x="-25" y="34" font-size="5.5" font-weight="900" text-anchor="middle" fill="#475569">แบบ: ขาวด้าน</text><rect x="6" y="-26" width="30" height="50" rx="2" fill="#475569" stroke="#1e293b" stroke-width="2"/><text x="21" y="34" font-size="5.5" font-weight="900" text-anchor="middle" fill="#b91c1c">ส่งมา: เทาเข้ม</text><path d="M-4 -2h6" stroke="#b91c1c" stroke-width="3"/><circle cx="31" cy="0" r="2" fill="#cbd5e1"/></g>', SEAL(128,104,'ผิดแบบ','#7c3aed',-8,44),
  FLOOR('#1e293b',.07), vignette('zp2x')]+person('M',60,'#7c3aed','#d8a882','sleepy'))
o+=P('binext','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวชมพู] เช็กลิสต์สัญญาจ้าง ผึ้งน้อย',
 [bg('zp3x','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'สัญญาจ้างครั้งหน้า',['แบบ+รหัสสี','วันเริ่ม-วันเสร็จ','จ่ายตามงวดงาน'],'#15803d',86,-2,1,11), BEE(96,114,.95),
  FLOOR('#14532d',.06), vignette('zp3x')]+person('W',292,'#16a34a','#e8b896','think'))
open('/home/claude/work/s806.js','w').write(o)
