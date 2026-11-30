import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cuceiling','[ภาพประกอบนิทาน เช้าในห้องคอนโด โทนฟ้าเทา] ฝ้าบวม หยดน้ำ ถังรองน้ำ',
 [bg('zi1x','#e0f2fe','#e2e8f0','#7a8a9a',wall_tex=False), '<g transform="translate(214 100)"><path d="M-44 -30h88v8h-88z" fill="#f1f5f9" stroke="#94a3b8"/><path d="M-20 -22q20 16 40 0" fill="#cbd5e1" stroke="#94a3b8"/>'+''.join(f'<path d="M{-6+i*8} {-8+i*6}q-3 5 0 8q3 -3 0 -8" fill="#38bdf8"/>' for i in range(3))+'<path d="M-12 22h24l-3 14h-18z" fill="#64748b"/><ellipse cy="22" rx="12" ry="3" fill="#7dd3fc"/></g>', '<g transform="translate(128 104)"><rect x="-16" y="-26" width="32" height="50" rx="2" fill="#d6a06a" stroke="#92400e" stroke-width="2"/><path d="M0 -26v50" stroke="#92400e"/>'+''.join(f'<circle cx="{-8+i*7}" cy="{-12+i*9}" r="3" fill="#4d7c0f" opacity=".6"/>' for i in range(3))+'</g>',
  FLOOR('#334155',.06), DUST(7,799,'#fff',.5), vignette('zi1x')]+person('W',318,'#0284c7','#e8b896','star'))
o+=P('cuclaim','[ภาพประกอบนิทาน บ่ายที่สำนักงานนิติ โทนเหลืองเขียว] รายงานช่างระบุสาเหตุ ใบเสนอราคา',
 [bg('zi2x','#fef9c3','#dcfce7','#9a9a7a'), DOC(236,104,84,44,'รายงานช่างนิติ',[('ท่อห้อง 1005 รั่ว','#b91c1c'),('ซ่อม 18,400','#15803d')],'#ca8a04'), '<g transform="translate(128 106)"><path d="M-20 -6h18v-8h10v8h12" stroke="#64748b" stroke-width="5" fill="none"/><path d="M8 -6q-2 6 0 10" stroke="#38bdf8" stroke-width="2"/><circle cx="8" cy="8" r="2.5" fill="#38bdf8"/><path d="M-24 14h48" stroke="#94a3b8" stroke-width="3"/></g>',
  FLOOR('#713f12',.07), vignette('zi2x')]+person('M',60,'#ca8a04','#d8a882','laugh'))
o+=P('cuplumb','[ภาพประกอบนิทาน เย็นที่ห้อง โทนชมพูฟ้า] เช็กลิสต์ตรวจท่อ เป็ด',
 [bg('zi3x','#fce7f3','#e0f2fe','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'ป้องกันรั่ว',['ตรวจท่อปีละครั้ง','ปิดวาล์วตอนไม่อยู่','ประกันห้องชุด'],'#be185d',82,-2,1,11), DUCK(96,124,.8),
  FLOOR('#831843',.06), vignette('zi3x')]+person('W',292,'#db2777','#e8b896','wink'))
open('/home/claude/work/s799.js','w').write(o)
