import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vfsign','[ภาพประกอบนิทาน บ่ายที่พูลวิลล่า โทนฟ้าครีม] สัญญาเช่าลายเซ็นสี่คน สระ',
 [bg('ze1x','#e0f2fe','#fef3c7','#7a9aa8',wall_tex=False), DOC(214,100,84,46,'สัญญาเช่าวิลล่า',[('ผู้เช่า 4 คนลงชื่อ','#0369a1'),('ค่าเสียหายตามจริง','#b91c1c')],'#0284c7'), '<g transform="translate(128 112)"><rect x="-26" y="-8" width="52" height="20" rx="4" fill="#7dd3fc" stroke="#0369a1" stroke-width="2"/><path d="M-20 0q5 -3 10 0t10 0t10 0t10 0" stroke="#fff" stroke-width="2" fill="none"/><path d="M14 -8l4 6 -3 4" stroke="#b91c1c" stroke-width="2" fill="none"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,821,'#fff',.5), vignette('ze1x')]+person('W',318,'#0284c7','#e8b896','laugh'))
o+=P('vfsplit','[ภาพประกอบนิทาน ค่ำในแชตกลุ่ม โทนส้มม่วง] ค่าซ่อม 32,000 แบ่งสี่ส่วน',
 [bg('ze2x','#ffedd5','#ede9fe','#a8988a'), '<g transform="translate(236 104)"><circle r="26" fill="#fde68a" stroke="#a16207" stroke-width="2"/><path d="M0 -26v52M-26 0h52" stroke="#a16207" stroke-width="2"/>'+''.join(f'<text x="{a}" y="{b}" font-size="6" font-weight="900" text-anchor="middle" fill="#78350f">8,000</text>' for a,b in [(-12,-8),(12,-8),(-12,14),(12,14)])+'<text y="40" font-size="7" font-weight="900" text-anchor="middle" fill="#c2410c">รวม 32,000</text></g>', SEAL(128,104,'ลูกหนี้ร่วม','#c2410c',-8,50),
  FLOOR('#7c2d12',.07), vignette('ze2x')]+person('M',60,'#ea580c','#d8a882','sleepy'))
o+=P('vfcheck','[ภาพประกอบนิทาน เย็นที่ระเบียงวิลล่า โทนเขียวฟ้า] เช็กลิสต์เช็กอิน โลมา',
 [bg('ze3x','#dcfce7','#e0f2fe','#8a9a8a'), desk(240,134,100,'#0f766e'), LETTER(204,98,'เช็กอินกับเพื่อน',['ถ่ายรูปทุกจุด','ตกลงแบ่งค่าเสียหาย','อ่านข้อค่าเสียหาย'],'#0f766e',86,-2,1,11), DOLPHIN(96,118,.85),
  FLOOR('#134e4a',.06), vignette('ze3x')]+person('W',292,'#0d9488','#e8b896','relief'))
open('/home/claude/work/s821.js','w').write(o)
