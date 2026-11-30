import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('nhstump','[ภาพประกอบนิทาน เช้าข้างบ้าน โทนเขียวครีม] ตอไม้ข่อยเรียงแนวเขต ที่จอดรถใหม่',
 [bg('zm1x','#dcfce7','#fef3c7','#8a9a7a',wall_tex=False), '<g transform="translate(214 108)">'+''.join(f'<g transform="translate({-40+i*12} 0)"><ellipse cy="6" rx="5" ry="2" fill="#78350f"/><rect x="-4" y="-2" width="8" height="8" fill="#a16207"/><ellipse cy="-2" rx="4" ry="1.6" fill="#fde68a"/></g>' for i in range(5))+'<rect x="20" y="-14" width="26" height="22" rx="2" fill="#cbd5e1"/><rect x="24" y="-8" width="18" height="10" rx="3" fill="#ef4444"/><path d="M-46 14h92" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4 3"/></g>', SEAL(128,104,'ของร่วม','#15803d',-8,42),
  FLOOR('#14532d',.06), DUST(7,829,'#fff',.5), vignette('zm1x')]+person('W',318,'#16a34a','#e8b896','relief'))
o+=P('nhfence','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าส้ม] แบบรั้วใหม่ตามแนวเขต',
 [bg('zm2x','#e0f2fe','#ffedd5','#7a8aa8'), DOC(236,104,84,46,'หนังสือขอทำรั้ว',[('ตัดรั้วต้นไม้แล้ว','#b91c1c'),('ต้องทำรั้วตามแนวเขต','#15803d')],'#0369a1'), '<g transform="translate(128 108)">'+''.join(f'<rect x="{-26+i*12}" y="-18" width="8" height="32" rx="2" fill="#fff" stroke="#0369a1"/>' for i in range(5))+'<path d="M-28 -8h56M-28 6h56" stroke="#0369a1" stroke-width="2"/></g>',
  FLOOR('#0c4a6e',.07), vignette('zm2x')]+person('M',60,'#0284c7','#d8a882','smile'))
o+=P('nhsurvey','[ภาพประกอบนิทาน เย็นที่ระเบียง โทนเหลืองม่วง] เช็กลิสต์ก่อนสร้างรั้ว ลูกเป็ด',
 [bg('zm3x','#fef9c3','#ede9fe','#a8987a'), desk(240,134,100,'#a16207'), LETTER(204,98,'ก่อนสร้างรั้ว',['รังวัดแนวเขต','ตกลงแบบเป็นหนังสือ','ตกลงค่าใช้จ่าย'],'#a16207',84,-2,1,11), DUCKLING(96,126,.85),
  FLOOR('#713f12',.06), vignette('zm3x')]+person('W',292,'#ca8a04','#e8b896','laugh'))
open('/home/claude/work/s829.js','w').write(o)
