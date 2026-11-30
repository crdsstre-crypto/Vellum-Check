import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('scdeal','[ภาพประกอบนิทาน เช้าที่ลานบ้าน โทนฟ้าครีม] สัญญาซื้อขายรถ ส่งกุญแจ',
 [bg('zk1x','#e0f2fe','#fef3c7','#7a8aa8',wall_tex=False), DOC(214,104,84,44,'สัญญาซื้อขายรถ',[('1 ก.ย. 180,000','#0369a1'),('ส่งมอบรถแล้ว','#15803d')],'#0284c7'), '<g transform="translate(128 108)"><rect x="-26" y="-6" width="52" height="16" rx="6" fill="#ef4444"/><path d="M-16 -6l6 -10h20l6 10" fill="#fca5a5"/><circle cx="-14" cy="12" r="5" fill="#1f2937"/><circle cx="14" cy="12" r="5" fill="#1f2937"/><g transform="translate(24 -24)"><circle r="5" fill="none" stroke="#a16207" stroke-width="2.4"/><path d="M5 0h10M12 0v4" stroke="#a16207" stroke-width="2.4"/></g></g>',
  FLOOR('#0c4a6e',.06), DUST(7,801,'#fff',.5), vignette('zk1x')]+person('W',318,'#0284c7','#e8b896','star'))
o+=P('scticket','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนแดงเหลือง] ใบสั่งฝ่าไฟแดงสองใบ เทียบวันส่งมอบ',
 [bg('zk2x','#fee2e2','#fef9c3','#a88a7a'), '<g transform="translate(236 104)">'+''.join(f'<rect x="{-38+i*24}" y="{-24+i*4}" width="34" height="40" rx="2" fill="#fff" stroke="#dc2626" stroke-width="2"/><rect x="{-38+i*24}" y="{-24+i*4}" width="34" height="9" fill="#dc2626"/><text x="{-21+i*24}" y="{-17+i*4}" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">ใบสั่ง</text><text x="{-21+i*24}" y="{0+i*4}" font-size="5" font-weight="900" text-anchor="middle" fill="#7f1d1d">{t}</text>' for i,t in enumerate(['12 พ.ย.','20 พ.ย.']))+'<text y="34" font-size="5.5" font-weight="900" text-anchor="middle" fill="#15803d">ส่งมอบรถ 1 ก.ย.</text></g>', SEAL(128,104,'หลังส่งมอบ','#dc2626',-8,52),
  FLOOR('#7f1d1d',.07), vignette('zk2x')]+person('M',60,'#dc2626','#d8a882','think'))
o+=P('scnext','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวม่วง] เช็กลิสต์ขายรถ เต่าทอง',
 [bg('zk3x','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ขายรถครั้งหน้า',['โอนที่ขนส่งพร้อมกัน','สัญญาลงวันเวลา','รูปไมล์และสภาพ'],'#15803d',84,-2,1,11), LADYBUG(96,120,.85),
  FLOOR('#14532d',.06), vignette('zk3x')]+person('W',292,'#16a34a','#e8b896','smile'))
open('/home/claude/work/s801.js','w').write(o)
