import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vacount','[ภาพประกอบนิทาน เช้าที่ร้านเครื่องสำอาง โทนพีชชมพู] แบบ VAT มีจุดแก้ ใบกำกับ 3 ใบที่ลืม',
 [bg('g1','#ffedd5','#fce7f3','#9a7a7a',wall_tex=False), DOC(236,80,90,46,'แบบ VAT',[('ยื่นเพิ่มเติม','#c2410c')],'#ea580c'), ''.join(f'<g transform="translate({126+i*16} {104+i*6}) rotate({-10+i*10})"><rect x="-10" y="-13" width="20" height="26" fill="#fff" stroke="#f97316"/><rect x="-6" y="-8" width="12" height="2.5" fill="#fdba74"/></g>' for i in range(3)),
  FLOOR('#7c2d12',.06), DUST(7,663,'#fff',.5), vignette('g1')]+person('W',318,'#ea580c','#e8b896','firm'))
o+=P('vaguard','[ภาพประกอบนิทาน บ่ายในโรงพยาบาล โทนฟ้าขาว] เตียงผู้ป่วย คำสั่งศาลตั้งผู้อนุบาล',
 [bg('g2','#e0f2fe','#f8fafc','#7a9aa8'), '<g transform="translate(150 112)"><rect x="-34" y="-6" width="68" height="16" rx="3" fill="#fff" stroke="#94a3b8"/><rect x="-34" y="-14" width="18" height="10" rx="3" fill="#bae6fd"/><path d="M-34 10v14M34 10v14" stroke="#64748b" stroke-width="3"/></g>', DOC(244,80,82,42,'คำสั่งศาล',[('ตั้งผู้อนุบาล','#0369a1')],'#0284c7'),
  FLOOR('#0c4a6e',.07), vignette('g2')]+person('M',60,'#0284c7','#d8a882','smile'))
o+=P('vaquarter','[ภาพประกอบนิทาน เย็นที่ร้าน โทนเขียวเหลือง] ปฏิทิน 3 เดือนรวมเป็นช่วงเดียว หนูน้อย',
 [bg('g3','#ecfccb','#fef9c3','#8a9a6a'), desk(240,134,100,'#4d7c0f'), ''.join(f'<g transform="translate({214+i*26} 92)"><rect x="-11" y="-12" width="22" height="24" rx="2" fill="#fff" stroke="#4d7c0f"/><rect x="-11" y="-12" width="22" height="6" fill="#65a30d"/><text y="7" font-size="7" font-weight="900" text-anchor="middle" fill="#3f6212">{i+1}</text></g>' for i in range(3))+'<path d="M200 110q40 14 80 0" stroke="#ca8a04" stroke-width="2.4" fill="none"/>', OTTER(96,124,.72),
  CHIP(160,84,'ไม่เกิน 3 เดือน','#4d7c0f'), FLOOR('#365314',.06), vignette('g3')]+person('W',292,'#65a30d','#e8b896','sad'))
open('/home/claude/work/s663.js','w').write(o)
