import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rsapp','[ภาพประกอบนิทาน ค่ำในห้องนอน โทนชมพูม่วง] แอปหาคู่ หัวใจ โปรไฟล์หล่อเกินจริง',
 [bg('zd4','#fce7f3','#ede9fe','#a88a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-26" y="-34" width="52" height="68" rx="7" fill="#0f172a"/><rect x="-22" y="-28" width="44" height="56" rx="3" fill="#fdf2f8"/><circle cy="-10" r="10" fill="#e8b896"/><path d="M-12 12q0 -12 12 -12t12 12z" fill="#1e3a8a"/><path d="M14 -24c-2 -4 -8 -2 -6 2l6 6 6 -6c2 -4 -4 -6 -6 -2z" fill="#ec4899"/><rect x="-18" y="16" width="36" height="8" rx="3" fill="#fbcfe8"/><text y="22" font-size="5" font-weight="900" text-anchor="middle" fill="#be185d">ไม่เคยวิดีโอคอล</text></g>', SEAL(128,104,'ตัวตนปลอม?','#be185d',-8,54),
  FLOOR('#831843',.06), DUST(7,775,'#fff',.5), vignette('zd4')]+person('W',318,'#db2777','#e8b896','sad'))
o+=P('rstax','[ภาพประกอบนิทาน บ่ายหน้าจอเว็บเทรด โทนแดงเหลือง] กำไรปลอม ป้ายจ่ายภาษีก่อนถอน',
 [bg('zd5','#fee2e2','#fef9c3','#a88a7a'), '<g transform="translate(236 104)"><rect x="-42" y="-28" width="84" height="56" rx="4" fill="#0f172a"/><path d="M-36 14l12 -8 10 4 12 -14 12 6 16 -18" stroke="#4ade80" stroke-width="2.4" fill="none"/><rect x="-30" y="-22" width="60" height="12" rx="3" fill="#dc2626"/><text y="-13.5" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">จ่ายภาษี 60,000 ก่อนถอน</text><text x="22" y="22" font-size="6" font-weight="900" text-anchor="middle" fill="#fde047">+180%</text></g>', SEAL(128,104,'หยุดโอน','#dc2626',-8,50),
  FLOOR('#7f1d1d',.07), vignette('zd5')]+person('M',60,'#dc2626','#d8a882','sleepy'))
o+=P('rscall','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวฟ้า] วิดีโอคอลก่อนเชื่อ เช็กลิสต์ นกแก้ว',
 [bg('zd6','#dcfce7','#e0f2fe','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ก่อนเชื่อ',['วิดีโอคอลสด','ค้นรูปย้อนหลัง','ไม่คุยลงทุน','ไม่โอนให้คนไม่เคยเจอ'],'#15803d',84,-2,1,11), PARROT(96,120,.75),
  FLOOR('#14532d',.06), vignette('zd6')]+person('W',292,'#16a34a','#e8b896','smile'))
open('/home/claude/work/s775.js','w').write(o)
