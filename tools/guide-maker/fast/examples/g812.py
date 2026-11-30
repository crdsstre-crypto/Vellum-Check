import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('hwtable','[ภาพประกอบนิทาน เช้าที่บ้าน โทนชมพูครีม] โต๊ะเต็มลูกปัด พวงกุญแจ ถาดงาน',
 [bg('zv1x','#fce7f3','#fef3c7','#a88a9a',wall_tex=False), '<g transform="translate(214 108)"><rect x="-44" y="0" width="88" height="8" rx="2" fill="#d6a06a"/>'+''.join(f'<circle cx="{-36+i*6}" cy="{-4-(i*5)%7}" r="2.6" fill="{["#f472b6","#60a5fa","#facc15","#a78bfa","#34d399"][i%5]}"/>' for i in range(13))+'<g transform="translate(26 -18)"><circle r="6" fill="none" stroke="#94a3b8" stroke-width="2"/>'+''.join(f'<circle cy="{8+i*5}" r="2.4" fill="{["#f472b6","#60a5fa","#facc15"][i%3]}"/>' for i in range(4))+'</g></g>', SEAL(128,104,'ชิ้นละ 4 บาท','#be185d',-8,54),
  FLOOR('#831843',.06), DUST(7,812,'#fff',.5), vignette('zv1x')]+person('W',318,'#db2777','#e8b896','relief'))
o+=P('hwcount','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนฟ้าเหลือง] สรุปยอดชิ้นงาน 6,240 ชิ้น ค้าง 21,960',
 [bg('zv2x','#e0f2fe','#fef9c3','#7a8aa8'), DOC(236,104,84,46,'สรุปงานที่ส่ง',[('6,240 ชิ้น × 4 บาท','#0369a1'),('ค้าง 21,960 บาท','#b91c1c')],'#0284c7'), '<g transform="translate(128 108)">'+''.join(f'<rect x="{-24+i*16}" y="{-6-i*8}" width="14" height="{18+i*8}" rx="2" fill="#fde68a" stroke="#a16207"/>' for i in range(3))+'</g>',
  FLOOR('#0c4a6e',.07), vignette('zv2x')]+person('M',60,'#0284c7','#d8a882','shock'))
o+=P('hwnext','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวส้ม] เช็กลิสต์รับงานไปทำที่บ้าน กระรอก',
 [bg('zv3x','#dcfce7','#ffedd5','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'รับงานครั้งหน้า',['ราคาต่อชิ้นเป็นข้อความ','ใบรับงานทุกครั้ง','ตกลงรอบจ่าย'],'#15803d',86,-2,1,11), SQUIRREL(96,120,.75),
  FLOOR('#14532d',.06), vignette('zv3x')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s812.js','w').write(o)
