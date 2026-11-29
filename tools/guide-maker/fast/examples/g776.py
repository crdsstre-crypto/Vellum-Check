import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sjmonthly','[ภาพประกอบนิทาน เช้าที่ระเบียงบ้าน โทนพีชฟ้า] สัญญาเงินบำนาญคู่ ลูกศรรายเดือน',
 [bg('ze4','#ffedd5','#e0f2fe','#a8988a',wall_tex=False), DOC(214,104,84,44,'สัญญาบำนาญคู่',[('รับทั้งคู่ตลอดชีพ','#c2410c'),('คนอยู่รับต่อ','#15803d')],'#ea580c'), '<g transform="translate(128 104)"><circle cx="-10" cy="-10" r="7" fill="#e8b896"/><path d="M-18 14q0 -16 8 -16t8 16z" fill="#64748b" opacity=".45"/><circle cx="10" cy="-10" r="7" fill="#e8b896"/><path d="M2 14q0 -16 8 -16t8 16z" fill="#db2777"/><path d="M-6 22h24" stroke="#16a34a" stroke-width="2.4"/><path d="M16 18l4 4 -4 4" stroke="#16a34a" stroke-width="2.4" fill="none"/></g>',
  FLOOR('#7c2d12',.06), DUST(7,776,'#fff',.5), vignette('ze4')]+person('W',318,'#ea580c','#e8b896','wink'))
o+=P('sjheirs','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนม่วงเขียว] ตาชั่ง เงินรายเดือนฝั่งภรรยา ส่วนชดใช้ฝั่งกองมรดก',
 [bg('ze5','#ede9fe','#dcfce7','#8a7aa8'), '<g transform="translate(236 106)"><path d="M0 -28v40M-30 -18l30 -4 30 4" stroke="#6d28d9" stroke-width="3" fill="none"/><path d="M-30 -18l-10 18h20zM30 -14l-10 18h20z" fill="#ddd6fe" stroke="#6d28d9"/><text x="-30" y="12" font-size="5.5" font-weight="900" text-anchor="middle" fill="#3b0764">เงินรายเดือน</text><text x="-30" y="19" font-size="5" font-weight="900" text-anchor="middle" fill="#3b0764">ภรรยา</text><text x="30" y="16" font-size="5.5" font-weight="900" text-anchor="middle" fill="#15803d">ส่วนชดใช้</text><text x="30" y="23" font-size="5" font-weight="900" text-anchor="middle" fill="#15803d">กองมรดก</text></g>', SEAL(128,104,'ม.1638','#6d28d9',-8,44),
  FLOOR('#3b0764',.07), vignette('ze5')]+person('M',60,'#7c3aed','#d8a882','think'))
o+=P('sjdocs','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเหลืองชมพู] แฟ้มสลิปการลงเงิน หงส์คู่',
 [bg('ze6','#fef9c3','#fce7f3','#a89a7a'), desk(240,134,100,'#a16207'), LETTER(204,98,'หลักฐาน',['สัญญาบำนาญ','สลิปสามี','สลิปภรรยา','สินเดิม/สินสมรส'],'#a16207',82,-2,1,11), SWAN(96,122,.8),
  FLOOR('#713f12',.06), vignette('ze6')]+person('W',292,'#ca8a04','#e8b896','laugh'))
open('/home/claude/work/s776.js','w').write(o)
