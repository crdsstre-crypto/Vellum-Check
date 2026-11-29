import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tdroom','[ภาพประกอบนิทาน เช้าหน้าห้องพัก โทนเทาฟ้า] ประตูห้อง 305 กล่องของ ดอกไม้',
 [bg('zh4','#e2e8f0','#e0f2fe','#7a8a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-22" y="-34" width="44" height="64" rx="2" fill="#a16207" stroke="#78350f" stroke-width="2"/><rect x="-8" y="-28" width="16" height="8" rx="2" fill="#fde68a"/><text y="-22" font-size="6" font-weight="900" text-anchor="middle" fill="#78350f">305</text><circle cx="14" r="2.4" fill="#fde68a"/></g>', '<g transform="translate(128 108)"><rect x="-22" y="-10" width="44" height="26" fill="#d6a06a" stroke="#92400e" stroke-width="2"/><path d="M-22 -10l8 -8h28l8 8" fill="#e7b98a" stroke="#92400e"/><path d="M-6 -20q6 -14 12 0" stroke="#15803d" stroke-width="2" fill="none"/><circle cy="-22" r="4" fill="#f9fafb" stroke="#cbd5e1"/></g>',
  FLOOR('#334155',.06), DUST(7,779,'#fff',.5), vignette('zh4')]+person('W',318,'#475569','#e8b896','sleepy'))
o+=P('tdstuff','[ภาพประกอบนิทาน บ่ายในห้อง โทนเหลืองฟ้า] รายการของในห้อง ใบสรุปเงินประกัน',
 [bg('zh5','#fef9c3','#e0f2fe','#9a9a7a'), LETTER(196,70,'รายการของ',['ทีวี 1 เครื่อง','กระเป๋า 2 ใบ','โน้ตบุ๊ก 1','เงินประกัน 7,000'],'#0369a1',96,2,1,12), SEAL(128,104,'เป็นมรดก','#0369a1',-8,52),
  FLOOR('#0c4a6e',.07), vignette('zh5')]+person('M',60,'#0284c7','#d8a882','sad'))
o+=P('tdhandover','[ภาพประกอบนิทาน เย็นที่ห้อง โทนเขียวชมพู] บันทึกคืนห้อง มิเตอร์ เต่า',
 [bg('zh6','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), DOC(204,104,76,40,'บันทึกคืนห้อง',[('มิเตอร์+รูป+ลงชื่อ','#15803d')],'#16a34a'), TURTLE(96,124,.72),
  FLOOR('#14532d',.06), vignette('zh6')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s779.js','w').write(o)
