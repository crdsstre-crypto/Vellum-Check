import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sscouple','[ภาพประกอบนิทาน เช้าที่บ้าน โทนชมพูครีม] บ้านกับเงินฝากถูกแบ่งครึ่ง เส้นประกลาง',
 [bg('zl7','#fce7f3','#fef3c7','#a88a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-40" y="-26" width="80" height="52" rx="4" fill="#fff" stroke="#be185d" stroke-width="2"/><path d="M0 -26v52" stroke="#be185d" stroke-width="2" stroke-dasharray="4 3"/><text x="-20" y="-12" font-size="6" font-weight="900" text-anchor="middle" fill="#be185d">ภรรยา</text><text x="-20" y="4" font-size="8" font-weight="900" text-anchor="middle" fill="#be185d">2 ล้าน</text><text x="20" y="-12" font-size="6" font-weight="900" text-anchor="middle" fill="#7c2d12">มรดก</text><text x="20" y="4" font-size="8" font-weight="900" text-anchor="middle" fill="#7c2d12">2 ล้าน</text><text y="20" font-size="5.5" font-weight="900" text-anchor="middle" fill="#475569">สินสมรส 4 ล้าน</text></g>', DAYRING(128,104,'1/2','ก่อน',.5,'#be185d',14),
  FLOOR('#831843',.06), DUST(7,783,'#fff',.5), vignette('zl7')]+person('W',318,'#db2777','#e8b896','shock'))
o+=P('ssestate','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าเหลือง] ผังทายาทลำดับ ลูกสองคน คู่สมรส',
 [bg('zl8','#e0f2fe','#fef9c3','#7a8aa8'), '<g transform="translate(236 104)"><rect x="-14" y="-30" width="28" height="12" rx="3" fill="#0284c7"/><text y="-22" font-size="5.5" font-weight="900" text-anchor="middle" fill="#fff">มรดก 2 ล้าน</text><path d="M0 -18v8M-28 -10h56M-28 -10v8M0 -10v8M28 -10v8" stroke="#0369a1" stroke-width="2"/>'+''.join(f'<rect x="{x-14}" y="-2" width="28" height="14" rx="3" fill="{c}"/><text x="{x}" y="7" font-size="5.5" font-weight="900" text-anchor="middle" fill="#fff">{t}</text>' for x,c,t in [(-28,'#db2777','ภรรยา'),(0,'#16a34a','ลูก 1'),(28,'#16a34a','ลูก 2')])+'</g>', SEAL(128,104,'ตามลำดับ','#0369a1',-8,50),
  FLOOR('#0c4a6e',.07), vignette('zl8')]+person('M',60,'#0284c7','#d8a882','sad'))
o+=P('sstable','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวส้ม] ตารางแยกสินส่วนตัว สินสมรส กระต่าย',
 [bg('zl9','#dcfce7','#ffedd5','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ตารางทรัพย์',['บ้าน 2560 = สินสมรส','เงินฝาก = สินสมรส','ที่ดินก่อนแต่ง = สินส่วนตัว'],'#15803d',88,-2,1,11), RABBIT(96,122,.72),
  FLOOR('#14532d',.06), vignette('zl9')]+person('W',292,'#16a34a','#e8b896','smile'))
open('/home/claude/work/s783.js','w').write(o)
