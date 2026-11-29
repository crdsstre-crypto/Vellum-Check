import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cnparts','[ภาพประกอบนิทาน เช้าที่ร้านอะไหล่รถ โทนเทาส้ม] กองบิลไม่เป็นระเบียบ ป้าย 5% ของยอดขาย',
 [bg('h1','#e2e8f0','#ffedd5','#8a8a9a',wall_tex=False), ''.join(f'<rect x="{200+(i%4)*18}" y="{78+(i//4)*16+(i%2)*4}" width="16" height="20" fill="#fff" stroke="#94a3b8" transform="rotate({-12+i*6} {208+(i%4)*18} {88+(i//4)*16})"/>' for i in range(8)), '<g transform="translate(146 100)"><circle r="20" fill="#fff" stroke="#ea580c" stroke-width="4"/><text y="6" font-size="14" font-weight="900" text-anchor="middle" fill="#ea580c">5%</text></g>',
  FLOOR('#1e293b',.06), DUST(7,689,'#fff',.5), vignette('h1')]+person('W',318,'#ea580c','#e8b896','star'))
o+=P('cnauditor','[ภาพประกอบนิทาน บ่ายที่สำนักงานผู้สอบบัญชี โทนม่วงฟ้า] ใบอนุญาตผู้สอบบัญชีภาษีอากร',
 [bg('h2','#ede9fe','#e0f2fe','#7a7aa8'), '<g transform="translate(240 98)"><rect x="-36" y="-26" width="72" height="50" rx="2" fill="#a16207"/><rect x="-31" y="-21" width="62" height="40" fill="#fffbeb"/><text y="-8" font-size="6.5" font-weight="900" text-anchor="middle" fill="#6d28d9">ใบอนุญาต</text><text y="2" font-size="6.5" font-weight="900" text-anchor="middle" fill="#6d28d9">ผู้สอบบัญชีภาษีอากร</text><circle cx="20" cy="12" r="4" fill="#dc2626"/></g>', SEAL(146,104,'ต้องมีใบอนุญาต','#6d28d9',-8,72),
  FLOOR('#2e1065',.07), vignette('h2')]+person('M',60,'#7c3aed','#d8a882','relief'))
o+=P('cnfix','[ภาพประกอบนิทาน เย็นที่โต๊ะบัญชี โทนเขียวพีช] แฟ้มเรียงเดือน งบทดลอง นกแก้ว',
 [bg('h3','#dcfce7','#ffedd5','#8a9a7a'), desk(240,134,100,'#15803d'), ''.join(f'<rect x="{212+i*14}" y="76" width="12" height="40" rx="2" fill="{["#86efac","#fde68a","#93c5fd","#fda4af","#c4b5fd"][i]}" stroke="#15803d"/>' for i in range(5)), DOC(300,98,52,30,'งบทดลอง',[],'#16a34a'), MOUSE(96,122,.78),
  FLOOR('#14532d',.06), vignette('h3')]+person('W',292,'#16a34a','#e8b896','think'))
open('/home/claude/work/s689.js','w').write(o)
