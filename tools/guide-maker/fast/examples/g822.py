import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('plform','[ภาพประกอบนิทาน เช้าที่ออฟฟิศ โทนฟ้าชมพู] ใบลากิจ 2 วัน ใบนัดผ่าตัด',
 [bg('zf1x','#e0f2fe','#fce7f3','#7a8aa8',wall_tex=False), DOC(214,104,84,46,'ใบลากิจ',[('20–21 พ.ย. 2 วัน','#0369a1'),('อนุมัติแล้ว ✓','#15803d')],'#0284c7'), '<g transform="translate(128 106)"><rect x="-18" y="-22" width="36" height="44" rx="3" fill="#fff" stroke="#be185d" stroke-width="2"/><path d="M-6 -12h12M0 -18v12" stroke="#be185d" stroke-width="3"/><text y="6" font-size="5.5" font-weight="900" text-anchor="middle" fill="#be185d">ใบนัดผ่าตัด</text><text y="15" font-size="5" font-weight="900" text-anchor="middle" fill="#64748b">ด.ช.… อายุ 6</text></g>',
  FLOOR('#0c4a6e',.06), DUST(7,822,'#fff',.5), vignette('zf1x')]+person('W',318,'#0284c7','#e8b896','think'))
o+=P('plslip','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนเหลืองแดง] สลิปเงินเดือนหัก 2 วัน วงแดง',
 [bg('zf2x','#fef9c3','#fee2e2','#a8987a'), DOC(236,104,84,46,'สลิป พ.ย.',[('หักลากิจ 2 วัน','#b91c1c'),('ปีนี้ลากิจ 0 วัน','#15803d')],'#ca8a04'), SEAL(128,104,'ได้ 3 วัน/ปี','#b91c1c',-8,52),
  FLOOR('#713f12',.07), vignette('zf2x')]+person('M',60,'#ca8a04','#d8a882','smile'))
o+=P('plmix','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวม่วง] เช็กลิสต์ประเภทลา ลูกสุนัข',
 [bg('zf3x','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ประเภทลา',['ลาป่วย: ป่วยเอง','ลากิจ: ปีละ 3 วัน','พักร้อน: ตามอายุงาน'],'#15803d',86,-2,1,11), PUPPY(96,122,.75),
  FLOOR('#14532d',.06), vignette('zf3x')]+person('W',292,'#16a34a','#e8b896','shock'))
open('/home/claude/work/s822.js','w').write(o)
