import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vbsign','[ภาพประกอบนิทาน เช้าหน้าร้านชาไข่มุก โทนชมพูครีม] ป้ายชื่อร้านเก่าถูกเปลี่ยน ใบทะเบียน VAT วง 15 วัน',
 [bg('a1','#fce7f3','#fef9c3','#9a7a8a',wall_tex=False), VATCERT(236,100,'ใบทะเบียน VAT','#be185d'), '<g transform="translate(140 84) rotate(-6)"><rect x="-30" y="-10" width="60" height="20" rx="4" fill="#f9a8d4" stroke="#be185d"/><text y="4" font-size="7" font-weight="900" text-anchor="middle" fill="#831843">ชื่อร้านใหม่</text></g>',
  DAYRING(150,122,'15','วัน',.5,'#be185d',16), FLOOR('#831843',.06), DUST(7,657,'#fff',.5), vignette('a1')]+person('W',318,'#db2777','#e8b896','think'))
o+=P('vbmall','[ภาพประกอบนิทาน บ่ายในห้าง โทนฟ้าม่วง] สาขาใหม่ในห้าง ปฏิทินก่อนเปิด 15 วัน',
 [bg('a2','#e0e7ff','#e0f2fe','#7a7aa8'), SHOPFRONT(196,66,96,'#4f46e5','สาขาใหม่'), CALGRID(140,92,'เปิดสาขา',{15:'#dc2626',30:'#16a34a'},None,'#4338ca',62) if 'CALGRID' in dir() else '',
  FLOOR('#312e81',.07), vignette('a2')]+person('M',60,'#4f46e5','#d8a882','shock'))
o+=P('vbmove','[ภาพประกอบนิทาน เย็นหน้าตึกใหม่ โทนเขียวพีช] กล่องย้ายร้าน ลูกศรจากร้านเก่าไปใหม่ หมีน้อย',
 [bg('a3','#dcfce7','#ffedd5','#8a9a7a'), ''.join(f'<rect x="{214+i*24}" y="{108-(i%2)*14}" width="22" height="18" rx="2" fill="#d6a76a" stroke="#92400e"/>' for i in range(3)), '<path d="M206 80h70l-8 -6M276 80l-8 6" stroke="#15803d" stroke-width="3" fill="none"/>', BEAR(96,122,.75),
  CHIP(170,86,'แจ้งทั้งสองที่','#15803d'), FLOOR('#14532d',.06), vignette('a3')]+person('W',292,'#16a34a','#e8b896','hmm'))
open('/home/claude/work/s657.js','w').write(o)
