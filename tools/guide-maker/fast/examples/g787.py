import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wfline','[ภาพประกอบนิทาน เช้าที่ไลน์ผลิต โทนเทาส้ม] สายพาน กล่อง ป้ายห้ามทะเลาะวิวาท',
 [bg('za7','#e2e8f0','#ffedd5','#8a8a9a',wall_tex=False), '<g transform="translate(214 108)"><rect x="-44" y="0" width="88" height="10" rx="5" fill="#475569"/>'+''.join(f'<circle cx="{-38+i*15}" cy="5" r="3" fill="#94a3b8"/>' for i in range(6))+''.join(f'<rect x="{-34+i*26}" y="-14" width="16" height="14" fill="#d6a06a" stroke="#92400e"/>' for i in range(3))+'<rect x="-30" y="-40" width="60" height="14" rx="3" fill="#dc2626"/><text y="-30" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">ห้ามทะเลาะวิวาท</text></g>', SEAL(128,104,'ข้อบังคับ','#ea580c',-8,48),
  FLOOR('#334155',.06), DUST(7,787,'#fff',.5), vignette('za7')]+person('W',318,'#ea580c','#e8b896','laugh'))
o+=P('wfinjury','[ภาพประกอบนิทาน บ่ายที่ห้องพยาบาล โทนฟ้าขาว] ผ้าก๊อซ ใบรับรองแพทย์',
 [bg('za8','#e0f2fe','#f1f5f9','#7a8aa8'), DOC(236,104,82,44,'ใบรับรองแพทย์',[('แผลถลอกที่โหนกแก้ม','#0369a1'),('พัก 2 วัน','#15803d')],'#0284c7'), '<g transform="translate(128 104)"><rect x="-18" y="-10" width="36" height="20" rx="4" fill="#fff" stroke="#94a3b8"/><path d="M-6 0h12M0 -6v12" stroke="#dc2626" stroke-width="3"/><rect x="-24" y="14" width="48" height="6" rx="3" fill="#fde68a"/></g>',
  FLOOR('#0c4a6e',.07), vignette('za8')]+person('M',60,'#0284c7','#d8a882','sad'))
o+=P('wfafter','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวม่วง] บันทึกชี้แจง กล้องวงจรปิด แบดเจอร์',
 [bg('za9','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'หลังเกิดเหตุ',['ขอภาพกล้อง','จดชื่อพยาน','ใบรับรองแพทย์','บันทึกของตัวเอง'],'#15803d',82,-2,1,11), BADGER(96,122,.72),
  FLOOR('#14532d',.06), vignette('za9')]+person('W',292,'#16a34a','#e8b896','cry'))
open('/home/claude/work/s787.js','w').write(o)
