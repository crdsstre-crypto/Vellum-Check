import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sbgold','[ภาพประกอบนิทาน เช้าที่ร้านทองรับจำนำ โทนทองแดง] ตู้ทอง ตั๋วจำนำ',
 [bg('e1','#fef9c3','#fee2e2','#9a8a6a',wall_tex=False), '<g transform="translate(236 104)"><rect x="-44" y="-30" width="88" height="54" rx="3" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>'+''.join(f'<circle cx="{-30+i*15}" cy="{-12+(i%2)*14}" r="6" fill="none" stroke="#f59e0b" stroke-width="3"/>' for i in range(5))+'</g>', '<g transform="translate(146 100) rotate(-8)"><rect x="-26" y="-14" width="52" height="28" rx="2" fill="#fff" stroke="#dc2626"/><text y="-2" font-size="7" font-weight="900" text-anchor="middle" fill="#dc2626">ตั๋วจำนำ</text><rect x="-18" y="4" width="36" height="3" fill="#fecaca"/></g>',
  FLOOR('#713f12',.06), DUST(7,686,'#fff',.5), vignette('e1')]+person('W',318,'#ca8a04','#e8b896','sleepy'))
o+=P('sbcounter','[ภาพประกอบนิทาน บ่ายที่เคาน์เตอร์สรรพากร โทนฟ้าม่วง] ปฏิทินวันที่ 15 วง 30 วัน',
 [bg('e2','#e0e7ff','#e0f2fe','#7a7aa8'), CALGRID(150,88,'ยื่นทุกเดือน',{15:'#dc2626'},None,'#4338ca',62), DAYRING(250,96,'30','วัน',1,'#4338ca',20), CHIP(250,130,'จดทะเบียน','#4338ca'),
  FLOOR('#312e81',.07), vignette('e2')]+person('M',60,'#4f46e5','#d8a882','sad'))
o+=P('sbledger','[ภาพประกอบนิทาน เย็นที่โต๊ะบัญชี โทนเขียวส้ม] รายงานรายรับแยกสาขา ไม่ถึง 100 บาท',
 [bg('e3','#dcfce7','#ffedd5','#8a9a7a'), desk(240,134,100,'#15803d'), ''.join(f'<g transform="translate({220+i*36} 92)"><rect x="-15" y="-18" width="30" height="36" rx="2" fill="#fff" stroke="#15803d"/><text y="-8" font-size="6.5" font-weight="900" text-anchor="middle" fill="#15803d">สาขา {i+1}</text>'+''.join(f'<rect x="-10" y="{-2+j*6}" width="20" height="2.5" fill="#bbf7d0"/>' for j in range(3))+'</g>' for i in range(2)), FROG(96,124,.72),
  CHIP(160,84,'<100 ไม่ต้องเสีย','#15803d'), FLOOR('#14532d',.06), vignette('e3')]+person('W',292,'#16a34a','#e8b896','shock'))
open('/home/claude/work/s686.js','w').write(o)
