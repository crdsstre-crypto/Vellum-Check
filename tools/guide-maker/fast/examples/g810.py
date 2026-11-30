import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('garecover','[ภาพประกอบนิทาน ค่ำที่หอพัก โทนม่วงฟ้า] หน้าจอเกม รหัสผ่านถูกเปลี่ยน กุญแจหัก',
 [bg('zt1x','#ede9fe','#e0f2fe','#8a7aa8',wall_tex=False), '<g transform="translate(214 104)"><rect x="-40" y="-28" width="80" height="52" rx="5" fill="#1e1b4b"/><rect x="-35" y="-23" width="70" height="40" rx="2" fill="#312e81"/><text y="-8" font-size="6" font-weight="900" text-anchor="middle" fill="#c4b5fd">รหัสผ่านถูกเปลี่ยน</text><rect x="-22" y="0" width="44" height="9" rx="3" fill="#dc2626"/><text y="6.5" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">ล็อกอินไม่ได้</text><path d="M-8 24h16v6h-16z" fill="#334155"/></g>', SEAL(128,104,'ถูกดึงคืน','#7c3aed',-8,46),
  FLOOR('#1e1b4b',.07), DUST(7,810,'#fff',.5), vignette('zt1x')]+person('W',318,'#7c3aed','#e8b896','laugh'))
o+=P('gaproof','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเหลืองเขียว] แคปโพสต์ขาย สลิป 8,000 อีเมลเปลี่ยนรหัส',
 [bg('zt2x','#fef9c3','#dcfce7','#9a9a7a'), '<g transform="translate(236 104)">'+''.join(f'<rect x="{-40+i*27}" y="{-22+(i%2)*6}" width="24" height="36" rx="3" fill="#fff" stroke="#a16207" stroke-width="1.6"/><text x="{-28+i*27}" y="{-10+(i%2)*6}" font-size="4.6" font-weight="900" text-anchor="middle" fill="#a16207">{t}</text><path d="M{-36+i*27} {0+(i%2)*6}h16M{-36+i*27} {6+(i%2)*6}h12" stroke="#fde68a" stroke-width="2"/>' for i,t in enumerate(['โพสต์ขาย','สลิป 8,000','อีเมลเกม']))+'</g>', FINESLIP(128,104,'แคปไว้','#15803d'),
  FLOOR('#713f12',.07), vignette('zt2x')]+person('M',60,'#ca8a04','#d8a882','think'))
o+=P('gacheck','[ภาพประกอบนิทาน เย็นที่ห้อง โทนเขียวฟ้า] เช็กลิสต์ก่อนซื้อบัญชี ลิง',
 [bg('zt3x','#dcfce7','#e0f2fe','#8a9a8a'), desk(240,134,100,'#0f766e'), LETTER(204,98,'ก่อนซื้อบัญชี',['อ่านข้อตกลงเกม','เปลี่ยนอีเมลกู้คืน','ใช้คนกลาง'],'#0f766e',84,-2,1,11), MONKEY(96,120,.75),
  FLOOR('#134e4a',.06), vignette('zt3x')]+person('W',292,'#0d9488','#e8b896','smile'))
open('/home/claude/work/s810.js','w').write(o)
