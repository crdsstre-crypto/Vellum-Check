import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('crdeed','[ภาพประกอบนิทาน เช้าที่สำนักงานที่ดิน โทนเขียวครีม] โฉนดพร้อมสารบัญจดแจ้ง แว่นขยาย',
 [bg('zm1','#dcfce7','#fef3c7','#8a9a7a',wall_tex=False), DOC(214,104,84,46,'สารบัญโฉนด',[('อยู่ใต้ พ.ร.บ.','#15803d'),('อาคารชุด','#15803d')],'#16a34a'), '<g transform="translate(130 106)"><circle r="14" fill="#e0f2fe" stroke="#334155" stroke-width="3" opacity=".9"/><path d="M10 10l12 12" stroke="#334155" stroke-width="5" stroke-linecap="round"/></g>',
  FLOOR('#14532d',.06), DUST(7,744,'#fff',.5), vignette('zm1')]+person('W',318,'#16a34a','#e8b896','star'))
o+=P('crlock','[ภาพประกอบนิทาน บ่ายหน้าตึกคอนโด โทนฟ้าม่วง] ตึกคอนโด ที่ดินมีกุญแจล็อก',
 [bg('zm2','#e0f2fe','#ede9fe','#7a8aa8'), CONDOTOWER(236,108,'#4f46e5','#a78bfa'), '<g transform="translate(130 108)"><rect x="-16" y="-6" width="32" height="24" rx="4" fill="#facc15" stroke="#a16207" stroke-width="2"/><path d="M-9 -6v-8a9 9 0 0 1 18 0v8" stroke="#a16207" stroke-width="4" fill="none"/><circle cy="6" r="3" fill="#a16207"/></g>',
  FLOOR('#312e81',.07), vignette('zm2')]+person('M',60,'#4f46e5','#d8a882','laugh'))
o+=P('crappeal','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนชมพูส้ม] หนังสืออุทธรณ์ วง 30 วัน เต่า',
 [bg('zm3','#fce7f3','#ffedd5','#a88a8a'), desk(240,134,100,'#be185d'), DOC(198,104,64,40,'อุทธรณ์',[('ถึงรัฐมนตรี','#be185d')],'#db2777'), DAYRING(252,108,'30','วัน',.5,'#be185d',18), TURTLE(96,124,.75),
  FLOOR('#831843',.06), vignette('zm3')]+person('W',292,'#db2777','#e8b896','think'))
open('/home/claude/work/s744.js','w').write(o)
