import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('slcourt','[ภาพประกอบนิทาน เช้าหน้าศาล โทนน้ำเงินเทา] สัญญาไม่มีแสตมป์ถูกปัดตก',
 [bg('m1','#dbeafe','#e2e8f0','#7a8aa8',wall_tex=False), COURTHOUSE(244,100,.8,'#1d4ed8'), '<g transform="translate(146 100) rotate(-10)"><rect x="-22" y="-28" width="44" height="56" fill="#fff" stroke="#64748b"/><rect x="8" y="-24" width="10" height="12" fill="none" stroke="#dc2626" stroke-dasharray="2 2"/><text y="4" font-size="7" font-weight="900" text-anchor="middle" fill="#475569">สัญญาจ้าง</text><path d="M-26 -30l52 60" stroke="#dc2626" stroke-width="3"/></g>',
  FLOOR('#1e3a8a',.06), DUST(7,669,'#fff',.5), vignette('m1')]+person('W',318,'#1d4ed8','#e8b896','cry'))
o+=P('slcounter','[ภาพประกอบนิทาน บ่ายที่สรรพากร โทนเขียวเหลือง] วง 15 วัน วง 90 วัน เงินเพิ่ม 2 เท่า',
 [bg('m2','#ecfccb','#fef9c3','#8a9a6a'), DAYRING(150,94,'15','วัน',.17,'#16a34a',20), DAYRING(250,94,'90','วัน',1,'#ca8a04',20), CHIP(250,128,'เกิน 15 วัน ×2','#a16207'),
  FLOOR('#365314',.07), vignette('m2')]+person('M',60,'#65a30d','#d8a882','star'))
o+=P('slstamp','[ภาพประกอบนิทาน เย็นที่เคาน์เตอร์สรรพากร โทนฟ้าม่วง] ตราสลักหลังบนสัญญา สิงโตน้อย',
 [bg('m3','#e0e7ff','#e0f2fe','#7a7aa8'), desk(240,134,100,'#4338ca'), DOC(240,86,80,40,'สัญญาจ้าง',[('เสียอากรแล้ว','#16a34a')],'#6366f1'), SEAL(286,118,'สลักหลัง','#4338ca',-10,52), ALPACA(96,124,.72),
  FLOOR('#312e81',.06), vignette('m3')]+person('W',292,'#4f46e5','#e8b896','hmm'))
open('/home/claude/work/s669.js','w').write(o)
