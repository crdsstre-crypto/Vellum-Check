import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lsnotice','[ภาพประกอบนิทาน เช้าหน้าบ้านกำนัน โทนเหลืองเขียว] บอร์ดประกาศเขตสำรวจพร้อมแผนที่',
 [bg('zc1','#fef9c3','#dcfce7','#9a9a7a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-34" y="-30" width="68" height="52" rx="3" fill="#a16207" stroke="#78350f" stroke-width="2"/><rect x="-30" y="-26" width="28" height="36" fill="#fff"/><text x="-16" y="-16" font-size="5" font-weight="900" text-anchor="middle" fill="#78350f">ประกาศ</text><path d="M-26 -8h20M-26 -2h20M-26 4h14" stroke="#e7e5e4" stroke-width="2"/><rect x="2" y="-26" width="28" height="36" fill="#dcfce7"/><path d="M6 -20l8 6 8 -4 4 10 -6 10 -12 2z" fill="#bbf7d0" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="3 2"/><path d="M-20 22v14M20 22v14" stroke="#78350f" stroke-width="4"/></g>', SEAL(128,104,'เขตสำรวจ','#16a34a',-8,50),
  FLOOR('#14532d',.06), DUST(7,754,'#fff',.5), vignette('zc1')]+person('W',318,'#16a34a','#e8b896','shock'))
o+=P('lspoint','[ภาพประกอบนิทาน บ่ายที่แนวรั้ว โทนส้มฟ้า] หลักเขต เจ้าหน้าที่ถือแผนที่ กล้องรังวัด',
 [bg('zc2','#ffedd5','#e0f2fe','#a8988a'), '<g transform="translate(236 110)"><path d="M-40 12h80" stroke="#78350f" stroke-width="3" stroke-dasharray="6 4"/><rect x="-6" y="-16" width="12" height="28" fill="#f8fafc" stroke="#dc2626" stroke-width="2"/><rect x="-6" y="-16" width="12" height="7" fill="#dc2626"/><path d="M24 12l6 -30M36 12l-6 -30M30 12v-30" stroke="#64748b" stroke-width="2.4"/><rect x="22" y="-26" width="16" height="10" rx="2" fill="#facc15" stroke="#a16207"/></g>', DAYRING(128,104,'ชี้','เขต',.5,'#ea580c',16),
  FLOOR('#7c2d12',.07), vignette('zc2')]+person('M',60,'#ea580c','#d8a882','think'))
o+=P('lsprep','[ภาพประกอบนิทาน เย็นที่บ้าน โทนชมพูเขียว] แฟ้มใบเสียภาษี ภาพถ่ายรั้ว เป็ด',
 [bg('zc3','#fce7f3','#dcfce7','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(206,98,'วันชี้เขต',['ใบเสียภาษี','ภาพรั้ว','เพื่อนบ้าน','สำเนาบัตร'],'#be185d',80,-2,1,11), DUCK(96,122,.8),
  FLOOR('#831843',.06), vignette('zc3')]+person('W',292,'#db2777','#e8b896','wink'))
open('/home/claude/work/s754.js','w').write(o)
