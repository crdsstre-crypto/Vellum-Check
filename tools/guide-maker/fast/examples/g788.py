import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lwphone','[ภาพประกอบนิทาน เช้าที่บ้านพ่อ โทนครีมฟ้า] มือถือแชตกลุ่มครอบครัว ข้อความพ่อ',
 [bg('zb7','#fef3c7','#e0f2fe','#a8987a',wall_tex=False), CHAT(198,62,[('l','พ่อ: บ้านยกให้น้องเล็ก'),('r','พี่: ไม่ใช่พินัยกรรม'),('l','น้อง: แต่พ่อพูดแล้ว')],86,92,'#78350f'), SEAL(128,104,'ไม่ตามแบบ','#a16207',-8,50),
  FLOOR('#78350f',.06), DUST(7,788,'#fff',.5), vignette('zb7')]+person('W',318,'#a16207','#e8b896','think'))
o+=P('lwhouse','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนเขียวเหลือง] บ้านกับลูกศรแยกไปทายาทสามคน หนังสือแบ่งมรดก',
 [bg('zb8','#dcfce7','#fef9c3','#8a9a7a'), '<g transform="translate(236 104)"><path d="M-14 -10l14 -14 14 14v18h-28z" fill="#fde68a" stroke="#a16207" stroke-width="2"/><path d="M0 8v8M-30 16h60M-30 16v8M0 16v8M30 16v8" stroke="#15803d" stroke-width="2"/>'+''.join(f'<circle cx="{x}" cy="30" r="5" fill="{c}"/>' for x,c in [(-30,'#0284c7'),(0,'#ea580c'),(30,'#16a34a')])+'</g>', DOC(126,100,60,36,'หนังสือแบ่งมรดก',[('ตกลงกันเอง','#15803d')],'#16a34a'),
  FLOOR('#14532d',.07), vignette('zb8')]+person('M',60,'#16a34a','#d8a882','firm'))
o+=P('lwproper','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงชมพู] พินัยกรรมเขียนเองลงวันที่ลายมือชื่อ นกฮูก',
 [bg('zb9','#ede9fe','#fce7f3','#8a7aa8'), desk(240,134,100,'#7c3aed'), DOC(204,104,76,40,'พินัยกรรม',[('ลงวันที่ + ลายมือชื่อ','#7c3aed')],'#6d28d9'), OWL(96,120,.75),
  FLOOR('#3b0764',.06), vignette('zb9')]+person('W',292,'#7c3aed','#e8b896','relief'))
open('/home/claude/work/s788.js','w').write(o)
