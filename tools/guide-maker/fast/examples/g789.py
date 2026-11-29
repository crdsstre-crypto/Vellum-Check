import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cbbalcony','[ภาพประกอบนิทาน เช้าระเบียงคอนโด โทนฟ้าชมพู] ตึกคอนโด เสื้อผ้าตากบนราว',
 [bg('zc7','#e0f2fe','#fce7f3','#7a8aa8',wall_tex=False), CONDOTOWER(214,108,'#0284c7','#bae6fd'), '<g transform="translate(128 102)"><path d="M-26 -8h52" stroke="#64748b" stroke-width="2"/>'+''.join(f'<path d="M{-22+i*16} -8l-6 4v16h12v-16z" fill="{c}"/>' for i,c in enumerate(['#f472b6','#facc15','#4ade80']))+'<path d="M-30 14h60v4h-60z" fill="#94a3b8"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,789,'#fff',.5), vignette('zc7')]+person('W',318,'#0284c7','#e8b896','sleepy'))
o+=P('cbletter','[ภาพประกอบนิทาน บ่ายที่ล็อบบี้ โทนเหลืองแดง] จดหมายเตือนนิติ สมุดข้อบังคับ',
 [bg('zc8','#fef9c3','#fee2e2','#a89a7a'), DOC(236,104,84,44,'หนังสือเตือนห้อง 1205',[('ผิดข้อบังคับ','#b91c1c'),('ขอดูข้อที่อ้าง','#15803d')],'#dc2626'), '<g transform="translate(128 104)"><rect x="-18" y="-24" width="36" height="46" rx="3" fill="#7c2d12"/><rect x="-14" y="-20" width="28" height="38" rx="2" fill="#fef3c7"/><text y="-8" font-size="5.5" font-weight="900" text-anchor="middle" fill="#7c2d12">ข้อบังคับ</text><text y="0" font-size="5.5" font-weight="900" text-anchor="middle" fill="#7c2d12">นิติบุคคล</text></g>',
  FLOOR('#7f1d1d',.07), vignette('zc8')]+person('M',60,'#dc2626','#d8a882','star'))
o+=P('cbdryer','[ภาพประกอบนิทาน เย็นในห้อง โทนเขียวครีม] ราวตากผ้าต่ำกว่าราวระเบียง เครื่องอบผ้า เมียร์แคท',
 [bg('zc9','#dcfce7','#fef3c7','#8a9a8a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 110)"><rect x="-34" y="-24" width="30" height="40" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="2"/><circle cx="-19" cy="-2" r="10" fill="#bae6fd" stroke="#64748b" stroke-width="2"/><path d="M4 -4h30" stroke="#15803d" stroke-width="2"/><path d="M8 -4v16M30 -4v16" stroke="#15803d" stroke-width="2"/>'+''.join(f'<path d="M{10+i*7} -4l-2 2v8h6v-8z" fill="{c}"/>' for i,c in enumerate(['#f472b6','#facc15','#60a5fa']))+'<path d="M0 -12h38" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 2"/></g>', MEERKAT(96,122,.72),
  FLOOR('#14532d',.06), vignette('zc9')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s789.js','w').write(o)
