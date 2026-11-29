import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('msplant','[ภาพประกอบนิทาน เช้าหน้าโรงไฟฟ้า โทนเหลืองเทา] ป้ายนัดหยุดงาน เสาไฟ หลอดไฟดับ',
 [bg('aa1','#fef9c3','#e2e8f0','#9a9a8a',wall_tex=False), '<g transform="translate(214 112)"><path d="M-6 26v-56M-20 -24h28M-16 -14h20" stroke="#64748b" stroke-width="3"/><circle cx="24" cy="-6" r="9" fill="#e5e7eb" stroke="#64748b"/><path d="M20 4h8v6h-8z" fill="#94a3b8"/><rect x="-44" y="-4" width="30" height="20" rx="2" fill="#fff" stroke="#dc2626"/><text x="-29" y="9" font-size="6" font-weight="900" text-anchor="middle" fill="#dc2626">หยุดงาน</text></g>', SEAL(128,104,'ม.35','#1d4ed8',-8,46),
  FLOOR('#1e293b',.06), DUST(7,732,'#fff',.5), vignette('aa1')]+person('W',318,'#64748b','#e8b896','wink'))
o+=P('msreplace','[ภาพประกอบนิทาน บ่ายในโรงงาน โทนส้มฟ้า] คนเข้าทำงานแทน ลูกศรห้ามขวาง',
 [bg('aa2','#ffedd5','#e0f2fe','#a8988a'), '<g transform="translate(236 104)">'+''.join(f'<g transform="translate({-28+i*28} 0)"><circle cy="-14" r="7" fill="#e8b896"/><rect x="-8" y="-6" width="16" height="22" rx="4" fill="#{["ea580c","0284c7","ea580c"][i]}"/><rect x="-7" y="-22" width="14" height="5" rx="2" fill="#facc15"/></g>' for i in range(3))+'</g>', '<g transform="translate(130 104)"><circle r="16" fill="#fff" stroke="#dc2626" stroke-width="3.4"/><path d="M-10 0h20" stroke="#dc2626" stroke-width="4"/></g>',
  FLOOR('#7c2d12',.07), vignette('aa2')]+person('M',60,'#ea580c','#d8a882','relief'))
o+=P('msarb','[ภาพประกอบนิทาน เย็นที่สำนักงานผู้ชี้ขาด โทนเขียวม่วง] บัญชีรายชื่อผู้ชี้ขาด แบดเจอร์',
 [bg('aa3','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 112)"><rect x="-32" y="-22" width="64" height="42" rx="3" fill="#fff" stroke="#15803d" stroke-width="2"/><text y="-11" font-size="6.5" font-weight="900" text-anchor="middle" fill="#15803d">บัญชีผู้ชี้ขาด</text>'+''.join(f'<circle cx="-22" cy="{-2+i*8}" r="2.4" fill="#86efac"/><rect x="-16" y="{-4+i*8}" width="{38-i*6}" height="4" rx="2" fill="#bbf7d0"/>' for i in range(3))+'</g>', BADGER(96,122,.9),
  FLOOR('#14532d',.06), vignette('aa3')]+person('W',292,'#16a34a','#e8b896','hmm'))
open('/home/claude/work/s732.js','w').write(o)
