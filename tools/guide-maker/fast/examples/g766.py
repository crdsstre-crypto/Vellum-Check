import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('hrdesk','[ภาพประกอบนิทาน เช้าในห้องพิจารณา โทนน้ำตาลฟ้า] รายงานกระบวนพิจารณา 5 ช่อง',
 [bg('zo4','#fef3c7','#e0f2fe','#a8987a',wall_tex=False), LETTER(176,84,'รายงานกระบวนพิจารณา',['1 เลขคดี','2 ชื่อคู่ความ','3 ที่ วัน เวลา','4 ข้อสำคัญ','5 ลายมือชื่อผู้พิพากษา'],'#a16207',100,2,1,11), GAVEL(110,112,.8),
  FLOOR('#78350f',.06), DUST(7,766,'#fff',.5), vignette('zo4')]+person('W',318,'#a16207','#e8b896','think'))
o+=P('hrread','[ภาพประกอบนิทาน บ่ายที่ศาล โทนชมพูม่วง] ฟองคำพูด ผ่อน 20,000 ทุกวันที่ 5',
 [bg('zo5','#fce7f3','#ede9fe','#a88a9a'), '<g transform="translate(236 102)"><path d="M-40 -26h80v40h-50l-10 10v-10h-20z" fill="#fff" stroke="#be185d" stroke-width="2"/><text y="-12" font-size="7" font-weight="900" text-anchor="middle" fill="#be185d">ผ่อนเดือนละ 20,000</text><text y="0" font-size="7" font-weight="900" text-anchor="middle" fill="#be185d">ทุกวันที่ 5</text><path d="M-20 26h40" stroke="#be185d" stroke-width="2" stroke-dasharray="4 3"/><text y="36" font-size="6" font-weight="900" text-anchor="middle" fill="#831843">จดในรายงาน ✓</text></g>', SEAL(128,104,'ขอให้จด','#be185d',-8,50),
  FLOOR('#831843',.07), vignette('zo5')]+person('M',60,'#db2777','#d8a882','laugh'))
o+=P('hrdeal','[ภาพประกอบนิทาน เย็นที่ร้านวัสดุ โทนเขียวเหลือง] สัญญายอมความ สำเนารายงาน นกกระสา',
 [bg('zo6','#dcfce7','#fef9c3','#8a9a7a'), desk(240,134,100,'#15803d'), DOC(204,104,76,40,'สัญญายอมความ',[('ศาลพิพากษาตามยอม','#15803d')],'#16a34a'), HERON(96,124,.78),
  FLOOR('#14532d',.06), vignette('zo6')]+person('W',292,'#16a34a','#e8b896','shock'))
open('/home/claude/work/s766.js','w').write(o)
