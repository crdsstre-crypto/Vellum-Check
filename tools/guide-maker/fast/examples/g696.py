import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('asexchange','[ภาพประกอบนิทาน เช้าที่ร้านแลกเงิน โทนเขียวน้ำเงิน] ป้ายเรต หมายเรียก',
 [bg('o1','#ccfbf1','#dbeafe','#7a9a9a',wall_tex=False), FXBOARD(228,110,'#0f766e'), SUMMONS(146,100,'#0f766e') if 'SUMMONS' in dir() else '',
  FLOOR('#134e4a',.06), DUST(7,696,'#fff',.5), vignette('o1')]+person('W',318,'#0d9488','#e8b896','smile'))
o+=P('asmarket','[ภาพประกอบนิทาน บ่ายที่ห้องตรวจ โทนส้มเทา] กราฟเรตตลาดเทียบเรตร้าน',
 [bg('o2','#ffedd5','#e2e8f0','#a8988a'), '<g transform="translate(236 104)"><rect x="-44" y="-36" width="88" height="56" rx="4" fill="#fff" stroke="#c2410c" stroke-width="2"/><path d="M-36 8l14 -10 14 6 14 -16 14 4 14 -12" stroke="#c2410c" stroke-width="2.6" fill="none"/><path d="M-36 12l14 -6 14 2 14 -8 14 2 14 -6" stroke="#64748b" stroke-width="2" stroke-dasharray="3 2" fill="none"/><text x="-36" y="-24" font-size="6.5" font-weight="900" fill="#c2410c">ตลาด</text><text x="10" y="-24" font-size="6.5" font-weight="900" fill="#64748b">ร้าน</text></g>', ZOOM(146,100) if False else '<g transform="translate(146 100)"><circle r="16" fill="#fff" stroke="#c2410c" stroke-width="4"/><path d="M11 11l12 12" stroke="#c2410c" stroke-width="5" stroke-linecap="round"/></g>',
  FLOOR('#7c2d12',.07), vignette('o2')]+person('M',60,'#ea580c','#d8a882','firm'))
o+=P('asreport','[ภาพประกอบนิทาน เย็นที่โต๊ะแคชเชียร์ โทนชมพูฟ้า] รายงานรายรับรายวัน วง 3 วันทำการ ลูกกวาง',
 [bg('o3','#fce7f3','#e0f2fe','#9a8aa8'), desk(240,134,100,'#be185d'), DOC(240,90,80,40,'รายงานรายรับ',[('แยกรายสาขา','#be185d')],'#db2777'), DAYRING(300,118,'3','วันทำการ',.4,'#be185d',16), FAWN(98,118,.8),
  FLOOR('#831843',.06), vignette('o3')]+person('W',292,'#db2777','#e8b896','wink'))
open('/home/claude/work/s696.js','w').write(o)
