import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('olgame','[ภาพประกอบนิทาน ค่ำในห้องลูก โทนม่วงฟ้า] แท็บเล็ตเกม แชตจากบัญชีแปลกหน้า เงา',
 [bg('zd1','#ede9fe','#e0f2fe','#8a7aa8',wall_tex=False), '<g transform="translate(214 104)"><rect x="-38" y="-26" width="76" height="52" rx="6" fill="#0f172a"/><rect x="-34" y="-22" width="68" height="44" rx="3" fill="#312e81"/><path d="M-26 10l8 -10 8 6 10 -14 12 18z" fill="#4f46e5"/><rect x="2" y="-18" width="30" height="20" rx="3" fill="#fff"/><text x="17" y="-10" font-size="5" font-weight="900" text-anchor="middle" fill="#dc2626">อย่าบอกแม่นะ</text><text x="17" y="-3" font-size="5" font-weight="900" text-anchor="middle" fill="#334155">ส่งค่ารถให้</text></g>', SEAL(128,104,'สัญญาณอันตราย','#7c3aed',-8,64),
  FLOOR('#312e81',.06), DUST(7,755,'#fff',.5), vignette('zd1')]+person('W',318,'#7c3aed','#e8b896','sleepy'))
o+=P('olstop','[ภาพประกอบนิทาน บ่ายที่สถานีตำรวจ โทนฟ้าเหลือง] แฟ้มภาพหน้าจอ สลิป ป้ายตำรวจ',
 [bg('zd2','#e0f2fe','#fef9c3','#7a8aa8'), '<g transform="translate(236 104)">'+''.join(f'<rect x="{-34+i*22}" y="{-22+i*3}" width="20" height="34" rx="3" fill="#fff" stroke="#0369a1"/><rect x="{-31+i*22}" y="{-18+i*3}" width="14" height="10" fill="#bae6fd"/>' for i in range(3))+'<rect x="-30" y="20" width="60" height="10" rx="3" fill="#0369a1"/><text y="27.5" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">หลักฐาน+สลิป</text></g>', '<g transform="translate(128 104)"><path d="M0 -20l16 6v12q0 14 -16 20q-16 -6 -16 -20v-12z" fill="#1d4ed8" stroke="#1e3a8a" stroke-width="2"/><path d="M0 -10l3 6h6l-5 4 2 6 -6 -4 -6 4 2 -6 -5 -4h6z" fill="#facc15"/></g>',
  FLOOR('#0c4a6e',.07), vignette('zd2')]+person('M',60,'#0284c7','#d8a882','smile'))
o+=P('olhome','[ภาพประกอบนิทาน เย็นที่โต๊ะครอบครัว โทนส้มเขียว] กติกาออนไลน์ในบ้าน เพนกวิน',
 [bg('zd3','#ffedd5','#dcfce7','#a8988a'), desk(240,134,100,'#c2410c'), LETTER(204,98,'กติกาบ้านเรา',['นัดเพื่อนออนไลน์ต้องบอก','ไม่รับเงินคนแปลกหน้า','เล่าได้ไม่โดนดุ'],'#c2410c',86,-2,1,12), PENGUIN(96,122,.78),
  FLOOR('#7c2d12',.06), vignette('zd3')]+person('W',292,'#ea580c','#e8b896','cry'))
open('/home/claude/work/s755.js','w').write(o)
