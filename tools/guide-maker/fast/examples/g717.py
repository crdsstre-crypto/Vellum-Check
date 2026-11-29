import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rlfactory','[ภาพประกอบนิทาน เช้าที่โรงงานกล่องกระดาษ โทนน้ำตาลฟ้า] ป้ายประกาศย้าย ลูกศรไปฉะเชิงเทรา วง 60 วัน',
 [bg('jj1','#ffedd5','#e0f2fe','#a8987a',wall_tex=False), '<g transform="translate(214 110)"><rect x="-40" y="-14" width="30" height="26" fill="#d6a06a" stroke="#92400e"/><path d="M-40 -14l15 -10 15 10" fill="#b45309"/><path d="M-4 0h26l-6 -5M22 0l-6 5" stroke="#334155" stroke-width="2.6" fill="none"/><rect x="26" y="-14" width="30" height="26" fill="#e2e8f0" stroke="#64748b"/><path d="M26 -14l15 -10 15 10" fill="#94a3b8"/></g>', DAYRING(128,98,'60','วัน',.72,'#b45309',16),
  FLOOR('#78350f',.06), DUST(7,717,'#fff',.5), vignette('jj1')]+person('W',318,'#b45309','#e8b896','star'))
o+=P('rlpay','[ภาพประกอบนิทาน บ่ายที่สำนักงานแรงงาน โทนเขียวเหลือง] คำสั่งให้จ่าย ปฏิทิน 30 วัน',
 [bg('jj2','#dcfce7','#fef9c3','#8a9a7a'), DOC(240,80,86,42,'คำสั่งคณะกรรมการ',[('จ่ายภายใน 30 วัน','#15803d')],'#16a34a'), DAYRING(138,104,'30','วัน',.72,'#15803d',16),
  FLOOR('#14532d',.07), vignette('jj2')]+person('M',60,'#16a34a','#d8a882','shock'))
o+=P('rlcourt','[ภาพประกอบนิทาน เย็นหน้าศาลแรงงาน โทนม่วงฟ้า] ตาชั่งศาล ป้ายคดีอาญาระงับ แฮมสเตอร์',
 [bg('jj3','#ede9fe','#e0f2fe','#8a7aa8'), desk(240,134,100,'#6d28d9'), '<g transform="translate(206 110)"><path d="M0 -26v40M-24 -18h48" stroke="#6d28d9" stroke-width="3"/><path d="M-24 -18l-8 14h16zM24 -18l-8 14h16z" fill="#ddd6fe" stroke="#6d28d9"/><rect x="-12" y="14" width="24" height="5" fill="#6d28d9"/></g>', HAMSTER(96,122,.9),
  FLOOR('#3b0764',.06), vignette('jj3')]+person('W',292,'#7c3aed','#e8b896','relief'))
open('/home/claude/work/s717.js','w').write(o)
