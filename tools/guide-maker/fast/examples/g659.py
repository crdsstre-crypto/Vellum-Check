import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vhshop','[ภาพประกอบนิทาน เช้าที่ร้านวัสดุก่อสร้าง โทนเทาฟ้า] กรอบรูปพ่อพวงมาลัย ใบทะเบียน วง 60 วัน',
 [bg('c1','#e2e8f0','#e0f2fe','#7a8a9a',wall_tex=False), '<g transform="translate(150 92)"><rect x="-18" y="-22" width="36" height="44" rx="2" fill="#78350f"/><rect x="-14" y="-18" width="28" height="36" fill="#f1f5f9"/><circle cy="-4" r="7" fill="#cbd5e1"/><path d="M-10 12a10 7 0 0 1 20 0" fill="#cbd5e1"/><path d="M-20 24q20 10 40 0" stroke="#fde68a" stroke-width="4" fill="none"/></g>', VATCERT(244,100,'ใบทะเบียน VAT','#475569'),
  DAYRING(292,130,'60','วัน',.6,'#1d4ed8',16), FLOOR('#1e293b',.06), DUST(7,659,'#fff',.4), vignette('c1')]+person('W',318,'#475569','#e8b896','think'))
o+=P('vhrevoke','[ภาพประกอบนิทาน บ่ายในสำนักงานร้าน โทนแดงชมพู] หนังสือเพิกถอน ใบทะเบียนถูกขีด วง 7 วัน',
 [bg('c2','#fee2e2','#fce7f3','#a87a7a'), VATCERT(236,96,'ใบทะเบียน VAT','#b91c1c','ถอน'), '<path d="M204 70l64 56M268 70l-64 56" stroke="#dc2626" stroke-width="4" opacity=".6"/>', DAYRING(140,100,'7','วัน',.25,'#b91c1c',18),
  FLOOR('#7f1d1d',.07), vignette('c2')]+person('M',60,'#b91c1c','#d8a882','smile'))
o+=P('vhquiet','[ภาพประกอบนิทาน เย็นที่ร้านเงียบ โทนม่วงพาสเทล] กราฟยอดขายลง 3 ปี เส้นเกณฑ์ ร่ม หมีน้อย',
 [bg('c3','#f3e8ff','#ede9fe','#8a7aa8'), desk(240,134,100,'#7e22ce'), '<g transform="translate(246 96)"><rect x="-40" y="-28" width="80" height="54" rx="3" fill="#fff" stroke="#7e22ce"/>'+''.join(f'<rect x="{-28+i*20}" y="{-10+i*8}" width="12" height="{30-i*8}" fill="#c4b5fd"/>' for i in range(3))+'<path d="M-36 -4h72" stroke="#dc2626" stroke-dasharray="4 3" stroke-width="2"/><text x="26" y="-8" font-size="6.5" font-weight="900" fill="#dc2626">เกณฑ์</text></g>', SLOTH(96,124,.72),
  CHIP(160,86,'ต่ำ 3 ปี','#7e22ce'), FLOOR('#581c87',.06), vignette('c3')]+person('W',292,'#9333ea','#e8b896','relief'))
open('/home/claude/work/s659.js','w').write(o)
