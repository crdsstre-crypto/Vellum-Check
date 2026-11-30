import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('gfchat','[ภาพประกอบนิทาน ค่ำในกลุ่มไลน์ โทนม่วงเขียว] โหลเงินกองกลาง ยอด 86,000 ส่งถึง 10,000',
 [bg('zn1x','#ede9fe','#dcfce7','#8a7aa8',wall_tex=False), '<g transform="translate(214 104)"><path d="M-22 -24h44v6q6 4 6 12v34q0 8 -8 8h-40q-8 0 -8 -8v-34q0 -8 6 -12z" fill="#e0f2fe" stroke="#7c3aed" stroke-width="2"/><rect x="-24" y="-30" width="48" height="8" rx="2" fill="#7c3aed"/><path d="M-24 14h48v14q0 8 -8 8h-32q-8 0 -8 -8z" fill="#86efac"/><text y="4" font-size="6.5" font-weight="900" text-anchor="middle" fill="#7c3aed">86,000</text><text y="46" font-size="6" font-weight="900" text-anchor="middle" fill="#b91c1c">ถึงมือ 10,000</text></g>', SEAL(128,104,'ยักยอก?','#7c3aed',-8,46),
  FLOOR('#3b0764',.07), DUST(7,830,'#fff',.5), vignette('zn1x')]+person('W',318,'#7c3aed','#e8b896','cry'))
o+=P('gftable','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าครีม] ตารางสลิปสมาชิก 41 คน',
 [bg('zn2x','#e0f2fe','#fef3c7','#7a8aa8'), '<g transform="translate(236 104)"><rect x="-44" y="-28" width="88" height="56" rx="3" fill="#fff" stroke="#0369a1" stroke-width="2"/><rect x="-44" y="-28" width="88" height="10" fill="#0369a1"/><text y="-21" font-size="5.5" font-weight="900" text-anchor="middle" fill="#fff">สลิปสมาชิก 41 คน</text>'+''.join(f'<path d="M-40 {-12+i*8}h80" stroke="#bae6fd" stroke-width="1"/><text x="-36" y="{-6+i*8}" font-size="4.5" fill="#0369a1">{i+1}.</text><text x="36" y="{-6+i*8}" font-size="4.5" text-anchor="end" fill="#0369a1">{[2000,1500,3000,2000,1000][i]:,}</text>' for i in range(5))+'</g>', FINESLIP(128,104,'รวมหลักฐาน','#0369a1'),
  FLOOR('#0c4a6e',.07), vignette('zn2x')]+person('M',60,'#0284c7','#d8a882','think'))
o+=P('gfsafe','[ภาพประกอบนิทาน เย็นที่บ้าน โทนชมพูเขียว] เช็กลิสต์ระดมเงิน ลูกช้าง',
 [bg('zn3x','#fce7f3','#dcfce7','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'ระดมเงินปลอดภัย',['โอนตรงผู้รับ','ผู้ตรวจ 2 คน','ลงยอดทุกวัน'],'#be185d',86,-2,1,11), ELEPHANT(96,120,.8),
  FLOOR('#831843',.06), vignette('zn3x')]+person('W',292,'#db2777','#e8b896','star'))
open('/home/claude/work/s830.js','w').write(o)
