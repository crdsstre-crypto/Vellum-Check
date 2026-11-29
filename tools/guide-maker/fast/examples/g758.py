import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('eicourt','[ภาพประกอบนิทาน เช้าที่ศาล โทนครีมฟ้า] คำสั่งตั้งผู้จัดการมรดก ปฏิทินวงวันฟังคำสั่ง',
 [bg('zg1','#fef3c7','#e0f2fe','#a8987a',wall_tex=False), DOC(214,104,84,44,'คำสั่งศาล',[('ตั้งผู้จัดการมรดก','#a16207'),('อ่าน 1 ส.ค.','#0369a1')],'#ca8a04'), DAYRING(128,104,'1','เดือน',.5,'#0369a1',18),
  FLOOR('#78350f',.06), DUST(7,758,'#fff',.5), vignette('zg1')]+person('W',318,'#ca8a04','#e8b896','think'))
o+=P('eiwitness','[ภาพประกอบนิทาน บ่ายในบ้านพ่อ โทนเขียวมิ้นต์] บัญชีทรัพย์มรดกพร้อมช่องพยานสองคน',
 [bg('zg2','#dcfce7','#ccfbf1','#7a9a8a'), LETTER(196,66,'บัญชีทรัพย์มรดก',['เงินฝาก 2 บัญชี','ที่ดิน 1 แปลง','รถกระบะ 1 คัน','พยาน 1 ____','พยาน 2 ____'],'#0f766e',100,2,1,11), '<g transform="translate(126 106)">'+''.join(f'<circle cx="{-10+i*20}" cy="-12" r="6" fill="#e8b896"/><path d="M{-18+i*20} 12q0 -18 8 -18t8 18z" fill="{c}"/>' for i,c in enumerate(['#0f766e','#db2777']))+'</g>',
  FLOOR('#134e4a',.07), vignette('zg2')]+person('M',60,'#0f766e','#d8a882','smile'))
o+=P('eiremove','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนชมพูส้ม] คำร้องขอถอนผู้จัดการมรดก สลอธ',
 [bg('zg3','#fce7f3','#ffedd5','#a88a8a'), desk(240,134,100,'#be185d'), DOC(204,104,76,40,'คำร้องขอถอน',[('ไม่ทำบัญชี 3 เดือน','#be185d')],'#db2777'), SLOTH(96,118,.72),
  FLOOR('#831843',.06), vignette('zg3')]+person('W',292,'#db2777','#e8b896','laugh'))
open('/home/claude/work/s758.js','w').write(o)
