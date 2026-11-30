import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('nsmeasure','[ภาพประกอบนิทาน เช้าข้างรั้ว โทนเขียวน้ำตาล] ตลับเมตร บ่อเกรอะห่างรั้ว 80 ซม.',
 [bg('zc1x','#dcfce7','#fef3c7','#8a9a7a',wall_tex=False), '<g transform="translate(214 108)">'+''.join(f'<rect x="{-44+i*12}" y="-34" width="8" height="40" rx="2" fill="#fef3c7" stroke="#a16207"/>' for i in range(3))+'<path d="M-46 -20h36M-46 -6h36" stroke="#a16207" stroke-width="2"/><ellipse cx="22" cy="0" rx="18" ry="7" fill="#57534e"/><ellipse cx="22" cy="-2" rx="14" ry="4" fill="#78716c"/><path d="M-12 14h30" stroke="#facc15" stroke-width="5"/><text x="3" y="26" font-size="7" font-weight="900" text-anchor="middle" fill="#b91c1c">80 ซม. &lt; 2 ม.</text></g>', SEAL(128,104,'ห่าง 2 เมตร','#15803d',-8,52),
  FLOOR('#14532d',.06), DUST(7,819,'#fff',.5), vignette('zc1x')]+person('W',318,'#16a34a','#e8b896','sad'))
o+=P('nsseep','[ภาพประกอบนิทาน บ่ายหลังฝน โทนเทาฟ้า] น้ำซึมเข้าสนาม ดินริมรั้วทรุด',
 [bg('zc2x','#e2e8f0','#e0f2fe','#7a8a9a'), '<g transform="translate(236 108)"><path d="M-44 0h88v20h-88z" fill="#86efac"/><path d="M-10 0q10 6 20 0q12 4 24 -2" fill="#a3a3a3" opacity=".7"/><ellipse cx="18" cy="8" rx="16" ry="4" fill="#a8a29e" opacity=".8"/><path d="M-44 0l10 8 6 -4 8 6" stroke="#78350f" stroke-width="2.4" fill="none"/>'+''.join(f'<path d="M{-30+i*14} -24q-3 5 0 8q3 -3 0 -8" fill="#7dd3fc"/>' for i in range(5))+'</g>', SEAL(128,104,'น้ำโสโครกซึม','#475569',-8,58),
  FLOOR('#1e293b',.07), vignette('zc2x')]+person('M',60,'#475569','#d8a882','wink'))
o+=P('nsnext','[ภาพประกอบนิทาน เย็นที่ระเบียง โทนส้มเขียว] เช็กลิสต์หลักฐาน กบ',
 [bg('zc3x','#ffedd5','#dcfce7','#a8987a'), desk(240,134,100,'#c2410c'), LETTER(204,98,'หลักฐาน',['รูปวัดระยะ','รูปน้ำขังดินทรุด','แจ้งเทศบาล'],'#c2410c',82,-2,1,11), FROG(96,124,.8),
  FLOOR('#7c2d12',.06), vignette('zc3x')]+person('W',292,'#ea580c','#e8b896','firm'))
open('/home/claude/work/s819.js','w').write(o)
