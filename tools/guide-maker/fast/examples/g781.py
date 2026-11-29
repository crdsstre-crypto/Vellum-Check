import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bmmom','[ภาพประกอบนิทาน เช้าที่ที่ดินติดบ้าน โทนเขียวเหลือง] โฉนดชื่อเด็ก ป้ายต้องขอศาล',
 [bg('zj4','#dcfce7','#fef9c3','#8a9a7a',wall_tex=False), DOC(214,104,82,44,'โฉนด',[('เจ้าของ: ด.ช. อายุ 12','#15803d'),('ได้มรดกจากพ่อ','#a16207')],'#16a34a'), GAVEL(128,110,.85),
  FLOOR('#14532d',.06), DUST(7,781,'#fff',.5), vignette('zj4')]+person('W',318,'#16a34a','#e8b896','relief'))
o+=P('bmcheck','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าม่วง] ร่างสัญญาจะซื้อจะขายมีเงื่อนไขศาลอนุญาต มัดจำ',
 [bg('zj5','#e0f2fe','#ede9fe','#7a8aa8'), LETTER(196,70,'สัญญาจะซื้อจะขาย',['ยื่นศาลใน 30 วัน','โอนหลังศาลอนุญาต','ไม่อนุญาต=คืนมัดจำ'],'#4f46e5',100,2,1,12), '<g transform="translate(128 106)"><rect x="-20" y="-12" width="40" height="26" rx="2" fill="#fde68a" stroke="#a16207"/><text y="2" font-size="6" font-weight="900" text-anchor="middle" fill="#a16207">มัดจำ</text><text y="10" font-size="6" font-weight="900" text-anchor="middle" fill="#a16207">200,000</text></g>',
  FLOOR('#312e81',.07), vignette('zj5')]+person('M',60,'#4f46e5','#d8a882','star'))
o+=P('bmrules','[ภาพประกอบนิทาน เย็นที่บ้าน โทนส้มชมพู] คำสั่งศาลอนุญาตขาย จิงโจ้แม่ลูก',
 [bg('zj6','#ffedd5','#fce7f3','#a8988a'), desk(240,134,100,'#c2410c'), DOC(204,104,76,40,'คำสั่งศาล',[('อนุญาตให้ขาย','#15803d')],'#ea580c'), KANGAROO(96,120,.8),
  FLOOR('#7c2d12',.06), vignette('zj6')]+person('W',292,'#ea580c','#e8b896','cry'))
open('/home/claude/work/s781.js','w').write(o)
