import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rcstore','[ภาพประกอบนิทาน เช้าที่ร้านสะดวกซื้อ โทนเขียวฟ้า] สมาชิกเปิดดูทะเบียน ประกาศเวลาเปิดทำการ',
 [bg('s1','#dcfce7','#e0f2fe','#7a9a8a',wall_tex=False), '<g transform="translate(222 106)"><rect x="-30" y="-22" width="60" height="40" rx="3" fill="#16a34a"/><rect x="-26" y="-18" width="25" height="32" fill="#fff"/><rect x="1" y="-18" width="25" height="32" fill="#fff"/>'+''.join(f'<rect x="-23" y="{-14+i*7}" width="19" height="3" rx="1.5" fill="#bbf7d0"/><rect x="4" y="{-14+i*7}" width="19" height="3" rx="1.5" fill="#bbf7d0"/>' for i in range(4))+'</g>', DOC(132,100,52,32,'เปิดทำการ',[('จ.–ศ. 17:00','#15803d')],'#16a34a'),
  FLOOR('#14532d',.06), DUST(7,700,'#fff',.5), vignette('s1')]+person('W',318,'#16a34a','#e8b896','think'))
o+=P('rcbooks','[ภาพประกอบนิทาน บ่ายที่สำนักงานสหภาพ โทนส้มชมพู] งบดุลผู้สอบรับรอง วง 30 วัน',
 [bg('s2','#ffedd5','#fce7f3','#a88a7a'), BALSHEET(240,94,'#c2410c','งบดุลสหภาพ'), DAYRING(146,100,'30','วัน',.75,'#c2410c',18),
  FLOOR('#7c2d12',.07), vignette('s2')]+person('M',60,'#ea580c','#d8a882','cry'))
o+=P('rcinspect','[ภาพประกอบนิทาน เย็นที่ห้องเอกสาร โทนน้ำเงินเหลือง] แว่นขยายตรวจแฟ้ม แรคคูน',
 [bg('s3','#dbeafe','#fef9c3','#7a8aa8'), desk(240,134,100,'#1d4ed8'), ''.join(f'<rect x="{208+i*14}" y="78" width="12" height="40" rx="2" fill="{["#93c5fd","#fde68a","#bfdbfe","#fde047","#93c5fd"][i]}" stroke="#1d4ed8"/>' for i in range(5)), '<g transform="translate(300 96)"><circle r="12" fill="#fff" fill-opacity=".6" stroke="#1d4ed8" stroke-width="3"/><path d="M8 8l10 10" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round"/></g>', RACCOON(96,122,.75),
  FLOOR('#1e3a8a',.06), vignette('s3')]+person('W',292,'#2563eb','#e8b896','shock'))
open('/home/claude/work/s700.js','w').write(o)
