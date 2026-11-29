import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('slshop','[ภาพประกอบนิทาน เช้าหน้าห้องแถว โทนเขียวครีม] สัญญาเช่า 3 ปี แสตมป์อากร',
 [bg('l1','#dcfce7','#fef9c3','#7a9a7a',wall_tex=False), SHOPFRONT(186,62,96,'#15803d','ขนมไทย'), STAMPSHEET(140,104,'#16a34a','1'),
  FLOOR('#14532d',.06), DUST(7,668,'#fff',.5), vignette('l1')]+person('W',318,'#16a34a','#e8b896','star'))
o+=P('slsign','[ภาพประกอบนิทาน บ่ายที่โรงทำป้าย โทนส้มฟ้า] ป้ายไฟ สัญญาจ้างกับสัญญากู้ในแผ่นเดียว',
 [bg('l2','#ffedd5','#e0f2fe','#9a8a7a'), '<g transform="translate(240 84)"><rect x="-44" y="-16" width="88" height="32" rx="6" fill="#1e293b"/><text y="6" font-size="12" font-weight="900" text-anchor="middle" fill="#fde047">ขนมไทย</text>'+''.join(f'<circle cx="{-38+i*10}" cy="-12" r="1.6" fill="#fde047"/>' for i in range(9))+'</g>', '<g transform="translate(150 116)"><rect x="-26" y="-22" width="52" height="44" fill="#fff" stroke="#ea580c"/><path d="M-26 0h52" stroke="#ea580c" stroke-dasharray="3 2"/><text y="-8" font-size="6.5" font-weight="900" text-anchor="middle" fill="#ea580c">จ้างทำของ</text><text y="13" font-size="6.5" font-weight="900" text-anchor="middle" fill="#ea580c">กู้ยืม</text><rect x="16" y="-18" width="8" height="10" fill="#16a34a"/><rect x="16" y="4" width="8" height="10" fill="#16a34a"/></g>',
  FLOOR('#7c2d12',.07), vignette('l2')]+person('M',60,'#ea580c','#d8a882','relief'))
o+=P('slmail','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนชมพูม่วง] จดหมายโต้ตอบ ต้นฉบับกับคู่ฉบับ สิงโตน้อย',
 [bg('l3','#fce7f3','#f3e8ff','#9a7a8a'), desk(240,134,100,'#be185d'), DOC(222,84,60,32,'ต้นฉบับ',[('ติดแล้ว','#16a34a')],'#db2777'), DOC(280,94,56,30,'คู่ฉบับ',[],'#94a3b8'), KOALA(96,122,.75),
  CHIP(160,84,'ต้องดูต้นฉบับ','#be185d'), FLOOR('#831843',.06), vignette('l3')]+person('W',292,'#db2777','#e8b896','think'))
open('/home/claude/work/s668.js','w').write(o)
