import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('mdkitchen','[ภาพประกอบนิทาน เช้าในครัวบ้าน โทนเหลืองเขียว] ผ้ากันเปื้อน ไม้กวาด ปฏิทินวันจ่ายเงินเดือน',
 [bg('zp4','#fef9c3','#dcfce7','#9a9a7a',wall_tex=False), CALGRID(214,92,'ค่าจ้าง',{30:'#16a34a'},None,'#a16207',70), '<g transform="translate(126 106)"><path d="M-14 -22h28l4 10 -4 30h-28l-4 -30z" fill="#fbcfe8" stroke="#be185d" stroke-width="2"/><path d="M-14 -22q14 -10 28 0" stroke="#be185d" stroke-width="2" fill="none"/><rect x="-8" y="-2" width="16" height="10" rx="2" fill="#fff" stroke="#be185d"/><path d="M28 -26l-6 46" stroke="#92400e" stroke-width="3"/><path d="M16 18l6 6 10 -4z" fill="#fde047"/></g>',
  FLOOR('#713f12',.06), DUST(7,767,'#fff',.5), vignette('zp4')]+person('W',318,'#ca8a04','#e8b896','firm'))
o+=P('mdnotice','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าชมพู] ไทม์ไลน์บอกก่อนงวดจ่าย มีผลงวดถัดไป',
 [bg('zp5','#e0f2fe','#fce7f3','#7a8aa8'), '<g transform="translate(236 104)"><path d="M-42 6h84" stroke="#0369a1" stroke-width="3"/>'+''.join(f'<circle cx="{x}" cy="6" r="6" fill="{c}"/><text x="{x}" y="-6" font-size="5.5" font-weight="900" text-anchor="middle" fill="#0369a1">{t}</text>' for x,c,t in [(-34,'#f59e0b','แจ้ง 30 พ.ย.'),(0,'#0284c7','จ่าย 30 พ.ย.'),(34,'#dc2626','สิ้นสุด 31 ธ.ค.')])+'<path d="M-34 16q34 16 68 0" stroke="#dc2626" stroke-width="2" fill="none" stroke-dasharray="4 3"/></g>', SEAL(128,104,'บอกล่วงหน้า','#0369a1',-8,56),
  FLOOR('#0c4a6e',.07), vignette('zp5')]+person('M',60,'#0284c7','#d8a882','sad'))
o+=P('mdrights','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงส้ม] บันทึกการจ้าง กระเป๋าเดินทาง หมีน้อย',
 [bg('zp6','#ede9fe','#ffedd5','#8a7aa8'), desk(240,134,100,'#7c3aed'), DOC(204,104,76,40,'บันทึกการจ้าง',[('ค่าจ้าง วันหยุด ที่พัก','#7c3aed')],'#6d28d9'), BEAR(96,120,.7),
  FLOOR('#3b0764',.06), vignette('zp6')]+person('W',292,'#7c3aed','#e8b896','wink'))
open('/home/claude/work/s767.js','w').write(o)
