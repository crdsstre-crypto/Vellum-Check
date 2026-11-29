import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vbfair','[ภาพประกอบนิทาน เช้าในงานแฟร์ โทนชมพูฟ้า] เต็นท์บูธ ธงราว ป้ายเฉพาะกิจ',
 [bg('j1','#fce7f3','#e0f2fe','#9a7a9a',wall_tex=False), TENT(206,80,False,'#ec4899'), '<path d="M120 64q80 16 180 0" stroke="#94a3b8" fill="none"/>'+''.join(f'<path d="M{130+i*20} {67+ (2 if i in (2,3,4,5) else 0)}l6 10l6 -10z" fill="{["#f472b6","#60a5fa","#facc15","#34d399"][i%4]}"/>' for i in range(9)),
  CHIP(150,118,'เฉพาะกิจ 10 วัน','#be185d'), FLOOR('#831843',.06), DUST(7,666,'#fff',.5), vignette('j1')]+person('W',318,'#db2777','#e8b896','cry'))
o+=P('vbrate','[ภาพประกอบนิทาน บ่ายที่เคาน์เตอร์ โทนเหลืองแดง] ป้าย 2.5% ใบกำกับถูกขีด',
 [bg('j2','#fef9c3','#fee2e2','#a88a6a'), '<g transform="translate(150 98)"><circle r="24" fill="#fff" stroke="#ca8a04" stroke-width="4"/><text y="6" font-size="14" font-weight="900" text-anchor="middle" fill="#a16207">2.5%</text></g>', DOC(244,82,80,40,'ใบกำกับภาษี',[('ห้ามออก','#dc2626')],'#64748b'), '<path d="M206 66l76 50M282 66l-76 50" stroke="#dc2626" stroke-width="4" opacity=".7"/>',
  FLOOR('#7f1d1d',.07), vignette('j2')]+person('M',60,'#dc2626','#d8a882','sad'))
o+=P('vbscale','[ภาพประกอบนิทาน เย็นในร้านเครื่องหนัง โทนเขียวมิ้นต์] เส้นเกณฑ์ขยับขึ้น ใบทะเบียนยังอยู่ หนูน้อย',
 [bg('j3','#ccfbf1','#dcfce7','#6a9a8a'), desk(240,134,100,'#0f766e'), VATCERT(250,92,'ใบทะเบียน VAT','#0f766e','ยังมีผล'), PENGUIN(96,124,.72),
  CHIP(160,84,'เกณฑ์ขึ้น ทะเบียนอยู่','#0f766e'), FLOOR('#134e4a',.06), vignette('j3')]+person('W',292,'#0d9488','#e8b896','sleepy'))
open('/home/claude/work/s666.js','w').write(o)
