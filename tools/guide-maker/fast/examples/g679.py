import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tlflower','[ภาพประกอบนิทาน เช้าที่ร้านดอกไม้ โทนชมพูเขียว] แจกันดอกไม้ ปฏิทินเลยกำหนด 1.5%',
 [bg('w1','#fce7f3','#dcfce7','#9a7a8a',wall_tex=False), '<g transform="translate(150 108)"><path d="M-10 0h20l-3 20h-14z" fill="#93c5fd"/>'+''.join(f'<circle cx="{-10+i*10}" cy="{-12-(i%2)*6}" r="6" fill="{["#f472b6","#fde047","#fb7185"][i]}"/><path d="M{-10+i*10} {-6-(i%2)*6}v6" stroke="#16a34a" stroke-width="2"/>' for i in range(3))+'</g>', CALGRID(244,90,'3 เดือนเลยกำหนด',None,[1,2,3],'#db2777',66), CHIP(250,128,'1.5%/เดือน','#be185d'),
  FLOOR('#831843',.06), DUST(7,679,'#fff',.5), vignette('w1')]+person('W',318,'#db2777','#e8b896','smile'))
o+=P('tlrelief','[ภาพประกอบนิทาน บ่ายที่สรรพากร โทนฟ้ามิ้นต์] ใบรับรองแพทย์ คำร้องลดเบี้ยปรับ 0.75%',
 [bg('w2','#ccfbf1','#e0f2fe','#6a9a9a'), DOC(150,90,70,36,'ใบรับรองแพทย์',[],'#0d9488'), DOC(244,82,84,40,'ขอลดเบี้ยปรับ',[('ขยายเวลา 0.75%','#0f766e')],'#14b8a6'),
  FLOOR('#134e4a',.07), vignette('w2')]+person('M',60,'#0d9488','#d8a882','wink'))
o+=P('tlearly','[ภาพประกอบนิทาน เย็นที่ร้าน โทนเหลืองม่วง] นาฬิกาทราย 7 วัน ใบประเมินก่อนกำหนด',
 [bg('w3','#fef9c3','#ede9fe','#9a8a7a'), desk(240,134,100,'#7e22ce'), SANDGLASS(250,94,'#7e22ce'), DOC(300,96,52,30,'ประเมินก่อน',[],'#a855f7'), SQUIRREL(96,124,.72,'#d97706'),
  CHIP(160,84,'จ่ายใน 7 วัน','#7e22ce'), FLOOR('#3b0764',.06), vignette('w3')]+person('W',292,'#9333ea','#e8b896','firm'))
open('/home/claude/work/s679.js','w').write(o)
