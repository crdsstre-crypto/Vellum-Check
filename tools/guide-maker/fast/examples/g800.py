import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ffclip','[ภาพประกอบนิทาน ค่ำที่บ้านครู โทนม่วงชมพู] คลิปรีวิวปลอมหน้าครู เส้นตัดต่อ',
 [bg('zj1x','#ede9fe','#fce7f3','#8a7aa8',wall_tex=False), '<g transform="translate(214 104)"><rect x="-26" y="-34" width="52" height="68" rx="7" fill="#0f172a"/><rect x="-22" y="-28" width="44" height="56" rx="3" fill="#fdf2f8"/><circle cy="-10" r="10" fill="#e8b896"/><path d="M-12 -18q12 -10 24 0" stroke="#3b0764" stroke-width="4" fill="none"/><path d="M-14 -14l28 10" stroke="#a855f7" stroke-width="1.4" stroke-dasharray="3 2"/><rect x="-16" y="6" width="32" height="10" rx="3" fill="#f472b6"/><text y="13" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">ยาลดน้ำหนัก!</text><text y="24" font-size="4.6" font-weight="900" text-anchor="middle" fill="#7c3aed">AI ตัดต่อ</text></g>', SEAL(128,104,'ไม่ใช่ฉัน!','#7c3aed',-8,50),
  FLOOR('#3b0764',.06), DUST(7,800,'#fff',.5), vignette('zj1x')]+person('W',318,'#7c3aed','#e8b896','sleepy'))
o+=P('ffreport','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าเหลือง] หน้าจอเก็บหลักฐาน ปุ่มรายงาน โพสต์ชี้แจง',
 [bg('zj2x','#e0f2fe','#fef9c3','#7a8aa8'), '<g transform="translate(236 104)">'+''.join(f'<rect x="{-38+i*20}" y="{-24+i*3}" width="18" height="30" rx="3" fill="#fff" stroke="#0369a1"/><rect x="{-35+i*20}" y="{-20+i*3}" width="12" height="9" fill="#bae6fd"/>' for i in range(3))+'<rect x="-30" y="16" width="60" height="12" rx="4" fill="#dc2626"/><text y="24.5" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">รายงานโพสต์</text></g>', FINESLIP(128,104,'เก็บลิงก์','#0369a1'),
  FLOOR('#0c4a6e',.07), vignette('zj2x')]+person('M',60,'#0284c7','#d8a882','smile'))
o+=P('ffwatch','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวส้ม] ช่องค้นชื่อตัวเอง กิ้งก่าเปลี่ยนสี',
 [bg('zj3x','#dcfce7','#ffedd5','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 112)"><rect x="-36" y="-20" width="70" height="16" rx="8" fill="#fff" stroke="#15803d" stroke-width="2"/><text x="-4" y="-9" font-size="6" font-weight="900" text-anchor="middle" fill="#15803d">ชื่อ-นามสกุลของเรา</text><circle cx="26" cy="-12" r="4" fill="none" stroke="#15803d" stroke-width="2"/><path d="M29 -9l4 4" stroke="#15803d" stroke-width="2"/><path d="M-30 6h60M-30 14h46" stroke="#bbf7d0" stroke-width="3"/></g>', CHAMELEON(96,118,.85),
  FLOOR('#14532d',.06), vignette('zj3x')]+person('W',292,'#16a34a','#e8b896','relief'))
open('/home/claude/work/s800.js','w').write(o)
