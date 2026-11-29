import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rfgold','[ภาพประกอบนิทาน เช้าที่ร้านรับซื้อทอง โทนทองครีม] คำร้องขอคืนภาษี วง 3 ปี',
 [bg('m1','#fef3c7','#fff7ed','#a8987a',wall_tex=False), DOC(208,100,80,42,'คำร้องขอคืนภาษี',[('ภายใน 3 ปี','#a16207')],'#ca8a04'), DAYRING(118,102,'3','ปี',.75,'#ca8a04',18), '<g transform="translate(296 118)">'+''.join(f'<rect x="{-12+i*4}" y="{-i*5}" width="20" height="5" rx="1" fill="#facc15" stroke="#a16207"/>' for i in range(3))+'</g>',
  FLOOR('#713f12',.06), DUST(7,694,'#fff',.5), vignette('m1')]+person('W',318,'#ca8a04','#e8b896','sleepy'))
o+=P('rfmethod','[ภาพประกอบนิทาน บ่ายที่โต๊ะบัญชี โทนฟ้าแดง] สวิตช์เกณฑ์สิทธิ/เงินสด ล็อกไว้ ต้องอนุมัติ',
 [bg('m2','#e0f2fe','#fee2e2','#7a8aa8'), '<g transform="translate(236 98)"><rect x="-44" y="-16" width="88" height="32" rx="16" fill="#fff" stroke="#0369a1" stroke-width="2.4"/><rect x="-42" y="-14" width="42" height="28" rx="14" fill="#7dd3fc"/><text x="-21" y="4" font-size="7" font-weight="900" text-anchor="middle" fill="#0c4a6e">เกณฑ์สิทธิ</text><text x="22" y="4" font-size="7" font-weight="900" text-anchor="middle" fill="#64748b">เงินสด</text></g>', SEAL(146,104,'อธิบดีอนุมัติ','#dc2626',-8,72),
  FLOOR('#0c4a6e',.07), vignette('m2')]+person('M',60,'#0284c7','#d8a882','sad'))
o+=P('rfappeal','[ภาพประกอบนิทาน เย็นที่ห้องรับเรื่อง โทนเขียวมิ้นต์] แฟ้มอุทธรณ์ ลูกศรสองทาง ลูกกวาง',
 [bg('m3','#ccfbf1','#ecfccb','#7a9a8a'), desk(240,134,100,'#0f766e'), '<g transform="translate(240 92)"><rect x="-40" y="-20" width="36" height="38" rx="3" fill="#99f6e4" stroke="#0f766e" stroke-width="2"/><text x="-22" y="2" font-size="7" font-weight="900" text-anchor="middle" fill="#0f766e">ขอคืน</text><rect x="4" y="-20" width="36" height="38" rx="3" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/><text x="22" y="2" font-size="7" font-weight="900" text-anchor="middle" fill="#b91c1c">อุทธรณ์</text></g>', SNAIL(98,124,.75),
  FLOOR('#134e4a',.06), vignette('m3')]+person('W',292,'#0d9488','#e8b896','hmm'))
open('/home/claude/work/s694.js','w').write(o)
