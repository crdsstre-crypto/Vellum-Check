import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lrread','[ภาพประกอบนิทาน เช้าในห้องพิจารณาศาลแรงงาน โทนฟ้าครีม] บัลลังก์ บันทึกคำเบิกความ หูฟัง',
 [bg('za1','#e0f2fe','#fef3c7','#7a8aa8',wall_tex=False), DOC(214,104,84,44,'บันทึกคำเบิกความ',[('อ่านให้ฟังแล้ว','#0369a1'),('ข้อแก้ไข…','#a16207')],'#0284c7'), '<g transform="translate(128 104)"><path d="M-14 4a14 14 0 0 1 28 0" stroke="#334155" stroke-width="4" fill="none"/><rect x="-18" y="0" width="8" height="14" rx="3" fill="#0284c7"/><rect x="10" y="0" width="8" height="14" rx="3" fill="#0284c7"/>'+''.join(f'<path d="M{24+i*5} {2-i*3}q4 6 0 12" stroke="#7dd3fc" stroke-width="2" fill="none"/>' for i in range(2))+'</g>',
  FLOOR('#0c4a6e',.06), DUST(7,752,'#fff',.5), vignette('za1')]+person('W',318,'#0284c7','#e8b896','think'))
o+=P('lrfix','[ภาพประกอบนิทาน บ่ายที่ศาล โทนชมพูส้ม] บันทึกมีเส้นขีดแก้ ปากกาแดง',
 [bg('za2','#fce7f3','#ffedd5','#a88a8a'), '<g transform="translate(236 104)"><rect x="-32" y="-28" width="64" height="56" rx="3" fill="#fff" stroke="#be185d" stroke-width="2"/><path d="M-26 -16h52M-26 -6h52M-26 4h52M-26 14h40" stroke="#fbcfe8" stroke-width="3"/><path d="M-26 -6h40" stroke="#dc2626" stroke-width="2"/><text x="14" y="-10" font-size="6" font-weight="900" fill="#dc2626">แก้: หัวหน้าสั่ง</text><path d="M26 18l10 -18" stroke="#dc2626" stroke-width="4"/></g>', SEAL(128,104,'ขอแก้ได้','#be185d',-8,52),
  FLOOR('#831843',.07), vignette('za2')]+person('M',60,'#db2777','#d8a882','relief'))
o+=P('lrprint','[ภาพประกอบนิทาน เย็นที่โต๊ะศาล โทนเขียวม่วง] แท่นหมึก ลายนิ้วมือ บีเวอร์',
 [bg('za3','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 112)"><rect x="-34" y="-8" width="26" height="16" rx="3" fill="#1e293b"/><rect x="-31" y="-5" width="20" height="10" rx="2" fill="#6366f1"/><rect x="2" y="-24" width="32" height="40" rx="2" fill="#fff" stroke="#15803d" stroke-width="2"/>'+''.join(f'<ellipse cx="18" cy="-2" rx="{8-i*2}" ry="{10-i*2.4}" fill="none" stroke="#6366f1" stroke-width="1.2"/>' for i in range(4))+'</g>', BEAVER(96,122,.75),
  FLOOR('#14532d',.06), vignette('za3')]+person('W',292,'#16a34a','#e8b896','smile'))
open('/home/claude/work/s752.js','w').write(o)
