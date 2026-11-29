import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('smdessert','[ภาพประกอบนิทาน เช้าที่ร้านขนมไทย โทนเขียวชมพู] บันได 20 → 10 → <10',
 [bg('y1','#dcfce7','#fce7f3','#8a9a8a',wall_tex=False), '<g transform="translate(216 124)">'+''.join(f'<rect x="{-42+i*30}" y="{-30+i*12}" width="28" height="{30-i*12+12}" fill="{["#86efac","#fde68a","#fda4af"][i]}" stroke="#334155"/><text x="{-28+i*30}" y="{-20+i*12}" font-size="7" font-weight="900" text-anchor="middle" fill="#334155">{["20+","10+","<10"][i]}</text>' for i in range(3))+'</g>',
  FLOOR('#14532d',.06), DUST(7,706,'#fff',.5), vignette('y1')]+person('W',318,'#16a34a','#e8b896','shock'))
o+=P('smcontrib','[ภาพประกอบนิทาน บ่ายที่สำนักงาน โทนฟ้าส้ม] กล่องเงินสมทบ 4 กรณี + บุตร/ชราภาพ',
 [bg('y2','#e0f2fe','#ffedd5','#7a8aa8'), '<g transform="translate(236 98)">'+''.join(f'<rect x="{-46+(i%3)*32}" y="{-22+(i//3)*24}" width="28" height="20" rx="3" fill="{"#bfdbfe" if i<4 else "#fde68a"}" stroke="#1d4ed8"/><text x="{-32+(i%3)*32}" y="{-9+(i//3)*24}" font-size="6" font-weight="900" text-anchor="middle" fill="#1e3a8a">{["ป่วย","ทุพพล","ตาย","คลอด","บุตร","ชรา"][i]}</text>' for i in range(6))+'</g>',
  FLOOR('#0c4a6e',.07), vignette('y2')]+person('M',60,'#0284c7','#d8a882','firm'))
o+=P('smcheck','[ภาพประกอบนิทาน เย็นที่ร้าน โทนเหลืองม่วง] บันทึกจำนวนลูกจ้างรายเดือน ลูกแมวน้ำ',
 [bg('y3','#fef9c3','#ede9fe','#9a9a8a'), desk(240,134,100,'#a16207'), DOC(200,100,76,40,'จำนวนลูกจ้าง',[('ม.ค. 3 · มิ.ย. 6','#a16207')],'#ca8a04'), KITTEN(98,122,.75),
  FLOOR('#713f12',.06), vignette('y3')]+person('W',292,'#ca8a04','#e8b896','star'))
open('/home/claude/work/s706.js','w').write(o)
