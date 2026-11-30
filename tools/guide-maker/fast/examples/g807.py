import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('slpayday','[ภาพประกอบนิทาน เช้าที่ออฟฟิศ โทนฟ้าครีม] ปฏิทินวันที่ 30 วงไว้ วันเงินเข้าจริง 15',
 [bg('zq1x','#e0f2fe','#fef3c7','#7a8aa8',wall_tex=False), CALGRID(214,92,'วันจ่ายเงินเดือน',{30:'#16a34a',15:'#dc2626'},None,'#0369a1',72), '<g transform="translate(128 106)"><rect x="-22" y="-14" width="44" height="28" rx="4" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><circle r="8" fill="#86efac" stroke="#15803d"/><text y="3.5" font-size="9" font-weight="900" text-anchor="middle" fill="#15803d">฿</text><path d="M-26 22h52" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 3"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,807,'#fff',.5), vignette('zq1x')]+person('W',318,'#0284c7','#e8b896','cry'))
o+=P('slinterest','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเขียวชมพู] เครื่องคิดเลข 15% ต่อปี',
 [bg('zq2x','#dcfce7','#fce7f3','#8a9a8a'), DOC(236,104,84,44,'ดอกเบี้ยผิดนัด',[('15% ต่อปี','#15803d'),('ช้า 15 วัน ≈ 185 บาท','#be185d')],'#16a34a'), '<g transform="translate(128 106)"><rect x="-18" y="-24" width="36" height="48" rx="5" fill="#334155"/><rect x="-13" y="-19" width="26" height="11" rx="2" fill="#bbf7d0"/><text x="10" y="-11" font-size="7" font-weight="900" text-anchor="end" fill="#15803d">15%</text>'+''.join(f'<rect x="{-13+(i%3)*9}" y="{-4+(i//3)*9}" width="7" height="7" rx="1.5" fill="#cbd5e1"/>' for i in range(9))+'</g>',
  FLOOR('#14532d',.07), vignette('zq2x')]+person('M',60,'#16a34a','#d8a882','wink'))
o+=P('slask','[ภาพประกอบนิทาน เย็นที่บ้าน โทนส้มม่วง] เช็กลิสต์หลักฐาน เม่นแคระ',
 [bg('zq3x','#ffedd5','#ede9fe','#a8988a'), desk(240,134,100,'#c2410c'), LETTER(204,98,'หลักฐาน',['ประกาศวันจ่าย','รายการเดินบัญชี','สลิปเงินเดือน','แชตอ้างเหตุ'],'#c2410c',84,-2,1,11), HEDGEHOG(96,124,.75),
  FLOOR('#7c2d12',.06), vignette('zq3x')]+person('W',292,'#ea580c','#e8b896','hmm'))
open('/home/claude/work/s807.js','w').write(o)
