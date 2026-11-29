import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('srtill','[ภาพประกอบนิทาน เช้าที่ร้านอะไหล่ โทนฟ้าเทา] เล่มใบรับ ยางในแขวน',
 [bg('k1','#e0f2fe','#e2e8f0','#7a8aa8',wall_tex=False), RECEIPTBOOK(236,104), '<g transform="translate(146 88)">'+''.join(f'<circle cx="{i*14-14}" r="10" fill="none" stroke="#1e293b" stroke-width="4"/>' for i in range(3))+'<path d="M-30 -14h60" stroke="#64748b" stroke-width="2"/></g>',
  FLOOR('#1e293b',.06), DUST(7,667,'#fff',.5), vignette('k1')]+person('W',318,'#0891b2','#e8b896','laugh'))
o+=P('srbook','[ภาพประกอบนิทาน บ่ายที่โต๊ะแคชเชียร์ โทนเหลืองส้ม] ใบรับรายการครบ 6 ช่อง ตู้เก็บ 5 ปี',
 [bg('k2','#fef9c3','#ffedd5','#9a8a6a'), '<g transform="translate(236 98)"><rect x="-40" y="-36" width="80" height="70" rx="3" fill="#fff" stroke="#ca8a04" stroke-width="2"/>'+''.join(f'<rect x="-32" y="{-26+i*10}" width="8" height="6" rx="1" fill="#22c55e"/><rect x="-20" y="{-26+i*10}" width="{50-(i%2)*14}" height="5" rx="2" fill="#fde68a"/>' for i in range(6))+'</g>', '<g transform="translate(148 108)"><rect x="-20" y="-28" width="40" height="48" rx="2" fill="#a16207"/>'+''.join(f'<rect x="-16" y="{-24+i*15}" width="32" height="12" rx="1" fill="#fde68a"/><circle cy="{-18+i*15}" r="1.6" fill="#78350f"/>' for i in range(3))+'<text y="30" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">5 ปี</text></g>',
  FLOOR('#713f12',.07), vignette('k2')]+person('M',60,'#ca8a04','#d8a882','smile'))
o+=P('srask','[ภาพประกอบนิทาน เย็นที่ร้าน โทนม่วงชมพู] ลูกค้ายื่นมือขอใบรับ ป้ายปรับ 500 สิงโตน้อย',
 [bg('k3','#f3e8ff','#fce7f3','#8a7aa8'), desk(240,134,100,'#7e22ce'), DOC(248,86,74,36,'ใบรับค่าเช่า',[('ติดอากร','#16a34a')],'#a855f7'), FINESLIP(298,112,'500','#7e22ce') if 'FINESLIP' in dir() else '', LIONCUB(96,122,.75),
  FLOOR('#3b0764',.06), vignette('k3')]+person('W',292,'#9333ea','#e8b896','shock'))
open('/home/claude/work/s667.js','w').write(o)
