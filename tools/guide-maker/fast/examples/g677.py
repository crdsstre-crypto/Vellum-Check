import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tssummon','[ภาพประกอบนิทาน เช้าที่ร้านเสื้อผ้าออนไลน์ โทนชมพูฟ้า] ซองหมายเรียก กล่องพัสดุ',
 [bg('u1','#fce7f3','#e0f2fe','#9a7a9a',wall_tex=False), SUMMONS(236,100), ''.join(f'<rect x="{126+i*20}" y="{106-(i%2)*12}" width="18" height="16" rx="2" fill="#d6a76a" stroke="#92400e"/>' for i in range(2)),
  FLOOR('#831843',.06), DUST(7,677,'#fff',.5), vignette('u1')]+person('W',318,'#db2777','#e8b896','star'))
o+=P('tsabsent','[ภาพประกอบนิทาน บ่ายหน้าสรรพากร โทนเทาแดง] เก้าอี้ว่าง ป้ายห้ามอุทธรณ์',
 [bg('u2','#e2e8f0','#fee2e2','#8a8a9a'), '<g transform="translate(240 108)"><rect x="-16" y="-24" width="32" height="6" rx="2" fill="#64748b"/><rect x="-16" y="-18" width="4" height="20" fill="#64748b"/><rect x="-18" y="0" width="36" height="6" rx="2" fill="#94a3b8"/><path d="M-14 6v18M14 6v18" stroke="#64748b" stroke-width="3"/></g>', SEAL(146,96,'ห้ามอุทธรณ์','#b91c1c',-8,62),
  FLOOR('#1e293b',.07), vignette('u2')]+person('M',60,'#b91c1c','#d8a882','sad'))
o+=P('tsresult','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวเหลือง] สเตทเมนต์ไฮไลต์ ใบประเมิน ×1 ลูกหมา',
 [bg('u3','#ecfccb','#fef9c3','#8a9a6a'), desk(240,134,100,'#4d7c0f'), DOC(240,84,84,40,'สเตทเมนต์',[('โอนระหว่างบัญชี','#ca8a04')],'#65a30d'), CHIP(290,120,'เบี้ยปรับ ×1','#b91c1c'), PUPPY(96,122,.75),
  FLOOR('#365314',.06), vignette('u3')]+person('W',292,'#65a30d','#e8b896','think'))
open('/home/claude/work/s677.js','w').write(o)
