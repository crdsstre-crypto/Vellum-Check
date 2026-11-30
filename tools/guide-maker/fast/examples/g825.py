import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rslabel','[ภาพประกอบนิทาน ค่ำที่หอพัก โทนม่วงเหลือง] กล่องพัสดุซ้อนกัน ป้ายใหม่แปะทับ',
 [bg('zi1x','#ede9fe','#fef9c3','#8a7aa8',wall_tex=False), '<g transform="translate(214 108)">'+''.join(f'<rect x="{-40+(i%3)*26}" y="{-6-(i//3)*20}" width="24" height="18" rx="2" fill="#e7b98a" stroke="#92400e" stroke-width="1.4"/><rect x="{-36+(i%3)*26}" y="{-3-(i//3)*20}" width="14" height="8" fill="#fff"/><rect x="{-33+(i%3)*26}" y="{-1-(i//3)*20}" width="14" height="8" fill="#fde68a" stroke="#a16207" stroke-width=".6"/>' for i in range(5))+'<text x="0" y="24" font-size="6" font-weight="900" text-anchor="middle" fill="#7c3aed">ชิ้นละ 150</text></g>', SEAL(128,104,'รับของโจร?','#7c3aed',-8,50),
  FLOOR('#3b0764',.07), DUST(7,825,'#fff',.5), vignette('zi1x')]+person('W',318,'#7c3aed','#e8b896','hmm'))
o+=P('rspolice','[ภาพประกอบนิทาน บ่ายที่สำนักงานทนาย โทนฟ้าครีม] บันทึกลำดับเหตุการณ์ แชตผู้ว่าจ้าง',
 [bg('zi2x','#e0f2fe','#fef3c7','#7a8aa8'), CHAT(198,62,[('l','รับกล่องแล้วเปลี่ยนป้าย'),('l','ส่งต่อพรุ่งนี้เช้านะ'),('r','หยุดแล้ว แจ้งตำรวจ')],84,92,'#0369a1'), DOC(128,104,64,36,'ลำดับเหตุการณ์',[('9 กล่อง 3–20 พ.ย.','#0369a1')],'#0284c7'),
  FLOOR('#0c4a6e',.07), vignette('zi2x')]+person('M',60,'#0284c7','#d8a882','star'))
o+=P('rscheck','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวชมพู] เช็กลิสต์งานหลอก นกแก้ว',
 [bg('zi3x','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'งานหลอก',['ค่าจ้างสูงงานง่าย','ของแพงชื่อเรา','ให้เปลี่ยนป้าย','ไม่มีบริษัท'],'#15803d',86,-2,1,11), PARROT(96,116,.75),
  FLOOR('#14532d',.06), vignette('zi3x')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s825.js','w').write(o)
