import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('shcurtain','[ภาพประกอบนิทาน เช้าที่ร้านผ้าม่าน โทนชมพูครีม] ป้ายขายตึกแถว 2 คูหา',
 [bg('k1','#fce7f3','#fef3c7','#9a7a8a',wall_tex=False), SHOPFRONT(180,80,96,'#db2777','ขายตึกแถว'), '<g transform="translate(140 100)">'+''.join(f'<path d="M{-16+i*8} -24q4 24 0 48" stroke="{["#f9a8d4","#fbcfe8","#f472b6","#fda4af","#f9a8d4"][i]}" stroke-width="7" fill="none"/>' for i in range(5))+'</g>',
  FLOOR('#831843',.06), DUST(7,692,'#fff',.5), vignette('k1')]+person('W',318,'#db2777','#e8b896','think'))
o+=P('shprice','[ภาพประกอบนิทาน บ่ายที่โต๊ะนายหน้า โทนเหลืองแดง] ราคาขาย 4 ล้าน × 3% วงรายรับก่อนหักรายจ่าย',
 [bg('k2','#fef9c3','#fee2e2','#a8987a'), DOC(240,80,90,44,'ราคาขาย 4,000,000',[('× 3.0% = 120,000','#b91c1c')],'#dc2626'), '<g transform="translate(146 104)"><circle r="20" fill="#fff" stroke="#dc2626" stroke-width="4"/><text y="5" font-size="12" font-weight="900" text-anchor="middle" fill="#dc2626">3%</text></g>',
  FLOOR('#7f1d1d',.07), vignette('k2')]+person('M',60,'#dc2626','#d8a882','firm'))
o+=P('shland','[ภาพประกอบนิทาน เย็นที่สำนักงานที่ดิน โทนฟ้าเขียว] โฉนด ตราประทับ ลูกกวาง',
 [bg('k3','#e0f2fe','#dcfce7','#7a9a9a'), desk(240,134,100,'#0369a1'), landtitle(240,94), CALF(98,120,.75),
  FLOOR('#0c4a6e',.06), vignette('k3')]+person('W',292,'#0284c7','#e8b896','relief'))
open('/home/claude/work/s692.js','w').write(o)
