import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sfmilan','[ภาพประกอบนิทาน เช้าที่ร้านกาแฟ โทนฟ้าครีม] ซองจดหมายจากอิตาลี วง 30 วัน',
 [bg('o1','#e0f2fe','#fef3c7','#7a9aa8',wall_tex=False), ENVFLY(140,110,250,80,2,'#0284c7'), DAYRING(260,108,'30','วัน',.5,'#0284c7',18), '<g transform="translate(150 80)"><rect x="-14" y="-9" width="9" height="18" fill="#16a34a"/><rect x="-5" y="-9" width="9" height="18" fill="#fff"/><rect x="4" y="-9" width="9" height="18" fill="#dc2626"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,671,'#fff',.5), vignette('o1')]+person('W',318,'#0284c7','#e8b896','smile'))
o+=P('sfbill','[ภาพประกอบนิทาน บ่ายที่เคาน์เตอร์ โทนเหลืองเขียว] ตั๋วแลกเงิน แสตมป์ คำร้องขอคืน 6 เดือน',
 [bg('o2','#fef9c3','#dcfce7','#8a9a6a'), '<g transform="translate(150 100) rotate(-6)"><rect x="-34" y="-16" width="68" height="32" rx="2" fill="#fff" stroke="#a16207"/><text x="-8" y="2" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">ตั๋วแลกเงิน</text><rect x="18" y="-10" width="10" height="12" fill="#16a34a"/></g>', DOC(250,84,74,38,'ขอคืนอากร',[('ภายใน 6 เดือน','#15803d')],'#22c55e'),
  FLOOR('#365314',.07), vignette('o2')]+person('M',60,'#16a34a','#d8a882','relief'))
o+=P('sffines','[ภาพประกอบนิทาน เย็นที่โต๊ะบัญชี โทนม่วงแดง] บิลถูกแบ่งเป็นชิ้น แสตมป์ปลอมถูกขีด สิงโตน้อย',
 [bg('o3','#f3e8ff','#fee2e2','#8a7aa8'), desk(240,134,100,'#7e22ce'), ''.join(f'<g transform="translate({214+i*22} {92+(i%2)*6}) rotate({-10+i*7})"><rect x="-9" y="-12" width="18" height="24" fill="#fff" stroke="#a855f7"/><text y="3" font-size="6.5" font-weight="900" text-anchor="middle" fill="#7e22ce">9฿</text></g>' for i in range(4)), STAMPSHEET(300,72,'#94a3b8','?',False) if False else '', FOX(96,124,.72),
  CHIP(160,84,'แบ่งบิลเลี่ยง ผิด','#7e22ce'), FLOOR('#3b0764',.06), vignette('o3')]+person('W',292,'#9333ea','#e8b896','shock'))
open('/home/claude/work/s671.js','w').write(o)
