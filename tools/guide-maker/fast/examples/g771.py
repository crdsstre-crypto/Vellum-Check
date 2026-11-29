import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('gcrule','[ภาพประกอบนิทาน เช้าที่ออฟฟิศ โทนเหลืองฟ้า] สัญญาค้ำประกันมีช่องลงลายมือชื่อ',
 [bg('zt4','#fef9c3','#e0f2fe','#9a9a7a',wall_tex=False), DOC(214,104,84,44,'สัญญาค้ำประกัน',[('ลายมือชื่อผู้ค้ำ ____','#a16207'),('หนี้ 60,000','#0369a1')],'#ca8a04'), '<g transform="translate(128 106) rotate(-20)"><rect x="-3" y="-24" width="6" height="34" rx="2" fill="#1d4ed8"/><path d="M-3 10l3 8 3 -8z" fill="#fde68a"/></g>',
  FLOOR('#713f12',.06), DUST(7,771,'#fff',.5), vignette('zt4')]+person('W',318,'#ca8a04','#e8b896','wink'))
o+=P('gcphone','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนชมพูฟ้า] แชตกลุ่ม พี่ค้ำให้เอง ไฮไลต์',
 [bg('zt5','#fce7f3','#e0f2fe','#a88a9a'), CHAT(198,62,[('l','น้องขอยืม 60,000'),('r','ถ้าน้องไม่จ่าย พี่ค้ำให้เอง'),('l','โอเคครับ')],86,92,'#831843'), SEAL(128,104,'นับได้ไหม?','#be185d',-8,52),
  FLOOR('#831843',.07), vignette('zt5')]+person('M',60,'#db2777','#d8a882','sad'))
o+=P('gcsafe','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวม่วง] ข้อความชี้แจงไม่ได้ค้ำ หมึกยักษ์',
 [bg('zt6','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), DOC(204,104,76,40,'ชี้แจง',[('ไม่ได้ตกลงค้ำประกัน','#15803d')],'#16a34a'), OCTOPUS(96,118,.85),
  FLOOR('#14532d',.06), vignette('zt6')]+person('W',292,'#16a34a','#e8b896','shock'))
open('/home/claude/work/s771.js','w').write(o)
