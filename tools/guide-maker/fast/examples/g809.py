import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cnwall','[ภาพประกอบนิทาน กลางดึกในคอนโด โทนน้ำเงินม่วง] ผนังสั่นด้วยโน้ตเพลง นาฬิกาตีสอง',
 [bg('zs1x','#c7d2fe','#ddd6fe','#5a5a8a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-4" y="-40" width="10" height="80" fill="#e2e8f0" stroke="#94a3b8"/>'+''.join(f'<text x="{-24+i*12}" y="{-14+(i%2)*14}" font-size="13" fill="#7c3aed">♪</text>' for i in range(5))+'<path d="M-30 30q4 -4 0 -8q-4 -4 0 -8" stroke="#a855f7" stroke-width="2" fill="none"/></g>', '<g transform="translate(128 98)"><circle r="18" fill="#fff" stroke="#4338ca" stroke-width="3"/><path d="M0 0v-11M0 0l7 4" stroke="#1e1b4b" stroke-width="2.4" stroke-linecap="round"/><text y="30" font-size="7" font-weight="900" text-anchor="middle" fill="#4338ca">02:00</text></g>',
  FLOOR('#1e1b4b',.08), DUST(7,809,'#fff',.6), vignette('zs1x')]+person('W',318,'#4338ca','#e8b896','smile'))
o+=P('cnlog','[ภาพประกอบนิทาน บ่ายที่ห้อง โทนฟ้าเขียว] บันทึกเสียงพร้อมเวลา 38 คืน',
 [bg('zs2x','#e0f2fe','#dcfce7','#7a8aa8'), DOC(236,104,84,44,'บันทึกเสียงดัง',[('38 คืน ต.ค.–พ.ย.','#0369a1'),('01:00–03:00','#b91c1c')],'#0284c7'), '<g transform="translate(128 106)"><rect x="-14" y="-24" width="28" height="48" rx="5" fill="#0f172a"/><rect x="-10" y="-19" width="20" height="32" rx="2" fill="#e0f2fe"/>'+''.join(f'<rect x="{-8+i*3}" y="{-3-(i*7)%11}" width="2" height="{6+(i*7)%11*2}" fill="#0284c7"/>' for i in range(6))+'<circle cy="18" r="3" fill="#dc2626"/></g>',
  FLOOR('#0c4a6e',.07), vignette('zs2x')]+person('M',60,'#0284c7','#d8a882','star'))
o+=P('cnnext','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนชมพูครีม] เช็กลิสต์ทางที่ถูก ค้างคาวผลไม้',
 [bg('zs3x','#fce7f3','#fef3c7','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'ทางที่ถูก',['แจ้งนิติเป็นหนังสือ','ให้คนกลางคุย','ไม่เคาะห้องตอนดึก'],'#be185d',84,-2,1,11), BAT(96,122,.9),
  FLOOR('#831843',.06), vignette('zs3x')]+person('W',292,'#db2777','#e8b896','firm'))
open('/home/claude/work/s809.js','w').write(o)
