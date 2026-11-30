import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tfpen','[ภาพประกอบนิทาน เช้าที่ร้านกาแฟ โทนครีมฟ้า] สัญญากู้ฉบับเดียว ลายเซ็นผู้กู้สองคน',
 [bg('zr1x','#fef3c7','#e0f2fe','#a8987a',wall_tex=False), DOC(214,104,84,46,'สัญญากู้ยืม 100,000',[('ผู้กู้ร่วม: A ลงชื่อ','#0369a1'),('ผู้กู้ร่วม: B ลงชื่อ','#0369a1')],'#0284c7'), '<g transform="translate(128 108)"><path d="M-16 -6h28v14q0 10 -14 10q-14 0 -14 -10z" fill="#fff" stroke="#92400e" stroke-width="2"/><path d="M12 -2q8 0 8 6t-8 6" stroke="#92400e" stroke-width="2" fill="none"/><path d="M-8 -12q2 -6 0 -10M0 -12q2 -6 0 -10" stroke="#a8a29e" stroke-width="1.6" fill="none"/><ellipse cy="20" rx="20" ry="3" fill="#d6d3d1"/></g>',
  FLOOR('#78350f',.06), DUST(7,808,'#fff',.5), vignette('zr1x')]+person('W',318,'#0284c7','#e8b896','firm'))
o+=P('tfhalf','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนม่วงเหลือง] เหรียญแบ่งครึ่ง เครื่องหมายคำถาม',
 [bg('zr2x','#ede9fe','#fef9c3','#8a7aa8'), CHAT(198,62,[('l','ผมรับแค่ครึ่งเดียว'),('r','สัญญาเป็นผู้กู้ร่วม'),('r','เรียกเต็มได้ครับ')],84,92,'#7c3aed'), '<g transform="translate(128 108)"><path d="M-2 -20a20 20 0 0 0 0 40z" fill="#facc15" stroke="#a16207" stroke-width="2"/><path d="M4 -20a20 20 0 0 1 0 40z" fill="#fde68a" stroke="#a16207" stroke-width="2" stroke-dasharray="3 2"/><text x="-10" y="4" font-size="8" font-weight="900" text-anchor="middle" fill="#a16207">50</text></g>',
  FLOOR('#3b0764',.07), vignette('zr2x')]+person('M',60,'#7c3aed','#d8a882','cry'))
o+=P('tfnext','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวชมพู] เช็กลิสต์สัญญากู้ร่วม เต่า',
 [bg('zr3x','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'กู้ร่วมครั้งหน้า',['ร่วมกันรับผิดเต็ม','สำเนาบัตรทุกคน','ที่อยู่สำรอง'],'#15803d',84,-2,1,11), TURTLE(96,124,.8),
  FLOOR('#14532d',.06), vignette('zr3x')]+person('W',292,'#16a34a','#e8b896','wink'))
open('/home/claude/work/s808.js','w').write(o)
