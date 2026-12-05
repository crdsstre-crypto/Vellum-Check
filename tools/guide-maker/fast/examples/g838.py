import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('mdchat','[ภาพประกอบนิทาน เช้าที่บ้าน โทนม่วงครีม] แชตฝากเงิน 60,000 เก็บไว้ 1 ปี',
 [bg('zd1x','#ede9fe','#fef3c7','#8a7aa8',wall_tex=False), CHAT(198,62,[('r','ฝาก 60,000 เก็บไว้ 1 ปีนะ'),('r','ห้ามคืนก่อน'),('l','โอเค ครบปีคืนครบ')],84,92,'#7c3aed'), '<g transform="translate(128 108)"><rect x="-20" y="-10" width="40" height="28" rx="4" fill="#fde68a" stroke="#a16207" stroke-width="2"/><rect x="-6" y="-16" width="12" height="6" rx="2" fill="#a16207"/><circle cy="4" r="6" fill="#facc15" stroke="#a16207"/><text y="7" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">฿</text></g>',
  FLOOR('#3b0764',.06), DUST(7,838,'#fff',.5), vignette('zd1x')]+person('W',318,'#7c3aed','#e8b896','wink'))
o+=P('mdcal','[ภาพประกอบนิทาน บ่ายที่ร้านมือถือ โทนฟ้าส้ม] ปฏิทินเดือนที่ 4 จาก 12',
 [bg('ze2x','#e0f2fe','#ffedd5','#7a8aa8'), DAYRING(236,92,'4','/12 เดือน',.5,'#0369a1',13), '<g transform="translate(128 106)"><rect x="-14" y="-24" width="28" height="48" rx="5" fill="#0f172a"/><rect x="-10" y="-19" width="20" height="34" rx="2" fill="#bae6fd"/><rect x="-18" y="-34" width="36" height="10" rx="3" fill="#f97316"/><text y="-26.5" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">รุ่นใหม่!</text></g>',
  FLOOR('#0c4a6e',.07), vignette('ze2x')]+person('M',60,'#0284c7','#d8a882','wink'))
o+=P('mdsafe','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนชมพูเขียว] เช็กลิสต์ฝากเงิน จิงโจ้',
 [bg('zf3x','#fce7f3','#dcfce7','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'ฝากเงินครอบครัว',['โอนผ่านบัญชี','เขียนวันคืน','เงื่อนไขขอคืนก่อน'],'#be185d',84,-2,1,11), KANGAROO(96,116,.6),
  FLOOR('#831843',.06), vignette('zf3x')]+person('W',292,'#db2777','#e8b896','sad'))
open('/home/claude/work/s838.js','w').write(o)
