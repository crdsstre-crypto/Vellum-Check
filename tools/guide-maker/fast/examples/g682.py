import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tafix','[ภาพประกอบนิทาน เช้าที่ร้านซ่อมแอร์ โทนฟ้าครีม] สมุดบัญชีถูกล่ามโซ่ แม่กุญแจอายัด',
 [bg('a1','#e0f2fe','#fef3c7','#7a9aa8',wall_tex=False), BANKLOCK(236,102), DOC(146,90,70,36,'คำสั่งอายัด',[('ภาษีค้าง','#dc2626')],'#1d4ed8'),
  FLOOR('#0c4a6e',.06), DUST(7,682,'#fff',.5), vignette('a1')]+person('W',318,'#1d4ed8','#e8b896','cry'))
o+=P('tatruck','[ภาพประกอบนิทาน บ่ายหน้าร้าน โทนส้มแดง] รถกระบะติดป้ายยึด ห้ามเคลื่อนย้าย',
 [bg('a2','#ffedd5','#fee2e2','#a88a7a'), '<g transform="translate(236 108)"><rect x="-44" y="-20" width="56" height="28" rx="4" fill="#f8fafc" stroke="#64748b"/><rect x="12" y="-10" width="32" height="18" rx="3" fill="#cbd5e1" stroke="#64748b"/><circle cx="-28" cy="10" r="7" fill="#1e293b"/><circle cx="28" cy="10" r="7" fill="#1e293b"/><rect x="-30" y="-14" width="30" height="12" rx="2" fill="#dc2626"/><text x="-15" y="-5" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">ยึด</text></g>', SEAL(146,96,'ห้ามย้าย','#b91c1c',-8,52),
  FLOOR('#7c2d12',.07), vignette('a2')]+person('M',60,'#dc2626','#d8a882','hmm'))
o+=P('tareceipt','[ภาพประกอบนิทาน เย็นที่สรรพากร โทนเขียวมิ้นต์] ใบเสร็จมีลายเซ็น ปลดล็อก เมียร์แคท',
 [bg('a3','#dcfce7','#ccfbf1','#6a9a8a'), desk(240,134,100,'#15803d'), DOC(240,86,80,40,'ใบเสร็จภาษี',[('ลงชื่อรับเงิน','#15803d')],'#22c55e'), '<g transform="translate(296 112)"><rect x="-8" y="-2" width="16" height="13" rx="3" fill="#86efac" stroke="#15803d"/><path d="M-4 -2v-5a5 5 0 0 1 10 0" fill="none" stroke="#15803d" stroke-width="2.2"/></g>', MEERKAT(96,120,.8),
  FLOOR('#14532d',.06), vignette('a3')]+person('W',292,'#16a34a','#e8b896','sleepy'))
open('/home/claude/work/s682.js','w').write(o)
