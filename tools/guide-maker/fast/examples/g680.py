import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tafish','[ภาพประกอบนิทาน เช้าที่ร้านตกปลา โทนฟ้าเขียว] คันเบ็ด หนังสือแจ้งประเมิน วง 30 วัน',
 [bg('x1','#e0f2fe','#dcfce7','#7a9aa8',wall_tex=False), '<g transform="translate(140 110)"><path d="M-20 20l40 -50" stroke="#78350f" stroke-width="3"/><path d="M20 -30q14 10 4 40" stroke="#94a3b8" fill="none"/><circle cx="-14" cy="12" r="5" fill="#f97316"/></g>', DOC(236,82,84,42,'แจ้งการประเมิน',[('เพิ่ม 85,000','#dc2626')],'#0284c7'), DAYRING(286,128,'30','วัน',1,'#0369a1',16),
  FLOOR('#0c4a6e',.06), DUST(7,680,'#fff',.5), vignette('x1')]+person('W',318,'#0284c7','#e8b896','wink'))
o+=P('taban','[ภาพประกอบนิทาน บ่ายที่ห้องประชุมคณะกรรมการ โทนม่วงชมพู] โต๊ะคณะกรรมการ 3 ที่นั่ง',
 [bg('x2','#f3e8ff','#fce7f3','#9a7a9a'), '<g transform="translate(240 104)"><rect x="-48" y="-4" width="96" height="14" rx="3" fill="#7e22ce"/>'+''.join(f'<circle cx="{-30+i*30}" cy="-16" r="8" fill="#e9d5ff" stroke="#7e22ce"/><rect x="{-38+i*30}" y="-10" width="16" height="8" rx="2" fill="#c4b5fd"/>' for i in range(3))+'<text y="7" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">คณะกรรมการพิจารณาอุทธรณ์</text></g>', DAYRING(140,96,'15','วัน',.5,'#be185d',16),
  FLOOR('#3b0764',.07), vignette('x2')]+person('M',60,'#9333ea','#d8a882','sleepy'))
o+=P('tapay','[ภาพประกอบนิทาน เย็นที่เคาน์เตอร์ โทนส้มเหลือง] ใบเสร็จชำระภาษีระหว่างอุทธรณ์ ลูกหมา',
 [bg('x3','#ffedd5','#fef9c3','#9a8a6a'), desk(240,134,100,'#c2410c'), DOC(238,86,80,40,'ชำระภาษี',[('ระหว่างอุทธรณ์','#c2410c')],'#ea580c'), HIPPO(96,124,.7),
  CHIP(160,84,'ไม่ทุเลา','#c2410c'), FLOOR('#7c2d12',.06), vignette('x3')]+person('W',292,'#ea580c','#e8b896','think'))
open('/home/claude/work/s680.js','w').write(o)
