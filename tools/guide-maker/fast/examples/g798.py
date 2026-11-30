import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bacounter','[ภาพประกอบนิทาน เช้าที่ธนาคาร โทนครีมฟ้า] สมุดบัญชีพ่อ บัตร ATM มีกากบาท',
 [bg('zh1x','#fef3c7','#e0f2fe','#a8987a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-38" y="-24" width="40" height="48" rx="3" fill="#1d4ed8"/><rect x="-34" y="-20" width="32" height="40" rx="2" fill="#dbeafe"/><text x="-18" y="-6" font-size="5.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">บัญชีพ่อ</text><text x="-18" y="6" font-size="6.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">650,000</text><rect x="8" y="-12" width="32" height="20" rx="3" fill="#facc15" stroke="#a16207"/><rect x="12" y="-6" width="8" height="6" rx="1" fill="#a16207"/><path d="M6 -16l36 28M42 -16l-36 28" stroke="#dc2626" stroke-width="3"/></g>', SEAL(128,104,'กองมรดก','#1d4ed8',-8,50),
  FLOOR('#78350f',.06), DUST(7,798,'#fff',.5), vignette('zh1x')]+person('W',318,'#1d4ed8','#e8b896','hmm'))
o+=P('bacourt','[ภาพประกอบนิทาน บ่ายที่ศาล โทนเขียวชมพู] คำร้องตั้งผู้จัดการมรดก ลายเซ็นทายาทยินยอม',
 [bg('zh2x','#dcfce7','#fce7f3','#8a9a8a'), DOC(236,104,84,44,'คำร้องตั้งผู้จัดการ',[('ผู้ร้อง: ลูกสาว','#15803d'),('ทายาทยินยอม 3 คน','#be185d')],'#16a34a'), GAVEL(128,110,.85),
  FLOOR('#14532d',.07), vignette('zh2x')]+person('M',60,'#16a34a','#d8a882','firm'))
o+=P('baduty','[ภาพประกอบนิทาน เย็นที่บ้าน โทนส้มม่วง] รายการเอกสาร ลูกหมู',
 [bg('zh3x','#ffedd5','#ede9fe','#a8988a'), desk(240,134,100,'#c2410c'), LETTER(204,98,'เอกสาร',['ใบมรณบัตร','สมุดบัญชี','ทะเบียนบ้านทายาท','หนังสือยินยอม'],'#c2410c',84,-2,1,11), PIGLET(96,124,.72),
  FLOOR('#7c2d12',.06), vignette('zh3x')]+person('W',292,'#ea580c','#e8b896','think'))
open('/home/claude/work/s798.js','w').write(o)
