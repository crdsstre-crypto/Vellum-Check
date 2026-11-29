import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wgnephew','[ภาพประกอบนิทาน เช้าที่บ้านน้า โทนพีชเขียว] กรอบรูปครอบครัว ร่างพินัยกรรมมีเครื่องหมายหยุด',
 [bg('zb1','#ffedd5','#dcfce7','#a8988a',wall_tex=False), '<g transform="translate(214 102)"><rect x="-28" y="-26" width="56" height="52" rx="3" fill="#fff" stroke="#c2410c" stroke-width="2"/><text y="-12" font-size="7" font-weight="900" text-anchor="middle" fill="#c2410c">ร่างพินัยกรรม</text><path d="M-20 0h40M-20 8h32" stroke="#fed7aa" stroke-width="3"/><circle cx="18" cy="16" r="10" fill="#dc2626"/><rect x="12" y="14" width="12" height="4" fill="#fff"/></g>', '<g transform="translate(128 100)"><rect x="-22" y="-18" width="44" height="34" rx="2" fill="#fde68a" stroke="#a16207" stroke-width="3"/>'+''.join(f'<circle cx="{-10+i*10}" cy="-4" r="4" fill="#e8b896"/><path d="M{-15+i*10} 12q0 -10 5 -10t5 10z" fill="{c}"/>' for i,c in enumerate(['#ea580c','#16a34a','#0284c7']))+'</g>',
  FLOOR('#7c2d12',.06), DUST(7,753,'#fff',.5), vignette('zb1')]+person('W',318,'#ea580c','#e8b896','sleepy'))
o+=P('wgaccount','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าเหลือง] สมุดบัญชีทรัพย์ของเด็ก รายการรับจ่าย',
 [bg('zb2','#e0f2fe','#fef9c3','#7a8aa8'), LETTER(196,70,'บัญชีทรัพย์ของหลาน',['ที่ดินมรดก 1 แปลง','เงินประกัน 400,000','ค่าเรียน -60,000'],'#0369a1',100,2,1,12), '<g transform="translate(128 104)"><rect x="-18" y="-22" width="36" height="44" rx="3" fill="#0369a1"/><rect x="-14" y="-18" width="28" height="36" rx="2" fill="#e0f2fe"/><path d="M-10 -10h20M-10 -2h20M-10 6h14" stroke="#7dd3fc" stroke-width="2.4"/></g>',
  FLOOR('#0c4a6e',.07), vignette('zb2')]+person('M',60,'#0284c7','#d8a882','hmm'))
o+=P('wgwill','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงชมพู] พินัยกรรมฉบับจริง ตราประทับ ตัวนิ่ม',
 [bg('zb3','#ede9fe','#fce7f3','#8a7aa8'), desk(240,134,100,'#7c3aed'), DOC(204,104,76,40,'พินัยกรรม',[('หลังแถลงการณ์','#7c3aed')],'#6d28d9'), PANGOLIN(96,122,.75),
  FLOOR('#3b0764',.06), vignette('zb3')]+person('W',292,'#7c3aed','#e8b896','sad'))
open('/home/claude/work/s753.js','w').write(o)
