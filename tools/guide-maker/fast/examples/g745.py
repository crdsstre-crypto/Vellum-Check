import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('fmlive','[ภาพประกอบนิทาน ค่ำที่บ้านคุณยาย โทนม่วงส้ม] มือถือไลฟ์คนห่มจีวรขอบริจาค',
 [bg('zn1','#ede9fe','#ffedd5','#8a7aa8',wall_tex=False), '<g transform="translate(214 104)"><rect x="-26" y="-34" width="52" height="68" rx="7" fill="#0f172a"/><rect x="-22" y="-28" width="44" height="56" rx="3" fill="#fef3c7"/><circle cy="-8" r="8" fill="#e8b896"/><path d="M-14 16q0 -18 14 -18q14 0 14 18z" fill="#f97316"/><path d="M-10 0l20 16" stroke="#ea580c" stroke-width="3"/><rect x="-20" y="-26" width="16" height="7" rx="2" fill="#dc2626"/><text x="-12" y="-21" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">LIVE</text><rect x="-18" y="18" width="36" height="7" rx="3" fill="#fde68a"/><text y="23.5" font-size="5" font-weight="900" text-anchor="middle" fill="#a16207">ร่วมบุญสร้างวิหาร</text></g>', SEAL(130,104,'แต่งกายโดยมิชอบ','#7c3aed',-8,70),
  FLOOR('#3b0764',.06), DUST(7,745,'#fff',.5), vignette('zn1')]+person('W',318,'#7c3aed','#e8b896','sad'))
o+=P('fmslip','[ภาพประกอบนิทาน บ่ายที่ธนาคาร โทนฟ้าแดง] สลิปโอนไปบัญชีชื่อบุคคล',
 [bg('zn2','#e0f2fe','#fee2e2','#7a8aa8'), '<g transform="translate(236 104)"><rect x="-28" y="-28" width="56" height="56" rx="4" fill="#fff" stroke="#0369a1" stroke-width="2"/><rect x="-28" y="-28" width="56" height="12" rx="4" fill="#0369a1"/><text y="-19" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">โอนสำเร็จ</text><text y="-2" font-size="6" font-weight="900" text-anchor="middle" fill="#334155">ถึง นาย ก.</text><text y="8" font-size="5.5" text-anchor="middle" fill="#dc2626" font-weight="900">ไม่ใช่ชื่อวัด!</text><text y="20" font-size="8" font-weight="900" text-anchor="middle" fill="#0369a1">5,000.-</text></g>', SEAL(130,104,'ฉ้อโกงประชาชน','#dc2626',-8,66),
  FLOOR('#0c4a6e',.07), vignette('zn2')]+person('M',60,'#0284c7','#d8a882','shock'))
o+=P('fmcheck','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวเหลือง] เช็กลิสต์ตรวจวัด นกฮูก',
 [bg('zn3','#dcfce7','#fef9c3','#8a9a7a'), desk(240,134,100,'#15803d'), LETTER(196,82,'ตรวจก่อนโอน',['บัญชีชื่อวัด','โทรถามวัด','เพจไม่ใหม่','ไม่เร่งโอน'],'#15803d',92,-2,1,11), OWL(96,120,.8),
  FLOOR('#14532d',.06), vignette('zn3')]+person('W',292,'#16a34a','#e8b896','star'))
open('/home/claude/work/s745.js','w').write(o)
