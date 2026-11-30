import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bcclock','[ภาพประกอบนิทาน เย็นที่งานวันเกิด โทนชมพูเหลือง] ลูกโป่ง นาฬิกา 18:00 โต๊ะว่างไร้เค้ก',
 [bg('zu1x','#fce7f3','#fef9c3','#a88a9a',wall_tex=False), '<g transform="translate(214 100)">'+''.join(f'<ellipse cx="{-30+i*16}" cy="{-22+(i%2)*6}" rx="8" ry="10" fill="{c}"/><path d="M{-30+i*16} {-12+(i%2)*6}q3 10 0 20" stroke="#94a3b8" fill="none"/>' for i,c in enumerate(['#f472b6','#facc15','#60a5fa','#a78bfa']))+'<rect x="-36" y="16" width="64" height="6" rx="2" fill="#d6a06a"/><ellipse cx="-4" cy="14" rx="14" ry="3" fill="#fff" stroke="#e5e7eb" stroke-dasharray="3 2"/></g>', '<g transform="translate(128 98)"><circle r="18" fill="#fff" stroke="#be185d" stroke-width="3"/><path d="M0 0v12M0 0v-12" stroke="#1f2937" stroke-width="2.4" stroke-linecap="round"/><text y="30" font-size="7" font-weight="900" text-anchor="middle" fill="#be185d">18:00</text></g>',
  FLOOR('#831843',.06), DUST(7,811,'#fff',.5), vignette('zu1x')]+person('W',318,'#db2777','#e8b896','hmm'))
o+=P('bcrefund','[ภาพประกอบนิทาน ค่ำหน้าบ้าน โทนม่วงส้ม] เค้กมาถึง 22:00 แขกกลับหมด',
 [bg('zu2x','#ede9fe','#ffedd5','#8a7aa8'), '<g transform="translate(236 106)"><rect x="-24" y="-6" width="48" height="26" rx="3" fill="#fbcfe8" stroke="#be185d" stroke-width="2"/><path d="M-24 4q8 6 16 0t16 0t16 0" stroke="#fff" stroke-width="3" fill="none"/><rect x="-2" y="-18" width="4" height="12" fill="#fde68a"/><path d="M0 -24q3 3 0 6q-3 -3 0 -6" fill="#f97316"/><rect x="-30" y="-40" width="60" height="14" rx="4" fill="#7c3aed"/><text y="-30" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">มาถึง 22:00</text></g>', SEAL(128,104,'ไม่รับ เลิกสัญญา','#7c3aed',-8,62),
  FLOOR('#3b0764',.07), vignette('zu2x')]+person('M',60,'#7c3aed','#d8a882','cry'))
o+=P('bcorder','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนฟ้าเขียว] เช็กลิสต์สั่งของสำหรับงาน ยีราฟ',
 [bg('zu3x','#e0f2fe','#dcfce7','#7a8aa8'), desk(240,134,100,'#0369a1'), LETTER(204,98,'สั่งของงาน',['เวลาส่ง+งานอะไร','เบอร์คนส่ง','ส่งก่อนงาน 1–2 ชม.'],'#0369a1',84,-2,1,11), GIRAFFE(96,110,.62),
  FLOOR('#0c4a6e',.06), vignette('zu3x')]+person('W',292,'#0284c7','#e8b896','star'))
open('/home/claude/work/s811.js','w').write(o)
