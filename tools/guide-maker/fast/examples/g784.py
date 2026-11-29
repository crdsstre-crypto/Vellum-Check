import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rmcontract','[ภาพประกอบนิทาน เช้าในคอนโด โทนม่วงฟ้า] สัญญาเช่าสองชื่อ ห้องเตียงสองเตียง',
 [bg('zm7','#ede9fe','#e0f2fe','#8a7aa8',wall_tex=False), DOC(214,104,84,44,'สัญญาเช่า 14,000/ด.',[('ผู้เช่า 1: เรา','#6d28d9'),('ผู้เช่า 2: รูมเมต','#6d28d9')],'#7c3aed'), '<g transform="translate(128 108)"><rect x="-26" y="-4" width="22" height="14" rx="3" fill="#c4b5fd"/><rect x="4" y="-4" width="22" height="14" rx="3" fill="#ddd6fe"/><rect x="-26" y="-10" width="8" height="6" rx="2" fill="#fff"/><rect x="4" y="-10" width="8" height="6" rx="2" fill="#fff"/><path d="M4 -4l22 14" stroke="#dc2626" stroke-width="2" stroke-dasharray="3 2"/></g>',
  FLOOR('#3b0764',.06), DUST(7,784,'#fff',.5), vignette('zm7')]+person('W',318,'#7c3aed','#e8b896','sleepy'))
o+=P('rmclaim','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเหลืองเขียว] สลิปจ่ายเต็ม แชตทวงส่วนครึ่ง',
 [bg('zm8','#fef9c3','#dcfce7','#9a9a7a'), CHAT(198,62,[('r','เราจ่ายเต็ม 14,000 แล้ว'),('r','ขอส่วนคุณ 7,000 ใน 7 วัน'),('l','…')],86,92,'#713f12'), '<g transform="translate(128 104)"><rect x="-16" y="-22" width="32" height="44" rx="4" fill="#0f172a"/><rect x="-12" y="-17" width="24" height="32" rx="2" fill="#bbf7d0"/><text y="-4" font-size="5" font-weight="900" text-anchor="middle" fill="#15803d">โอนสำเร็จ</text><text y="6" font-size="6.5" font-weight="900" text-anchor="middle" fill="#15803d">14,000</text></g>',
  FLOOR('#713f12',.07), vignette('zm8')]+person('M',60,'#ca8a04','#d8a882','firm'))
o+=P('rmplan','[ภาพประกอบนิทาน เย็นในห้อง โทนชมพูฟ้า] ข้อตกลงรูมเมต หนูแฮมสเตอร์',
 [bg('zm9','#fce7f3','#e0f2fe','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'ข้อตกลงรูมเมต',['ค่าเช่าคนละครึ่ง','ค่าไฟตามจริง','ย้ายออกแจ้ง 30 วัน','เงินประกันใครถือ'],'#be185d',86,-2,1,11), HAMSTER(96,124,.78),
  FLOOR('#831843',.06), vignette('zm9')]+person('W',292,'#db2777','#e8b896','think'))
open('/home/claude/work/s784.js','w').write(o)
