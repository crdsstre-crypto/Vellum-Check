import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bksurvey','[ภาพประกอบนิทาน เช้าหลังบ้าน โทนเขียวครีม] หมุดรังวัด เส้นแนวเขต ครัวล้ำ 1 เมตร',
 [bg('zn1x','#dcfce7','#fef3c7','#8a9a7a',wall_tex=False), '<g transform="translate(214 106)"><rect x="-44" y="-22" width="56" height="40" fill="#fde68a" stroke="#a16207" stroke-width="2"/><path d="M-44 -22l28 -16 28 16" fill="#f87171"/><rect x="12" y="-10" width="26" height="28" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/><path d="M24 -34v60" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="4 3"/><path d="M24 22h14" stroke="#dc2626" stroke-width="2"/><text x="31" y="32" font-size="6" font-weight="900" text-anchor="middle" fill="#dc2626">1 ม.</text><path d="M24 -36l-3 -6h6z" fill="#dc2626"/></g>', SEAL(128,104,'รุกล้ำ','#15803d',-8,44),
  FLOOR('#14532d',.06), DUST(7,804,'#fff',.5), vignette('zn1x')]+person('W',318,'#16a34a','#e8b896','firm'))
o+=P('bktalk','[ภาพประกอบนิทาน บ่ายที่รั้ว โทนฟ้าชมพู] ข้อความเพื่อนบ้าน ขอรังวัดร่วม',
 [bg('zn2x','#e0f2fe','#fce7f3','#7a8aa8'), CHAT(198,62,[('l','รื้อภายใน 30 วัน'),('r','ขอรังวัดร่วมก่อนครับ'),('r','คุยค่าใช้ที่ดินได้')],84,92,'#0369a1'), '<g transform="translate(128 110)">'+''.join(f'<rect x="{-30+i*12}" y="-18" width="8" height="34" rx="2" fill="#fef3c7" stroke="#a16207"/>' for i in range(5))+'<path d="M-32 -8h60M-32 6h60" stroke="#a16207" stroke-width="2"/></g>',
  FLOOR('#0c4a6e',.07), vignette('zn2x')]+person('M',60,'#0284c7','#d8a882','relief'))
o+=P('bkbuy','[ภาพประกอบนิทาน เย็นที่บ้านใหม่ โทนส้มเขียว] เช็กลิสต์ก่อนซื้อบ้าน ตัวนิ่ม',
 [bg('zn3x','#ffedd5','#dcfce7','#a8987a'), desk(240,134,100,'#c2410c'), LETTER(204,98,'ก่อนซื้อบ้าน',['รังวัดก่อนโอน','ขอแบบต่อเติม','ถามแนวเขต'],'#c2410c',82,-2,1,11), PANGOLIN(96,124,.75),
  FLOOR('#7c2d12',.06), vignette('zn3x')]+person('W',292,'#ea580c','#e8b896','star'))
open('/home/claude/work/s804.js','w').write(o)
