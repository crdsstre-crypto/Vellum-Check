import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('stdm','[ภาพประกอบนิทาน ค่ำในห้อง โทนม่วงชมพู] รีวิวดาวเดียวพร้อมรูปซุป ข้อความขู่',
 [bg('zd1x','#ede9fe','#fce7f3','#8a7aa8',wall_tex=False), CHAT(198,62,[('l','ลบรีวิวภายในพรุ่งนี้'),('l','ไม่งั้นโพสต์รูปเก่า'),('r','แคปไว้แล้วค่ะ')],84,92,'#7c3aed'), '<g transform="translate(128 104)"><rect x="-22" y="-26" width="44" height="50" rx="4" fill="#fff" stroke="#be185d"/><text y="-14" font-size="8" text-anchor="middle" fill="#facc15">★☆☆☆☆</text><ellipse cy="2" rx="14" ry="6" fill="#fde68a" stroke="#a16207"/><path d="M-6 -6q2 -5 0 -8M2 -6q2 -5 0 -8" stroke="#84cc16" stroke-width="1.6" fill="none"/><text y="20" font-size="5" font-weight="900" text-anchor="middle" fill="#be185d">ซุปกลิ่นบูด</text></g>',
  FLOOR('#3b0764',.07), DUST(7,820,'#fff',.5), vignette('zd1x')]+person('W',318,'#7c3aed','#e8b896','hmm'))
o+=P('stproof','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าเหลือง] แคปข้อความ ใบเสร็จ ลิงก์รีวิว',
 [bg('zd2x','#e0f2fe','#fef9c3','#7a8aa8'), DOC(236,104,84,46,'หลักฐาน',[('แคปข้อความขู่ 22:10','#b91c1c'),('ลิงก์รีวิว+ใบเสร็จ','#0369a1')],'#0284c7'), FINESLIP(128,104,'อย่าลบ','#0369a1'),
  FLOOR('#0c4a6e',.07), vignette('zd2x')]+person('M',60,'#0284c7','#d8a882','relief'))
o+=P('stsafe','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวชมพู] เช็กลิสต์รีวิวปลอดภัย หนูน้อย',
 [bg('zd3x','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'รีวิวปลอดภัย',['เล่าตามจริง','มีรูปและใบเสร็จ','ไม่ใช้คำหยาบ'],'#15803d',82,-2,1,11), MOUSE(96,126,.8),
  FLOOR('#14532d',.06), vignette('zd3x')]+person('W',292,'#16a34a','#e8b896','shock'))
open('/home/claude/work/s820.js','w').write(o)
