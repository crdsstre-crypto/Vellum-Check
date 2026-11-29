import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('frrepair','[ภาพประกอบนิทาน เช้าที่ร้านซ่อมมือถือ โทนฟ้าม่วง] คำร้องกล่าวหา วง 90 วัน',
 [bg('t1','#e0f2fe','#ede9fe','#7a8aa8',wall_tex=False), DOC(226,104,80,40,'คำร้องกล่าวหา',[('ถึงคณะกรรมการฯ','#4338ca')],'#6366f1'), DAYRING(134,100,'90','วัน',.75,'#4338ca',16),
  FLOOR('#312e81',.06), DUST(7,701,'#fff',.5), vignette('t1')]+person('W',318,'#4f46e5','#e8b896','firm'))
o+=P('frorder','[ภาพประกอบนิทาน บ่ายที่ห้องประชุมคณะกรรมการ โทนแดงครีม] คำวินิจฉัย ค้อน ป้ายโทษ',
 [bg('t2','#fee2e2','#fef3c7','#a88a7a'), DOC(250,100,80,42,'คำวินิจฉัย',[('ย้ายกลับสาขาเดิม','#b91c1c')],'#dc2626'), FINESLIP(126,104,'40,000','#b91c1c'),
  FLOOR('#7f1d1d',.07), vignette('t2')]+person('M',60,'#dc2626','#d8a882','sad'))
o+=P('frgift','[ภาพประกอบนิทาน เย็นที่โต๊ะเจ้าของร้าน โทนเขียวชมพู] ซองเงินขีดฆ่า บัตรที่ปรึกษาจดทะเบียน อัลปากา',
 [bg('t3','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(222 98)"><rect x="-20" y="-14" width="40" height="26" rx="2" fill="#fde68a" stroke="#a16207"/><text y="4" font-size="9" font-weight="900" text-anchor="middle" fill="#a16207">฿</text><path d="M-24 -18l48 34M24 -18l-48 34" stroke="#dc2626" stroke-width="3.4"/></g><g transform="translate(290 98)"><rect x="-24" y="-16" width="48" height="32" rx="3" fill="#fff" stroke="#15803d" stroke-width="2"/><text y="-4" font-size="6.5" font-weight="900" text-anchor="middle" fill="#15803d">ที่ปรึกษา</text><text y="8" font-size="6.5" font-weight="900" text-anchor="middle" fill="#15803d">จดทะเบียน</text></g>', ALPACA(96,122,.75),
  FLOOR('#14532d',.06), vignette('t3')]+person('W',292,'#16a34a','#e8b896','think'))
open('/home/claude/work/s701.js','w').write(o)
