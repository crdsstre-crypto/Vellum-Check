import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('eppost','[ภาพประกอบนิทาน ค่ำในห้องพัก โทนม่วงเทา] โพสต์สาธารณะกล่าวหาหัวหน้า ปุ่มแชร์',
 [bg('zf4','#ede9fe','#e2e8f0','#8a7a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-36" y="-30" width="72" height="60" rx="4" fill="#fff" stroke="#6d28d9" stroke-width="2"/><circle cx="-24" cy="-20" r="5" fill="#c4b5fd"/><rect x="-16" y="-22" width="28" height="4" rx="2" fill="#ddd6fe"/><text x="10" y="-17" font-size="5" font-weight="900" fill="#6d28d9">🌐 สาธารณะ</text><rect x="-30" y="-8" width="60" height="20" rx="2" fill="#fee2e2"/><text y="4" font-size="6" font-weight="900" text-anchor="middle" fill="#b91c1c">หัวหน้าโกงเงินลูกค้า!</text><text x="-20" y="24" font-size="5" font-weight="900" fill="#475569">แชร์ 214</text></g>', SEAL(128,104,'ร้ายแรง?','#6d28d9',-8,50),
  FLOOR('#3b0764',.06), DUST(7,777,'#fff',.5), vignette('zf4')]+person('W',318,'#7c3aed','#e8b896','relief'))
o+=P('epdefame','[ภาพประกอบนิทาน บ่ายที่ออฟฟิศ โทนแดงครีม] หนังสือเลิกจ้าง ตาชั่งความร้ายแรง',
 [bg('zf5','#fee2e2','#fef3c7','#a88a7a'), DOC(236,104,82,44,'หนังสือเลิกจ้าง',[('ไม่จ่ายค่าชดเชย','#b91c1c'),('อ้าง ม.119','#7f1d1d')],'#dc2626'), '<g transform="translate(128 106)"><path d="M0 -24v34M-20 -16l20 -4 20 4" stroke="#b91c1c" stroke-width="3" fill="none"/><path d="M-20 -16l-8 14h16zM20 -12l-8 14h16z" fill="#fecaca" stroke="#b91c1c"/><text x="-20" y="8" font-size="5" font-weight="900" text-anchor="middle" fill="#7f1d1d">ระบาย</text><text x="20" y="12" font-size="5" font-weight="900" text-anchor="middle" fill="#7f1d1d">กล่าวหา</text></g>',
  FLOOR('#7f1d1d',.07), vignette('zf5')]+person('M',60,'#dc2626','#d8a882','sad'))
o+=P('epreport','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวฟ้า] หนังสือร้องเรียนภายใน ลิง',
 [bg('zf6','#dcfce7','#e0f2fe','#8a9a8a'), desk(240,134,100,'#15803d'), DOC(204,104,76,40,'ร้องเรียนภายใน',[('แนบบันทึก+พยาน','#15803d')],'#16a34a'), MONKEY(96,120,.72),
  FLOOR('#14532d',.06), vignette('zf6')]+person('W',292,'#16a34a','#e8b896','firm'))
open('/home/claude/work/s777.js','w').write(o)
