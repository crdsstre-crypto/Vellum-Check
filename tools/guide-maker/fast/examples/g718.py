import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('hrvote','[ภาพประกอบนิทาน เช้าที่ห้องประชุมเจ้าหนี้ โทนฟ้าครีม] ป้ายมติพิเศษ ลูกศรไปศาล',
 [bg('kk1','#e0f2fe','#fef3c7','#7a8aa8',wall_tex=False), '<g transform="translate(214 110)"><rect x="-42" y="-16" width="36" height="28" rx="3" fill="#fff" stroke="#0369a1" stroke-width="2"/><text x="-24" y="2" font-size="6.5" font-weight="900" text-anchor="middle" fill="#0369a1">มติพิเศษ</text><path d="M-2 -2h16l-5 -4M14 -2l-5 4" stroke="#334155" stroke-width="2.4" fill="none"/><path d="M20 12v-22l16 -8 16 8v22z" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/><text x="36" y="6" font-size="6.5" font-weight="900" text-anchor="middle" fill="#334155">ศาล</text></g>', DAYRING(128,98,'7','วัน',.72,'#0369a1',18),
  FLOOR('#0c4a6e',.06), DUST(7,718,'#fff',.5), vignette('kk1')]+person('W',318,'#0284c7','#e8b896','smile'))
o+=P('hrexam','[ภาพประกอบนิทาน บ่ายในห้องพิจารณา โทนเทาส้ม] คอกพยาน ป้ายไต่สวนเปิดเผย',
 [bg('kk2','#e2e8f0','#ffedd5','#8a8a9a'), '<g transform="translate(236 106)"><rect x="-26" y="-6" width="52" height="30" fill="#d6a06a" stroke="#92400e" stroke-width="2"/><path d="M-26 -6h52" stroke="#78350f" stroke-width="3"/><circle cy="-20" r="9" fill="#e8b896"/><rect x="-10" y="-12" width="20" height="10" rx="4" fill="#64748b"/></g>', SEAL(138,104,'ไต่สวนก่อน','#c2410c',-8,64),
  FLOOR('#1e293b',.07), vignette('kk2')]+person('M',60,'#64748b','#d8a882','sleepy'))
o+=P('hrcount','[ภาพประกอบนิทาน เย็นที่โต๊ะนับคะแนน โทนชมพูเขียว] บัตรคะแนน ป้ายคัดค้าน ลิงน้อย',
 [bg('kk3','#fce7f3','#dcfce7','#9a8a8a'), desk(240,134,100,'#be185d'), '<g transform="translate(206 112)">'+''.join(f'<rect x="{-30+i*14}" y="{-14+(i%2)*4}" width="12" height="18" rx="2" fill="#fff" stroke="#be185d"/><path d="M{-27+i*14} {-6+(i%2)*4}l3 3 5 -6" stroke="{"#16a34a" if i!=2 else "#dc2626"}" stroke-width="1.8" fill="none"/>' for i in range(5))+'</g>', MONKEY(96,120,.85),
  FLOOR('#831843',.06), vignette('kk3')]+person('W',292,'#db2777','#e8b896','sad'))
open('/home/claude/work/s718.js','w').write(o)
