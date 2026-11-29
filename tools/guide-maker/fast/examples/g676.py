import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wgschool','[ภาพประกอบนิทาน เช้าหน้าโรงเรียนรัฐ โทนฟ้าเขียว] ลังเครื่องเขียน หนังสือรับรอง 1%',
 [bg('t1','#e0f2fe','#dcfce7','#7a9aa8',wall_tex=False), COURTHOUSE(244,98,.75,'#0369a1'), TAXCERT(146,100,'#0369a1','หนังสือรับรอง','หัก 1%','1%'),
  FLOOR('#0c4a6e',.06), DUST(7,676,'#fff',.5), vignette('t1')]+person('W',318,'#0284c7','#e8b896','hmm'))
o+=P('wgland','[ภาพประกอบนิทาน บ่ายที่สำนักงานที่ดิน โทนเขียวน้ำตาล] โฉนด ที่ดินเปล่า ใบเสร็จภาษี',
 [bg('t2','#ecfccb','#fef3c7','#8a9a6a'), PLOTS(240,104,96,58,2,'#65a30d'), DOC(146,96,70,36,'ใบเสร็จภาษี',[('หัก 1% ตอนโอน','#4d7c0f')],'#65a30d'),
  FLOOR('#365314',.07), vignette('t2')]+person('M',60,'#65a30d','#d8a882','relief'))
o+=P('wgdesk','[ภาพประกอบนิทาน เย็นที่ห้องบัญชี โทนส้มม่วง] ปฏิทินมกราคม สมุดรายได้เต็มจำนวน ม้าลาย',
 [bg('t3','#ffedd5','#f3e8ff','#9a8a7a'), desk(240,134,100,'#c2410c'), CALGRID(250,90,'มกราคม',{31:'#dc2626'},None,'#c2410c',62), CAPY(96,124,.72),
  CHIP(160,84,'ลงรายได้เต็ม','#c2410c'), FLOOR('#7c2d12',.06), vignette('t3')]+person('W',292,'#ea580c','#e8b896','wink'))
open('/home/claude/work/s676.js','w').write(o)
