import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('exyard','[ภาพประกอบนิทาน เช้าที่ลานเก็บรถยึด โทนฟ้าเหลือง] รถมีป้ายยึด ใบแจ้งค่าธรรมเนียม',
 [bg('bb1','#e0f2fe','#fef9c3','#7a8aa8',wall_tex=False), '<g transform="translate(214 116)"><path d="M-34 0l8 -16h40l10 16z" fill="#60a5fa" stroke="#1d4ed8" stroke-width="2"/><rect x="-38" y="0" width="76" height="14" rx="4" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2"/><circle cx="-22" cy="16" r="7" fill="#1e293b"/><circle cx="22" cy="16" r="7" fill="#1e293b"/><rect x="-12" y="-30" width="24" height="12" rx="2" fill="#fff" stroke="#dc2626"/><text y="-21" font-size="6" font-weight="900" text-anchor="middle" fill="#dc2626">ยึด</text></g>', DOC(128,98,54,32,'ค่าธรรมเนียม',[('หักจากเงินขาย','#0369a1')],'#0284c7'),
  FLOOR('#0c4a6e',.06), DUST(7,733,'#fff',.5), vignette('bb1')]+person('W',318,'#0284c7','#e8b896','shock'))
o+=P('exdelay','[ภาพประกอบนิทาน บ่ายที่สำนักงานบังคับคดี โทนแดงครีม] กองทรัพย์ยึดเกิน ป้ายไม่จำเป็น',
 [bg('bb2','#fee2e2','#fef3c7','#a88a7a'), '<g transform="translate(236 112)">'+''.join(f'<rect x="{-36+(i%3)*24}" y="{-24+(i//3)*20}" width="20" height="16" rx="2" fill="#{["fde68a","fecaca","bbf7d0","bfdbfe","fde68a","ddd6fe"][i]}" stroke="#7f1d1d"/>' for i in range(6))+'</g>', SEAL(128,104,'ไม่จำเป็น','#b91c1c',-8,56),
  FLOOR('#7f1d1d',.07), vignette('bb2')]+person('M',60,'#dc2626','#d8a882','sad'))
o+=P('exowe','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวม่วง] ใบเสร็จค่าธรรมเนียมเรียง เครื่องคิดเลข จิ้งจอก',
 [bg('bb3','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 112)">'+''.join(f'<rect x="{-34+i*16}" y="{-18+i*2}" width="14" height="24" rx="1" fill="#fff" stroke="#15803d"/><path d="M{-31+i*16} {-12+i*2}h8M{-31+i*16} {-6+i*2}h6" stroke="#86efac" stroke-width="2"/>' for i in range(4))+'</g>', FOX(96,122,.75),
  FLOOR('#14532d',.06), vignette('bb3')]+person('W',292,'#16a34a','#e8b896','firm'))
open('/home/claude/work/s733.js','w').write(o)
