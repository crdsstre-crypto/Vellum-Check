import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vaoffice','[ภาพประกอบนิทาน เช้าที่ร้านไอที โทนฟ้าเทา] รายการเหตุประเมิน 6 ข้อ แว่นขยาย',
 [bg('e1','#dbeafe','#e2e8f0','#7a8aa8',wall_tex=False), '<g transform="translate(236 98)"><rect x="-44" y="-38" width="88" height="74" rx="3" fill="#fff" stroke="#1d4ed8" stroke-width="2"/><text y="-26" font-size="7.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">เหตุประเมิน</text>'+''.join(f'<circle cx="-34" cy="{-14+i*9}" r="3" fill="#1d4ed8"/><rect x="-28" y="{-16+i*9}" width="{56-(i%3)*10}" height="3.5" rx="1.5" fill="#bfdbfe"/>' for i in range(6))+'</g>',
  '<g transform="translate(150 104)"><circle r="14" fill="#e0f2fe" stroke="#1d4ed8" stroke-width="4"/><path d="M10 10l12 12" stroke="#1d4ed8" stroke-width="5"/></g>', FLOOR('#1e3a8a',.06), DUST(7,661,'#fff',.5), vignette('e1')]+person('W',318,'#2563eb','#e8b896','hmm'))
o+=P('vasearch','[ภาพประกอบนิทาน บ่ายหน้าตู้เอกสาร โทนส้มแดง] หมายเรียก วง 7 วัน แฟ้มถูกยึด',
 [bg('e2','#ffedd5','#fee2e2','#a88a7a'), DOC(236,80,84,42,'หมายเรียก',[('ล่วงหน้า ≥7 วัน','#c2410c')],'#ea580c'), DAYRING(286,126,'7','วัน',.25,'#c2410c',16), EVIDBOX(146,112,'#9a3412'),
  FLOOR('#7c2d12',.07), vignette('e2')]+person('M',60,'#ea580c','#d8a882','laugh'))
o+=P('vaappeal','[ภาพประกอบนิทาน เย็นที่โต๊ะทนาย โทนเขียวทอง] เส้นเวลา 2 ปี กับ 10 ปี หมีน้อย',
 [bg('e3','#dcfce7','#fef9c3','#8a9a6a'), desk(240,134,100,'#15803d'), '<g transform="translate(246 104)"><path d="M-44 0h88" stroke="#15803d" stroke-width="3"/><circle cx="-44" r="4" fill="#15803d"/><circle cx="-14" r="5" fill="#facc15" stroke="#a16207"/><text x="-14" y="-9" font-size="7.5" font-weight="900" text-anchor="middle" fill="#a16207">2 ปี</text><circle cx="40" r="5" fill="#f87171" stroke="#b91c1c"/><text x="40" y="-9" font-size="7.5" font-weight="900" text-anchor="middle" fill="#b91c1c">10 ปี</text><text x="12" y="16" font-size="6.5" font-weight="800" text-anchor="middle" fill="#475569">ไม่ยื่น/ต่ำ >25%</text></g>', FLAMINGO(96,122,.72),
  CHIP(160,84,'อุทธรณ์ได้','#15803d'), FLOOR('#14532d',.06), vignette('e3')]+person('W',292,'#16a34a','#e8b896','wink'))
open('/home/claude/work/s661.js','w').write(o)
