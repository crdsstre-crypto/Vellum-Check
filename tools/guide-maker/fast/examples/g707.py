import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('adsauce','[ภาพประกอบนิทาน เช้าที่ครัวร้านน้ำจิ้ม โทนเขียวเหลือง] ขวดน้ำจิ้มสามขวด ป้ายประกาศสัดส่วน',
 [bg('z1','#dcfce7','#fef9c3','#8a9a7a',wall_tex=False), BOTTLES(222,118), DOC(132,96,58,32,'ประกาศ',[('สัดส่วนสี/กลิ่น','#15803d')],'#16a34a'),
  FLOOR('#14532d',.06), DUST(7,707,'#fff',.5), vignette('z1')]+person('W',318,'#16a34a','#e8b896','hmm'))
o+=P('adfine','[ภาพประกอบนิทาน บ่ายที่โต๊ะผลิต โทนส้มแดง] ช้อนตวงล้น ใบปรับ 20,000',
 [bg('z2','#ffedd5','#fee2e2','#a88a7a'), '<g transform="translate(150 104)"><ellipse rx="16" ry="6" fill="#fde68a" stroke="#a16207"/><path d="M16 0h26" stroke="#a16207" stroke-width="4"/>'+''.join(f'<circle cx="{-8+i*6}" cy="{-6-(i%2)*4}" r="3" fill="#ef4444"/>' for i in range(4))+'</g>', FINESLIP(250,100,'20,000','#c2410c'),
  FLOOR('#7c2d12',.07), vignette('z2')]+person('M',60,'#ea580c','#d8a882','sad'))
o+=P('adcheck','[ภาพประกอบนิทาน เย็นที่โต๊ะบันทึก โทนฟ้าชมพู] ตาชั่งดิจิทัล สมุดบันทึกล็อต ปูน้อย',
 [bg('z3','#e0f2fe','#fce7f3','#7a8aa8'), desk(240,134,100,'#0369a1'), '<g transform="translate(214 114)"><rect x="-22" y="-6" width="44" height="14" rx="3" fill="#cbd5e1" stroke="#334155"/><rect x="-10" y="-2" width="20" height="7" rx="1" fill="#0f172a"/><text y="4" font-size="5.5" font-weight="900" text-anchor="middle" fill="#4ade80">4.0g</text><ellipse cy="-8" rx="16" ry="3" fill="#e2e8f0" stroke="#334155"/></g>', DOC(150,92,48,30,'บันทึกล็อต',[],'#0284c7'), CRAB(96,124,.85),
  FLOOR('#0c4a6e',.06), vignette('z3')]+person('W',292,'#0284c7','#e8b896','star'))
open('/home/claude/work/s707.js','w').write(o)
