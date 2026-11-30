import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rrdm','[ภาพประกอบนิทาน ค่ำที่ห้อง โทนม่วงเทา] แชตเพจทีมทนายทักมาเอง ขอค่าเปิดเรื่อง',
 [bg('zo1x','#ede9fe','#e2e8f0','#8a7aa8',wall_tex=False), CHAT(198,62,[('l','ทีมทนายตามเงินคืน 100%'),('l','ค่าเปิดเรื่อง 15,000'),('r','ขอแจ้งความเองครับ')],84,92,'#7c3aed'), '<g transform="translate(128 106)"><path d="M0 -26v30q0 12 -12 12q-10 0 -10 -10" stroke="#64748b" stroke-width="3.4" fill="none"/><path d="M-22 6l-4 -6M-22 6l6 -2" stroke="#64748b" stroke-width="3"/><rect x="-12" y="-36" width="24" height="10" rx="3" fill="#a855f7"/><text y="-29" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">เงินคืน</text></g>',
  FLOOR('#3b0764',.06), DUST(7,805,'#fff',.5), vignette('zo1x')]+person('W',318,'#7c3aed','#e8b896','star'))
o+=P('rrbank','[ภาพประกอบนิทาน บ่ายที่ธนาคาร โทนเขียวเหลือง] สลิปโอนค่าธรรมเนียม แจ้งธนาคาร',
 [bg('zo2x','#dcfce7','#fef9c3','#8a9a7a'), DOC(236,104,84,44,'แจ้งธนาคาร',[('โอน 15,000 เข้าบัญชีบุคคล','#b91c1c'),('ขอระงับ+แจ้งความ','#15803d')],'#16a34a'), SEAL(128,104,'แสดงตนเป็นคนอื่น','#b91c1c',-8,64),
  FLOOR('#14532d',.07), vignette('zo2x')]+person('M',60,'#16a34a','#d8a882','smile'))
o+=P('rrhelp','[ภาพประกอบนิทาน เย็นที่บ้าน โทนชมพูฟ้า] การ์ดเตือนเพื่อน นกฟลามิงโก',
 [bg('zo3x','#fce7f3','#e0f2fe','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'เตือนเพื่อน',['อย่าจ่ายค่าตามเงิน','แจ้งตำรวจโดยตรง','ห้ามให้ OTP'],'#be185d',82,-2,1,11), FLAMINGO(96,116,.7),
  FLOOR('#831843',.06), vignette('zo3x')]+person('W',292,'#db2777','#e8b896','sad'))
open('/home/claude/work/s805.js','w').write(o)
