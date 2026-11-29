import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bhmove','[ภาพประกอบนิทาน เช้าหน้าบ้านน้า โทนเขียวครีม] บ้านไม้ กุญแจส่งมอบ',
 [bg('ll1','#dcfce7','#fef3c7','#8a9a7a',wall_tex=False), '<g transform="translate(214 112)"><path d="M-32 -6l32 -26 32 26z" fill="#f87171" stroke="#b91c1c" stroke-width="2"/><rect x="-26" y="-6" width="52" height="34" fill="#fef3c7" stroke="#92400e" stroke-width="2"/><rect x="-6" y="8" width="12" height="20" fill="#b45309"/><rect x="-20" y="2" width="10" height="9" fill="#bfdbfe"/><rect x="10" y="2" width="10" height="9" fill="#bfdbfe"/></g>', '<g transform="translate(130 104)"><circle r="7" fill="none" stroke="#ca8a04" stroke-width="3.4"/><path d="M7 0h18M19 0v6M24 0v5" stroke="#ca8a04" stroke-width="3.4"/></g>',
  FLOOR('#14532d',.06), DUST(7,719,'#fff',.5), vignette('ll1')]+person('W',318,'#16a34a','#e8b896','cry'))
o+=P('bhrepair','[ภาพประกอบนิทาน บ่ายที่หลังบ้าน โทนฟ้าส้ม] ปั๊มน้ำมีหยดน้ำ ประแจ หลังคารั่ว',
 [bg('ll2','#e0f2fe','#ffedd5','#7a8aa8'), '<g transform="translate(236 110)"><rect x="-22" y="-14" width="34" height="24" rx="4" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2"/><circle cx="-5" cy="-2" r="7" fill="#93c5fd"/><path d="M12 -6h14v18" stroke="#64748b" stroke-width="4" fill="none"/><path d="M26 16q-3 5 0 8q3 -3 0 -8" fill="#60a5fa"/></g>', '<g transform="translate(138 104) rotate(-30)"><rect x="-3" y="-4" width="34" height="8" rx="3" fill="#94a3b8"/><path d="M-8 -9a9 9 0 1 0 0 18l4 -6v-6z" fill="#94a3b8"/></g>',
  FLOOR('#0c4a6e',.07), vignette('ll2')]+person('M',60,'#0284c7','#d8a882','hmm'))
o+=P('bhreturn','[ภาพประกอบนิทาน เย็นในห้องนั่งเล่น โทนม่วงเหลือง] กล่องขนย้าย ปฏิทินวันคืนบ้าน แฮมสเตอร์',
 [bg('ll3','#ede9fe','#fef9c3','#8a7aa8'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 112)"><rect x="-30" y="-10" width="30" height="26" fill="#d6a06a" stroke="#92400e"/><rect x="4" y="-20" width="26" height="36" fill="#e7b885" stroke="#92400e"/><path d="M-30 -2h30M4 -10h26" stroke="#92400e"/></g>', OTTER(96,124,.72),
  FLOOR('#3b0764',.06), vignette('ll3')]+person('W',292,'#7c3aed','#e8b896','shock'))
open('/home/claude/work/s719.js','w').write(o)
