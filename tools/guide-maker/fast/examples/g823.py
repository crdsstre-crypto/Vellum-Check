import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rpshop','[ภาพประกอบนิทาน เช้าที่ร้านวัสดุ โทนส้มเทา] เคาน์เตอร์ร้าน กองอิฐ ใบค้าง 45,000',
 [bg('zg1x','#ffedd5','#e2e8f0','#a8988a',wall_tex=False), '<g transform="translate(214 108)"><rect x="-44" y="-4" width="60" height="26" rx="2" fill="#d6a06a" stroke="#92400e" stroke-width="2"/><rect x="-36" y="-30" width="36" height="24" rx="2" fill="#fff" stroke="#c2410c"/><text x="-18" y="-20" font-size="5" font-weight="900" text-anchor="middle" fill="#c2410c">ค้างค่าวัสดุ</text><text x="-18" y="-11" font-size="6.5" font-weight="900" text-anchor="middle" fill="#b91c1c">45,000</text>'+''.join(f'<rect x="{22+(i%2)*10}" y="{10-(i//2)*7}" width="10" height="6" fill="#ea580c" stroke="#9a3412" stroke-width=".8"/>' for i in range(6))+'</g>', SEAL(128,104,'ชำระแทนได้','#c2410c',-8,52),
  FLOOR('#7c2d12',.06), DUST(7,823,'#fff',.5), vignette('zg1x')]+person('W',318,'#ea580c','#e8b896','sad'))
o+=P('rppay','[ภาพประกอบนิทาน บ่ายที่ร้าน โทนฟ้าเขียว] ใบเสร็จระบุชำระแทนบิดา',
 [bg('zg2x','#e0f2fe','#dcfce7','#7a8aa8'), DOC(236,104,84,46,'ใบเสร็จรับเงิน',[('ลูกหนี้: นาย… (บิดา)','#0369a1'),('ชำระแทนโดยบุตร','#15803d')],'#0284c7'), '<g transform="translate(128 106)"><rect x="-22" y="-12" width="44" height="26" rx="4" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><circle r="8" fill="#86efac" stroke="#15803d"/><text y="3.5" font-size="9" font-weight="900" text-anchor="middle" fill="#15803d">฿</text></g>',
  FLOOR('#0c4a6e',.07), vignette('zg2x')]+person('M',60,'#0284c7','#d8a882','laugh'))
o+=P('rpafter','[ภาพประกอบนิทาน เย็นที่บ้าน โทนชมพูครีม] เช็กลิสต์หลังจ่ายแทน กวางน้อย',
 [bg('zg3x','#fce7f3','#fef3c7','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'หลังจ่ายแทน',['ใบเสร็จชื่อพ่อ','สลิปเข้าบัญชีร้าน','หนังสือพ่อยินยอม'],'#be185d',84,-2,1,11), FAWN(96,118,.7),
  FLOOR('#831843',.06), vignette('zg3x')]+person('W',292,'#db2777','#e8b896','hmm'))
open('/home/claude/work/s823.js','w').write(o)
