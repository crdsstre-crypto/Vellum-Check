import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tpexchange','[ภาพประกอบนิทาน เช้าที่ร้านเครื่องมือช่าง โทนฟ้าเหลือง] ซุ้มแลกเงินชั่วคราว ปฏิทิน 2 เดือน',
 [bg('n1','#e0f2fe','#fef9c3','#7a8aa8',wall_tex=False), FXBOARD(228,110,'#0284c7'), '<g transform="translate(146 100)"><rect x="-22" y="-20" width="44" height="40" rx="3" fill="#fff" stroke="#0284c7" stroke-width="2"/><rect x="-22" y="-20" width="44" height="10" rx="3" fill="#0284c7"/><text y="-12" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fff">ชั่วคราว</text><text y="10" font-size="12" font-weight="900" text-anchor="middle" fill="#0284c7">2ด.</text></g>',
  FLOOR('#0c4a6e',.06), DUST(7,695,'#fff',.5), vignette('n1')]+person('W',318,'#0284c7','#e8b896','shock'))
o+=P('tplending','[ภาพประกอบนิทาน บ่ายที่ร้านปล่อยกู้เปิดใหม่ โทนม่วงเหลือง] คำขอจดทะเบียน วง 30 วัน',
 [bg('n2','#ede9fe','#fef9c3','#8a7aa8'), DOC(240,80,86,42,'คำขอจดทะเบียน SBT',[('ยื่นที่สำนักงานใหญ่','#6d28d9')],'#7c3aed'), DAYRING(146,102,'30','วัน',.75,'#7c3aed',18),
  FLOOR('#3b0764',.07), vignette('n2')]+person('M',60,'#7c3aed','#d8a882','cry'))
o+=P('tppenalty','[ภาพประกอบนิทาน เย็นที่โต๊ะเจ้าของร้าน โทนแดงพีช] ใบปรับ 5,000 นาฬิกาแขวน ลูกกวาง',
 [bg('n3','#fee2e2','#ffedd5','#a88a7a'), desk(240,134,100,'#b91c1c'), FINESLIP(240,94,'5,000','#b91c1c'), wallclock(300,70,12), PIGLET(98,122,.75),
  FLOOR('#7f1d1d',.06), vignette('n3')]+person('W',292,'#dc2626','#e8b896','relief'))
open('/home/claude/work/s695.js','w').write(o)
