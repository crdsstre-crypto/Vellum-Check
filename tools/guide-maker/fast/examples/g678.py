import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tnboat','[ภาพประกอบนิทาน เช้าที่ร้านก๋วยเตี๋ยวเรือ โทนฟ้าน้ำตาล] ชามก๋วยเตี๋ยว สมุดจดยอดขาย',
 [bg('v1','#e0f2fe','#fef3c7','#7a9aa8',wall_tex=False), ''.join(f'<g transform="translate({206+i*26} 104)"><path d="M-11 0h22q-2 12 -11 12t-11 -12z" fill="#fff" stroke="#1d4ed8" stroke-width="1.6"/><path d="M-8 -2q8 -4 16 0" stroke="#a16207" stroke-width="2" fill="none"/></g>' for i in range(3)), DOC(146,92,70,36,'ยอดขายรายวัน',[],'#0284c7'),
  FLOOR('#0c4a6e',.06), DUST(7,678,'#fff',.5), vignette('v1')]+person('W',318,'#0284c7','#e8b896','cry'))
o+=P('tnabsent','[ภาพประกอบนิทาน บ่ายในสำนักงาน โทนม่วงส้ม] หมายเรียกผู้ไม่ยื่น ปฏิทินวันนัด',
 [bg('v2','#f3e8ff','#ffedd5','#9a7a8a'), SUMMONS(240,100,'#7e22ce','หมายเรียก','ไม่ยื่นรายการ'), CALGRID(140,90,'วันนัด',{12:'#dc2626'},None,'#7e22ce',62),
  FLOOR('#3b0764',.07), vignette('v2')]+person('M',60,'#7e22ce','#d8a882','hmm'))
o+=P('tnfine','[ภาพประกอบนิทาน เย็นที่โต๊ะบัญชี โทนแดงครีม] ภาษี 20,000 + เบี้ยปรับ ×2 ลูกหมา',
 [bg('v3','#fee2e2','#fef3c7','#a87a7a'), desk(240,134,100,'#b91c1c'), FINESLIP(246,92,'×2','#b91c1c'), KITTEN(96,124,.72),
  CHIP(160,84,'20,000+40,000','#b91c1c'), FLOOR('#7f1d1d',.06), vignette('v3')]+person('W',292,'#dc2626','#e8b896','sleepy'))
open('/home/claude/work/s678.js','w').write(o)
