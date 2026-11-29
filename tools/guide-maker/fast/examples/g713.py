import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('smholder','[ภาพประกอบนิทาน เช้าที่ร้านที่วางโทรศัพท์ โทนฟ้าชมพู] สองใบประกาศอนุสิทธิบัตรซ้ำกัน วง 90 วัน',
 [bg('ff1','#e0f2fe','#fce7f3','#7a8aa8',wall_tex=False), '<g transform="translate(222 108)"><rect x="-38" y="-20" width="34" height="40" rx="3" fill="#fff" stroke="#0369a1" stroke-width="2"/><text x="-21" y="-8" font-size="6" font-weight="900" text-anchor="middle" fill="#0369a1">ของร้าน</text><rect x="4" y="-20" width="34" height="40" rx="3" fill="#fff" stroke="#be185d" stroke-width="2"/><text x="21" y="-8" font-size="6" font-weight="900" text-anchor="middle" fill="#be185d">อีกราย</text><text y="6" font-size="12" font-weight="900" text-anchor="middle" fill="#334155">=</text></g>', DAYRING(130,100,'90','วัน',.75,'#0369a1',16),
  FLOOR('#0c4a6e',.06), DUST(7,713,'#fff',.5), vignette('ff1')]+person('W',318,'#0284c7','#e8b896','smile'))
o+=P('smvoid','[ภาพประกอบนิทาน บ่ายที่ศาล โทนเทาแดง] ใบสิทธิบัตรมีตราไม่สมบูรณ์',
 [bg('ff2','#e2e8f0','#fee2e2','#8a8a9a'), '<g transform="translate(236 98)"><rect x="-30" y="-30" width="60" height="58" rx="2" fill="#fffbeb" stroke="#a16207" stroke-width="2"/><text y="-16" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">อนุสิทธิบัตร</text><g transform="rotate(-14)"><rect x="-30" y="-4" width="60" height="16" rx="3" fill="none" stroke="#dc2626" stroke-width="2.4"/><text y="8" font-size="7.5" font-weight="900" text-anchor="middle" fill="#dc2626">ไม่สมบูรณ์</text></g></g>', '<g transform="translate(140 104)"><path d="M0 -22l18 6v10q0 14 -18 22q-18 -8 -18 -22v-10z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/><text y="4" font-size="6.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">ใครก็อ้างได้</text></g>',
  FLOOR('#1e293b',.07), vignette('ff2')]+person('M',60,'#64748b','#d8a882','star'))
o+=P('smforms','[ภาพประกอบนิทาน เย็นที่โต๊ะเอกสาร โทนเขียวเหลือง] แบบพิมพ์กรมทรัพย์สินทางปัญญา ลิงน้อย',
 [bg('ff3','#dcfce7','#fef9c3','#8a9a7a'), desk(240,134,100,'#15803d'), DOC(204,100,76,40,'แบบพิมพ์ของกรม',[('พร้อมสำเนา','#15803d')],'#16a34a'), KOALA(96,122,.75),
  FLOOR('#14532d',.06), vignette('ff3')]+person('W',292,'#16a34a','#e8b896','shock'))
open('/home/claude/work/s713.js','w').write(o)
