import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bxlunch','[ภาพประกอบนิทาน เช้าที่ร้านข้าวกล่อง โทนเหลืองฟ้า] กล่องอาหารซ้อน ป้ายมาตรฐานภาชนะ',
 [bg('aa1','#fef9c3','#e0f2fe','#9a9a8a',wall_tex=False), '<g transform="translate(220 116)">'+''.join(f'<g transform="translate(0 {-i*12})"><rect x="-26" y="-6" width="52" height="12" rx="3" fill="{["#fff","#f1f5f9","#fff"][i]}" stroke="#64748b"/><rect x="-22" y="-3" width="20" height="6" fill="#fde68a"/><rect x="2" y="-3" width="20" height="6" fill="#86efac"/></g>' for i in range(3))+'</g>', SEAL(134,102,'มาตรฐานภาชนะ','#0284c7',-8,72),
  FLOOR('#0c4a6e',.06), DUST(7,708,'#fff',.5), vignette('aa1')]+person('W',318,'#0284c7','#e8b896','cry'))
o+=P('bxseize','[ภาพประกอบนิทาน บ่ายที่ห้องตรวจ โทนเทาแดง] ถุงหลักฐานกล่องอาหาร ป้ายทำลาย',
 [bg('aa2','#e2e8f0','#fee2e2','#8a8a9a'), '<g transform="translate(236 100)"><path d="M-26 -24h52l-4 50h-44z" fill="#fff" fill-opacity=".7" stroke="#64748b" stroke-width="2"/><rect x="-26" y="-30" width="52" height="8" fill="#dc2626"/><text y="-24" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">ของกลาง</text><rect x="-16" y="-4" width="32" height="16" rx="2" fill="#f1f5f9" stroke="#64748b"/></g>', SEAL(140,104,'อาจสั่งทำลาย','#dc2626',-8,70),
  FLOOR('#1e293b',.07), vignette('aa2')]+person('M',60,'#64748b','#d8a882','sleepy'))
o+=P('bxcard','[ภาพประกอบนิทาน เย็นหน้าร้าน โทนเขียวม่วง] บัตรประจำตัวเจ้าหน้าที่ ปูน้อย',
 [bg('aa3','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(210 98)"><rect x="-30" y="-20" width="60" height="40" rx="4" fill="#fff" stroke="#15803d" stroke-width="2"/><circle cx="-16" cy="-2" r="8" fill="#e8b896"/><rect x="-4" y="-10" width="28" height="4" rx="2" fill="#86efac"/><rect x="-4" y="-2" width="22" height="4" rx="2" fill="#86efac"/><rect x="-4" y="6" width="26" height="4" rx="2" fill="#86efac"/><text y="-12" x="10" font-size="5" font-weight="900" fill="#15803d">บัตรเจ้าหน้าที่</text></g>', PENGUIN(96,122,.75),
  FLOOR('#14532d',.06), vignette('aa3')]+person('W',292,'#16a34a','#e8b896','star'))
open('/home/claude/work/s708.js','w').write(o)
