import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('pbcourt','[ภาพประกอบนิทาน เช้าหน้าห้องพิจารณา โทนม่วงเทา] ป้ายพิจารณาลับ ประตูปิด',
 [bg('zs1','#ede9fe','#e2e8f0','#8a7a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-26" y="-30" width="52" height="60" rx="3" fill="#a16207" stroke="#78350f" stroke-width="2"/><rect x="-22" y="-26" width="20" height="52" fill="#b45309"/><rect x="2" y="-26" width="20" height="52" fill="#b45309"/><circle cx="-4" r="2.4" fill="#fde68a"/><circle cx="4" r="2.4" fill="#fde68a"/><rect x="-24" y="-44" width="48" height="12" rx="3" fill="#dc2626"/><text y="-35.5" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">พิจารณาลับ</text></g>', SEAL(128,104,'ห้ามเผยแพร่','#7c3aed',-8,58),
  FLOOR('#3b0764',.06), DUST(7,750,'#fff',.5), vignette('zs1')]+person('W',318,'#7c3aed','#e8b896','laugh'))
o+=P('pbadmin','[ภาพประกอบนิทาน บ่ายที่โต๊ะแอดมิน โทนฟ้าแดง] หน้าเพจข่าวโพสต์เอกสารคดี',
 [bg('zs2','#e0f2fe','#fee2e2','#7a8aa8'), '<g transform="translate(236 104)"><rect x="-36" y="-30" width="72" height="60" rx="4" fill="#fff" stroke="#0369a1" stroke-width="2"/><rect x="-36" y="-30" width="72" height="12" rx="4" fill="#0369a1"/><text y="-21" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fff">เพจข่าวท้องถิ่น</text><rect x="-30" y="-12" width="40" height="30" fill="#f1f5f9" stroke="#94a3b8"/><path d="M-26 -4h30M-26 2h26M-26 8h30" stroke="#cbd5e1" stroke-width="2"/><rect x="-32" y="0" width="44" height="8" fill="#dc2626" opacity=".85" transform="rotate(-10 -10 4)"/><text x="22" y="4" font-size="6" font-weight="900" text-anchor="middle" fill="#dc2626">แชร์ 2K</text></g>', SEAL(128,104,'อ้างไม่รู้ไม่ได้','#dc2626',-8,64),
  FLOOR('#0c4a6e',.07), vignette('zs2')]+person('M',60,'#0284c7','#d8a882','sad'))
o+=P('pbshare','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวเหลือง] นิ้วหยุดก่อนกดแชร์ เช็กลิสต์ แรคคูน',
 [bg('zs3','#dcfce7','#fef9c3','#8a9a7a'), desk(240,134,100,'#15803d'), LETTER(196,82,'ก่อนแชร์',['มีเอกสารคดี?','ระบุตัวเด็ก?','ศาลสั่งลับ?','แหล่งข่าว?'],'#15803d',92,-2,1,11), RACCOON(96,122,.75),
  FLOOR('#14532d',.06), vignette('zs3')]+person('W',292,'#16a34a','#e8b896','shock'))
open('/home/claude/work/s750.js','w').write(o)
