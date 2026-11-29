import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('scjewel','[ภาพประกอบนิทาน เช้าที่ร้านจิวเวลรี่ โทนม่วงทอง] แฟ้มภาษีมีกุญแจ ปากที่ถูกปิด',
 [bg('d1','#f3e8ff','#fef9c3','#8a7aa8',wall_tex=False), '<g transform="translate(236 102)"><rect x="-30" y="-28" width="60" height="52" rx="3" fill="#7e22ce"/><rect x="-24" y="-22" width="48" height="12" rx="2" fill="#fff"/><text y="-13" font-size="6.5" font-weight="900" text-anchor="middle" fill="#7e22ce">ข้อมูลผู้เสียภาษี</text><g transform="translate(0 6)"><rect x="-9" y="-2" width="18" height="15" rx="3" fill="#fbbf24" stroke="#92400e"/><path d="M-5 -2v-5a5 5 0 0 1 10 0v5" fill="none" stroke="#92400e" stroke-width="2.4"/></g></g>', '<g transform="translate(146 100)">'+''.join(f'<circle cx="{-12+i*12}" cy="0" r="6" fill="none" stroke="#ca8a04" stroke-width="3"/><circle cx="{-12+i*12}" cy="-6" r="2.4" fill="#a5f3fc"/>' for i in range(3))+'</g>',
  FLOOR('#3b0764',.06), DUST(7,685,'#fff',.5), vignette('d1')]+person('W',318,'#7e22ce','#e8b896','star'))
o+=P('scpublic','[ภาพประกอบนิทาน บ่ายหน้ากระดานประกาศ โทนฟ้าส้ม] ประกาศรายชื่อผู้เสียภาษี 3 ข้อ',
 [bg('d2','#e0f2fe','#ffedd5','#7a8aa8'), '<g transform="translate(236 98)"><rect x="-44" y="-36" width="88" height="68" rx="3" fill="#a16207"/><rect x="-40" y="-32" width="80" height="60" fill="#fff7ed"/><text y="-20" font-size="7" font-weight="900" text-anchor="middle" fill="#c2410c">เปิดเผยได้</text>'+''.join(f'<circle cx="-30" cy="{-8+i*12}" r="4" fill="#c2410c"/><text x="-30" y="{-5.5+i*12}" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">{i+1}</text><rect x="-22" y="{-10+i*12}" width="{54-(i%2)*14}" height="4" rx="2" fill="#fdba74"/>' for i in range(3))+'</g>',
  FLOOR('#7c2d12',.07), vignette('d2')]+person('M',60,'#ea580c','#d8a882','laugh'))
o+=P('scbook','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวพีช] สมุดบัญชีพิเศษ งบดุล เมียร์แคท',
 [bg('d3','#dcfce7','#ffedd5','#8a9a7a'), desk(240,134,100,'#15803d'), LEDGERBOOK(232,96) if 'LEDGERBOOK' in dir() else '', DOC(296,94,56,30,'งบดุล',[],'#16a34a'), LAMB(96,124,.72),
  CHIP(160,84,'ต้องทำตามคำสั่ง','#15803d'), FLOOR('#14532d',.06), vignette('d3')]+person('W',292,'#16a34a','#e8b896','cry'))
open('/home/claude/work/s685.js','w').write(o)
