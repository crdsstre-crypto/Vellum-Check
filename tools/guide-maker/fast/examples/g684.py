import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tscafe','[ภาพประกอบนิทาน เช้าที่ร้านกาแฟ โทนน้ำตาลครีม] ตาชั่งค่าปรับแทนกุญแจมือ',
 [bg('c1','#fef3c7','#ffedd5','#9a8a6a',wall_tex=False), JSCALE(240,98,4,'#92400e','ค่าปรับ','จำคุก'), '<g transform="translate(146 104)"><rect x="-12" y="-14" width="24" height="28" rx="3" fill="#fde68a" stroke="#92400e"/><path d="M12 -6q10 0 10 8t-10 8" stroke="#92400e" stroke-width="3" fill="none"/></g>',
  FLOOR('#78350f',.06), DUST(7,684,'#fff',.5), vignette('c1')]+person('W',318,'#92400e','#e8b896','smile'))
o+=P('tsagree','[ภาพประกอบนิทาน บ่ายที่สรรพากร โทนเขียวเหลือง] หนังสือยินยอมชำระเงินเพิ่ม ปากกาเซ็น',
 [bg('c2','#ecfccb','#fef9c3','#8a9a6a'), DOC(240,82,86,42,'ยินยอมชำระเงินเพิ่ม',[('ตามกฎกระทรวง','#4d7c0f')],'#65a30d'), '<g transform="translate(146 106) rotate(-30)"><rect x="-3" y="-20" width="6" height="34" rx="2" fill="#1e293b"/><path d="M-3 14l3 6 3 -6z" fill="#facc15"/></g>',
  FLOOR('#365314',.07), vignette('c2')]+person('M',60,'#65a30d','#d8a882','shock'))
o+=P('tsabroad','[ภาพประกอบนิทาน เย็นที่สนามบิน โทนฟ้าชมพู] กระเป๋าเดินทาง ปฏิทินเลื่อนกำหนด เมียร์แคท',
 [bg('c3','#e0f2fe','#fce7f3','#7a9aa8'), desk(240,134,100,'#0284c7'), SUITCASE(226,100,.8,'#ec4899'), CALGRID(284,88,'ขยายเวลา',{20:'#16a34a'},None,'#0284c7',56), RABBIT(96,124,.72),
  FLOOR('#0c4a6e',.06), vignette('c3')]+person('W',292,'#0284c7','#e8b896','sleepy'))
open('/home/claude/work/s684.js','w').write(o)
