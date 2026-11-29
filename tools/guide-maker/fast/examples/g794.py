import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lecctv','[ภาพประกอบนิทาน บ่ายหน้าห้อง 204 โทนม่วงเทา] กล้องหน้าห้อง กุญแจสำรอง ประตูแง้ม',
 [bg('zh7','#ede9fe','#e2e8f0','#8a7a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-22" y="-34" width="44" height="64" rx="2" fill="#a16207" stroke="#78350f" stroke-width="2"/><path d="M22 -34l10 6v58l-10 -6z" fill="#78350f"/><rect x="-8" y="-28" width="16" height="8" rx="2" fill="#fde68a"/><text y="-22" font-size="6" font-weight="900" text-anchor="middle" fill="#78350f">204</text><g transform="translate(-36 -30)"><rect x="-8" y="-4" width="16" height="8" rx="3" fill="#334155"/><circle cx="-4" r="2.4" fill="#0ea5e9"/><circle cx="8" cy="-4" r="2" fill="#dc2626"/></g></g>', '<g transform="translate(128 106)"><circle r="6" fill="none" stroke="#a16207" stroke-width="3"/><path d="M6 0h18M18 0v5M22 0v5" stroke="#a16207" stroke-width="3"/><text x="8" y="16" font-size="6" font-weight="900" text-anchor="middle" fill="#7c2d12">กุญแจสำรอง</text></g>',
  FLOOR('#3b0764',.06), DUST(7,794,'#fff',.5), vignette('zh7')]+person('W',318,'#7c3aed','#e8b896','shock'))
o+=P('leletter','[ภาพประกอบนิทาน เย็นในห้อง โทนฟ้าเหลือง] หนังสือแจ้งให้บอกล่วงหน้า 24 ชม.',
 [bg('zh8','#e0f2fe','#fef9c3','#7a8aa8'), DOC(236,104,84,44,'ถึงเจ้าของหอ',[('แจ้งก่อน 24 ชม.','#0369a1'),('เว้นเหตุฉุกเฉิน','#15803d')],'#0284c7'), DAYRING(128,104,'24','ชม.',.5,'#0369a1',18),
  FLOOR('#0c4a6e',.07), vignette('zh8')]+person('M',60,'#0284c7','#d8a882','firm'))
o+=P('leagree','[ภาพประกอบนิทาน เช้าวันใหม่ โทนชมพูเขียว] ข้อตกลงกุญแจสำรอง ลูกแมว',
 [bg('zh9','#fce7f3','#dcfce7','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'ข้อตกลงเข้าห้อง',['แจ้งกี่ชั่วโมง','ฉุกเฉินคืออะไร','ใครถือกุญแจ','บันทึกทุกครั้ง'],'#be185d',86,-2,1,11), KITTEN(96,124,.75),
  FLOOR('#831843',.06), vignette('zh9')]+person('W',292,'#db2777','#e8b896','cry'))
open('/home/claude/work/s794.js','w').write(o)
