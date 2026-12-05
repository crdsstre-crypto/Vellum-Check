import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('twdeposit','[ภาพประกอบนิทาน เช้าที่ร้านกาแฟ โทนครีมน้ำตาล] แก้วกาแฟ ซองเงินประกัน 500 กากบาท',
 [bg('za1x','#fef3c7','#ffedd5','#a8987a',wall_tex=False), '<g transform="translate(214 106)"><path d="M-40 -16h22l-3 30h-16z" fill="#fff" stroke="#92400e" stroke-width="2"/><path d="M-18 -8q8 0 8 8t-8 8" stroke="#92400e" stroke-width="2" fill="none"/><path d="M-34 -22q2 -6 0 -10M-26 -22q2 -6 0 -10" stroke="#a8a29e" stroke-width="1.6" fill="none"/><rect x="2" y="-20" width="40" height="26" rx="2" fill="#fde68a" stroke="#a16207"/><text x="22" y="-4" font-size="6.5" font-weight="900" text-anchor="middle" fill="#a16207">ประกัน 500</text><path d="M0 -24l44 34M44 -24l-44 34" stroke="#dc2626" stroke-width="3"/></g>', SEAL(128,104,'อายุ 16','#c2410c',-8,40),
  FLOOR('#78350f',.06), DUST(7,837,'#fff',.5), vignette('za1x')]+person('W',318,'#c2410c','#e8b896','smile'))
o+=P('twbank','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนฟ้าชมพู] สมุดบัญชีชื่อพ่อ ลูกศรเปลี่ยนเป็นบัญชีลูก',
 [bg('zb2x','#e0f2fe','#fce7f3','#7a8aa8'), '<g transform="translate(236 104)"><rect x="-44" y="-20" width="34" height="42" rx="3" fill="#94a3b8"/><text x="-27" y="2" font-size="5.5" font-weight="900" text-anchor="middle" fill="#fff">บัญชีพ่อ</text><path d="M-44 -24l34 50" stroke="#dc2626" stroke-width="3"/><path d="M-6 0h14l-4 -4M8 0l-4 4" stroke="#0369a1" stroke-width="3" fill="none"/><rect x="12" y="-20" width="34" height="42" rx="3" fill="#f472b6"/><text x="29" y="2" font-size="5.5" font-weight="900" text-anchor="middle" fill="#fff">บัญชีลูก</text></g>', SEAL(128,104,'จ่ายเด็กโดยตรง','#be185d',-8,58),
  FLOOR('#831843',.07), vignette('zb2x')]+person('M',60,'#db2777','#d8a882','wink'))
o+=P('twready','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวเหลือง] เช็กลิสต์ก่อนลูกทำงาน แฮมสเตอร์',
 [bg('zc3x','#dcfce7','#fef9c3','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ก่อนลูกทำงาน',['เปิดบัญชีชื่อลูก','เงื่อนไขเป็นข้อความ','เวลาเลิกงาน'],'#15803d',84,-2,1,11), HAMSTER(96,124,.8),
  FLOOR('#14532d',.06), vignette('zc3x')]+person('W',292,'#16a34a','#e8b896','sad'))
open('/home/claude/work/s837.js','w').write(o)
