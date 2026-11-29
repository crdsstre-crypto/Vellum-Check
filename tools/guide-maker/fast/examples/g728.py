import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bkfamily','[ภาพประกอบนิทาน เช้าที่เคาน์เตอร์สินเชื่อ โทนน้ำเงินครีม] ผังญาติเชื่อมผู้บริหาร ป้ายห้ามให้กู้',
 [bg('uu1','#dbeafe','#fef3c7','#7a8aa8',wall_tex=False), '<g transform="translate(214 108)"><circle cx="-24" cy="-12" r="10" fill="#e8b896"/><rect x="-34" y="-2" width="20" height="18" rx="4" fill="#1d4ed8"/><text x="-24" y="26" font-size="6" font-weight="900" text-anchor="middle" fill="#1d4ed8">ผู้บริหาร</text><path d="M-12 -4h24" stroke="#334155" stroke-width="2" stroke-dasharray="3 2"/><circle cx="24" cy="-12" r="10" fill="#e8b896"/><rect x="14" y="-2" width="20" height="18" rx="4" fill="#f59e0b"/><text x="24" y="26" font-size="6" font-weight="900" text-anchor="middle" fill="#a16207">ญาติ</text></g>', '<g transform="translate(128 104)"><circle r="16" fill="#fff" stroke="#dc2626" stroke-width="3.4"/><path d="M-11 11l22 -22" stroke="#dc2626" stroke-width="3.4"/><text y="3" font-size="7" font-weight="900" text-anchor="middle" fill="#7f1d1d">กู้</text></g>',
  FLOOR('#1e3a8a',.06), DUST(7,728,'#fff',.5), vignette('uu1')]+person('W',318,'#1d4ed8','#e8b896','shock'))
o+=P('bkshare','[ภาพประกอบนิทาน บ่ายที่ห้องเสี่ยง โทนเขียวส้ม] แท่งเพดาน 5% และ 25%',
 [bg('uu2','#dcfce7','#ffedd5','#8a9a8a'), '<g transform="translate(236 116)"><rect x="-34" y="-10" width="22" height="10" fill="#fdba74"/><text x="-23" y="12" font-size="7" font-weight="900" text-anchor="middle" fill="#c2410c">5%</text><rect x="10" y="-44" width="22" height="44" fill="#86efac"/><text x="21" y="12" font-size="7" font-weight="900" text-anchor="middle" fill="#15803d">25%</text><path d="M-40 0h80" stroke="#334155" stroke-width="2"/></g>', SEAL(128,104,'เพดานสินเชื่อ','#15803d',-8,66),
  FLOOR('#14532d',.07), vignette('uu2')]+person('M',60,'#16a34a','#d8a882','cry'))
o+=P('bkhonest','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนชมพูฟ้า] แบบฟอร์มแจ้งความเกี่ยวข้อง ช่องติ๊ก แมวน้ำ',
 [bg('uu3','#fce7f3','#e0f2fe','#9a8aa8'), desk(240,134,100,'#be185d'), DOC(204,104,76,40,'แจ้งความเกี่ยวข้อง',[('☑ เป็นญาติผู้บริหาร','#be185d')],'#db2777'), SEALPUP(96,122,.85),
  FLOOR('#831843',.06), vignette('uu3')]+person('W',292,'#db2777','#e8b896','wink'))
open('/home/claude/work/s728.js','w').write(o)
