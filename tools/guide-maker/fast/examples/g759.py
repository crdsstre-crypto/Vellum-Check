import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('clgift','[ภาพประกอบนิทาน เช้าที่บ้านแม่ โทนพีชครีม] หนังสือยกให้มีเงื่อนไข ที่ดินกับบ้านสองชั้น',
 [bg('zh1','#ffedd5','#fef3c7','#a8988a',wall_tex=False), DOC(214,104,82,44,'หนังสือยกให้',[('ถ้าย้ายไปต่างประเทศ','#c2410c'),('→ ตกเป็นของพี่','#dc2626')],'#ea580c'), '<g transform="translate(128 108)"><path d="M-30 14h60" stroke="#15803d" stroke-width="5"/><path d="M-20 -8l20 -16 20 16z" fill="#c2410c"/><rect x="-16" y="-8" width="32" height="22" fill="#fde68a" stroke="#92400e"/><rect x="-10" y="-4" width="8" height="7" fill="#bae6fd"/><rect x="2" y="-4" width="8" height="7" fill="#bae6fd"/><rect x="-4" y="6" width="8" height="8" fill="#92400e"/></g>',
  FLOOR('#7c2d12',.06), DUST(7,759,'#fff',.5), vignette('zh1')]+person('W',318,'#ea580c','#e8b896','think'))
o+=P('clclaim','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าม่วง] ใบเสร็จค่าก่อสร้าง ตาชั่งบ้านกับเงิน',
 [bg('zh2','#e0f2fe','#ede9fe','#7a8aa8'), LETTER(196,70,'ค่าสร้างบ้าน',['โครงสร้าง 650,000','หลังคา 180,000','ตกแต่ง 370,000','รวม 1,200,000'],'#4f46e5',98,2,1,12), '<g transform="translate(128 106)"><path d="M0 -24v36M-22 -16l22 -4 22 4" stroke="#4f46e5" stroke-width="3" fill="none"/><path d="M-22 -16l-8 14h16zM22 -12l-8 14h16z" fill="#c7d2fe" stroke="#4f46e5"/><path d="M-26 -8l4 -4 4 4v4h-8z" fill="#fde68a"/><circle cx="22" cy="-2" r="4" fill="#facc15"/></g>',
  FLOOR('#312e81',.07), vignette('zh2')]+person('M',60,'#4f46e5','#d8a882','firm'))
o+=P('clagree','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวเหลือง] บันทึกข้อตกลงก่อนสร้าง กวางน้อย',
 [bg('zh3','#dcfce7','#fef9c3','#8a9a7a'), desk(240,134,100,'#15803d'), DOC(204,104,76,40,'บันทึกข้อตกลง',[('ค่าบ้านถ้าเงื่อนไขเกิด','#15803d')],'#16a34a'), FAWN(96,120,.72),
  FLOOR('#14532d',.06), vignette('zh3')]+person('W',292,'#16a34a','#e8b896','hmm'))
open('/home/claude/work/s759.js','w').write(o)
