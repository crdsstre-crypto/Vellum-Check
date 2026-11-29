import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cpbakeshop','[ภาพประกอบนิทาน เช้าที่ร้านอุปกรณ์เบเกอรี่ โทนครีมชมพู] งบกำไรขาดทุน รายได้หักรายจ่าย',
 [bg('f1','#fef3c7','#fce7f3','#9a8a7a',wall_tex=False), BALSHEET(236,98,'#be185d','กำไรสุทธิ'), '<g transform="translate(146 104)"><rect x="-22" y="-20" width="44" height="14" rx="3" fill="#bbf7d0"/><text y="-10" font-size="7" font-weight="900" text-anchor="middle" fill="#15803d">รายได้</text><text y="6" font-size="10" font-weight="900" text-anchor="middle" fill="#be185d">−</text><rect x="-22" y="10" width="44" height="14" rx="3" fill="#fecaca"/><text y="20" font-size="7" font-weight="900" text-anchor="middle" fill="#b91c1c">รายจ่าย</text></g>',
  FLOOR('#831843',.06), DUST(7,687,'#fff',.5), vignette('f1')]+person('W',318,'#db2777','#e8b896','firm'))
o+=P('cpcalendar','[ภาพประกอบนิทาน บ่ายที่โต๊ะบัญชี โทนฟ้าม่วง] รอบบัญชีแรก ส.ค.–ธ.ค. ปฏิทินเปลี่ยนวันปิด',
 [bg('f2','#e0e7ff','#e0f2fe','#7a7aa8'), '<g transform="translate(240 96)"><rect x="-48" y="-10" width="96" height="20" rx="10" fill="#fff" stroke="#4338ca"/>'+''.join(f'<rect x="{-46+i*8}" y="-8" width="7" height="16" rx="2" fill="{"#a5b4fc" if i>=7 else "#e0e7ff"}"/>' for i in range(12))+'<text y="24" font-size="7" font-weight="900" text-anchor="middle" fill="#4338ca">รอบแรก ส.ค.–ธ.ค.</text></g>', DOC(140,96,66,34,'ขอเปลี่ยนวันปิด',[],'#6366f1'),
  FLOOR('#312e81',.07), vignette('f2')]+person('M',60,'#4f46e5','#d8a882','sad'))
o+=P('cpoven','[ภาพประกอบนิทาน เย็นในครัวร้าน โทนส้มเหลือง] เตาอบใหญ่ กราฟค่าเสื่อมทยอย นกแก้ว',
 [bg('f3','#ffedd5','#fef9c3','#9a8a6a'), desk(240,134,100,'#c2410c'), '<g transform="translate(236 92)"><rect x="-24" y="-24" width="48" height="44" rx="4" fill="#94a3b8" stroke="#475569" stroke-width="2"/><rect x="-18" y="-16" width="36" height="22" rx="2" fill="#fbbf24" opacity=".7"/><circle cx="-12" cy="12" r="2.6" fill="#1e293b"/><circle cx="0" cy="12" r="2.6" fill="#1e293b"/></g>', '<g transform="translate(296 104)">'+''.join(f'<rect x="{-14+i*7}" y="{-20+i*5}" width="5" height="{20-i*5}" fill="#fdba74"/>' for i in range(5))+'</g>', PARROT(96,120,.8),
  FLOOR('#7c2d12',.06), vignette('f3')]+person('W',292,'#ea580c','#e8b896','think'))
open('/home/claude/work/s687.js','w').write(o)
