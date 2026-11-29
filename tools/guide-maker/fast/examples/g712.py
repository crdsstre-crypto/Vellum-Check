import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('pdcamp','[ภาพประกอบนิทาน เช้าที่ร้านอุปกรณ์แคมป์ โทนเขียวส้ม] เตาพับ จดหมายแจ้งคำขอสิทธิบัตร',
 [bg('ee1','#dcfce7','#ffedd5','#8a9a7a',wall_tex=False), '<g transform="translate(222 114)"><rect x="-26" y="-4" width="52" height="10" rx="2" fill="#64748b"/><path d="M-20 -4l-6 18M20 -4l6 18" stroke="#334155" stroke-width="3"/><circle cy="-8" r="9" fill="none" stroke="#f97316" stroke-width="3"/><path d="M-4 -18q4 -8 0 -14M4 -18q4 -8 0 -14" stroke="#fb923c" stroke-width="2" fill="none"/></g>', ENVFLY(140,98) if False else DOC(134,96,60,34,'แจ้งคำขอ',[('ประกาศโฆษณาแล้ว','#c2410c')],'#ea580c'),
  FLOOR('#14532d',.06), DUST(7,712,'#fff',.5), vignette('ee1')]+person('W',318,'#16a34a','#e8b896','cry'))
o+=P('pdclaim','[ภาพประกอบนิทาน บ่ายที่โต๊ะทนาย โทนม่วงฟ้า] ข้อถือสิทธิ วงขอบเขตคลุมรูปทรงคล้าย',
 [bg('ee2','#ede9fe','#e0f2fe','#8a7aa8'), '<g transform="translate(236 98)"><ellipse rx="44" ry="30" fill="#c4b5fd" opacity=".45" stroke="#6d28d9" stroke-dasharray="4 3"/><rect x="-26" y="-10" width="22" height="18" rx="3" fill="#fff" stroke="#6d28d9"/><text x="-15" y="3" font-size="6" font-weight="900" text-anchor="middle" fill="#6d28d9">ต้นแบบ</text><rect x="6" y="-8" width="22" height="16" rx="6" fill="#fff" stroke="#6d28d9"/><text x="17" y="3" font-size="6" font-weight="900" text-anchor="middle" fill="#6d28d9">คล้าย</text></g>', SEAL(140,104,'ข้อถือสิทธิ','#6d28d9',-8,62),
  FLOOR('#3b0764',.07), vignette('ee2')]+person('M',60,'#7c3aed','#d8a882','think'))
o+=P('pdreply','[ภาพประกอบนิทาน เย็นที่โต๊ะเจ้าของร้าน โทนเหลืองฟ้า] ตารางเทียบองค์ประกอบ ลิงน้อย',
 [bg('ee3','#fef9c3','#e0f2fe','#9a9a8a'), desk(240,134,100,'#0369a1'), '<g transform="translate(206 112)"><rect x="-34" y="-22" width="68" height="44" rx="3" fill="#fff" stroke="#0369a1" stroke-width="2"/><path d="M-34 -10h68M-34 2h68M-34 14h68M-8 -22v44M14 -22v44" stroke="#93c5fd"/><text x="-21" y="-13" font-size="5.5" font-weight="900" text-anchor="middle" fill="#0369a1">ข้อถือ</text><text x="3" y="-13" font-size="5.5" font-weight="900" text-anchor="middle" fill="#0369a1">ของเรา</text><text x="24" y="-13" font-size="5.5" font-weight="900" text-anchor="middle" fill="#0369a1">เหมือน?</text></g>', MONKEY(96,120,.85),
  FLOOR('#0c4a6e',.06), vignette('ee3')]+person('W',292,'#0284c7','#e8b896','sad'))
open('/home/claude/work/s712.js','w').write(o)
