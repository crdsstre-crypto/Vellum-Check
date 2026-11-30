import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('hwdebt','[ภาพประกอบนิทาน เช้าที่บ้านแม่ โทนชมพูฟ้า] บิลหนี้บัตรเครดิต สหกรณ์ ทาวน์เฮาส์',
 [bg('zb1x','#fce7f3','#e0f2fe','#a88a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-44" y="-20" width="34" height="40" rx="2" fill="#fff" stroke="#be185d"/><text x="-27" y="-8" font-size="5" font-weight="900" text-anchor="middle" fill="#be185d">บัตรเครดิต</text><text x="-27" y="4" font-size="6" font-weight="900" text-anchor="middle" fill="#b91c1c">ค้าง</text><rect x="-4" y="-14" width="34" height="40" rx="2" fill="#fff" stroke="#be185d"/><text x="13" y="-2" font-size="5" font-weight="900" text-anchor="middle" fill="#be185d">สหกรณ์</text><text x="13" y="10" font-size="6" font-weight="900" text-anchor="middle" fill="#b91c1c">ค้าง</text><path d="M34 -10l12 -10 12 10v24h-24z" fill="#fde68a" stroke="#a16207"/></g>', SEAL(128,104,'ระหว่างจัดการ','#be185d',-8,58),
  FLOOR('#831843',.06), DUST(7,818,'#fff',.5), vignette('zb1x')]+person('W',318,'#db2777','#e8b896','laugh'))
o+=P('hwbooks','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเหลืองเขียว] สมุดบัญชีกองมรดก ปฏิทินครบ 1 ปี',
 [bg('zb2x','#fef9c3','#dcfce7','#9a9a7a'), DOC(236,104,84,46,'บัญชีกองมรดก',[('จ่ายเจ้าหนี้แล้ว 2/3','#15803d'),('แบ่งเมื่อจ่ายครบ','#a16207')],'#ca8a04'), DAYRING(128,98,'1','ปี',.5,'#ca8a04',14),
  FLOOR('#713f12',.07), vignette('zb2x')]+person('M',60,'#ca8a04','#d8a882','shock'))
o+=P('hwtrack','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงครีม] เช็กลิสต์ทายาท ลูกแกะ',
 [bg('zb3x','#ede9fe','#fef3c7','#8a7aa8'), desk(240,134,100,'#7c3aed'), LETTER(204,98,'ทายาทติดตาม',['ขอบัญชีทรัพย์','ขอใบเสร็จเจ้าหนี้','นัดคุยพร้อมกัน'],'#7c3aed',84,-2,1,11), LAMB(96,122,.72),
  FLOOR('#3b0764',.06), vignette('zb3x')]+person('W',292,'#7c3aed','#e8b896','cry'))
open('/home/claude/work/s818.js','w').write(o)
