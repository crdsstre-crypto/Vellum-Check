import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ldhouse','[ภาพประกอบนิทาน เช้าหน้าทาวน์เฮาส์ โทนเทาฟ้า] พวงหรีด สัญญาเช่า 3 ปี',
 [bg('zc4','#e2e8f0','#e0f2fe','#7a8a9a',wall_tex=False), DOC(214,104,82,44,'สัญญาเช่า 3 ปี',[('ถึง พ.ค. 2571','#0369a1'),('ยังมีผล','#15803d')],'#0284c7'), '<g transform="translate(128 104)"><circle r="18" fill="none" stroke="#16a34a" stroke-width="8"/>'+''.join(f'<circle cx="{18*__import__("math").cos(a/57.3):.1f}" cy="{18*__import__("math").sin(a/57.3):.1f}" r="4" fill="#fff" stroke="#e2e8f0"/>' for a in range(0,360,45))+'<rect x="-10" y="-4" width="20" height="10" rx="2" fill="#fff"/></g>',
  FLOOR('#334155',.06), DUST(7,774,'#fff',.5), vignette('zc4')]+person('W',318,'#0284c7','#e8b896','think'))
o+=P('ldrentpay','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเหลืองเขียว] สองข้อความขอบัญชีต่างกัน ซองค่าเช่ารอ',
 [bg('zc5','#fef9c3','#dcfce7','#9a9a7a'), CHAT(198,62,[('l','ลูกชาย: ย้ายออกเดือนหน้า'),('l','ลูกสาว: โอนเข้าบัญชีฉัน'),('r','ขอบัญชีเดียวเป็นหนังสือ')],86,92,'#713f12'), '<g transform="translate(128 106)"><rect x="-20" y="-12" width="40" height="26" rx="2" fill="#fde68a" stroke="#a16207"/><path d="M-20 -12l20 14 20 -14" stroke="#a16207" fill="none"/><text y="10" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">8,500</text></g>',
  FLOOR('#713f12',.07), vignette('zc5')]+person('M',60,'#ca8a04','#d8a882','relief'))
o+=P('ldfile','[ภาพประกอบนิทาน เย็นในบ้านเช่า โทนม่วงฟ้า] แฟ้มสัญญาและสลิป ลูกหมา',
 [bg('zc6','#ede9fe','#e0f2fe','#8a7aa8'), desk(240,134,100,'#7c3aed'), LETTER(204,98,'แฟ้มผู้เช่า',['สัญญาเช่า','สลิปทุกเดือน','ข้อความทายาท','คำสั่งผู้จัดการมรดก'],'#7c3aed',84,-2,1,11), PUPPY(96,122,.75),
  FLOOR('#3b0764',.06), vignette('zc6')]+person('W',292,'#7c3aed','#e8b896','cry'))
open('/home/claude/work/s774.js','w').write(o)
