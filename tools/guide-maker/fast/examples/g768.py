import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('whbank','[ภาพประกอบนิทาน เช้าที่ธนาคาร โทนฟ้าครีม] สมุดบัญชี 900,000 กุญแจรถ ไม่อยู่ในพินัยกรรม',
 [bg('zq4','#e0f2fe','#fef3c7','#7a8aa8',wall_tex=False), '<g transform="translate(214 104)"><rect x="-38" y="-22" width="40" height="46" rx="3" fill="#1d4ed8"/><rect x="-34" y="-18" width="32" height="38" rx="2" fill="#dbeafe"/><text x="-18" y="-6" font-size="5.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">สมุดบัญชี</text><text x="-18" y="6" font-size="6.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">900,000</text><g transform="translate(22 0)"><rect x="-10" y="-14" width="20" height="26" rx="5" fill="#334155"/><circle cy="-4" r="3" fill="#94a3b8"/><path d="M0 12v10M0 18h5" stroke="#a16207" stroke-width="2.4"/></g></g>', SEAL(128,104,'ไม่ได้เขียน','#0369a1',-8,52),
  FLOOR('#0c4a6e',.06), DUST(7,768,'#fff',.5), vignette('zq4')]+person('W',318,'#0284c7','#e8b896','relief'))
o+=P('whshare','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนเขียวเหลือง] แผนภาพแบ่งเงินสามส่วนเท่ากัน บ้านไปลูกคนโต',
 [bg('zq5','#dcfce7','#fef9c3','#8a9a7a'), '<g transform="translate(236 104)"><path d="M-40 -18l10 -10 10 10v12h-20z" fill="#fde68a" stroke="#a16207"/><text x="-30" y="2" font-size="5" font-weight="900" text-anchor="middle" fill="#a16207">คนโต</text><circle cx="14" cy="0" r="22" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><path d="M14 0v-22M14 0l19 11M14 0l-19 11" stroke="#15803d" stroke-width="2"/><text x="14" y="-6" font-size="5" font-weight="900" text-anchor="middle" fill="#14532d">300K</text><text x="22" y="8" font-size="5" font-weight="900" text-anchor="middle" fill="#14532d">300K</text><text x="6" y="8" font-size="5" font-weight="900" text-anchor="middle" fill="#14532d">300K</text></g>', DAYRING(128,104,'3','คน',.5,'#15803d',16),
  FLOOR('#14532d',.07), vignette('zq5')]+person('M',60,'#16a34a','#d8a882','firm'))
o+=P('whclear','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนชมพูม่วง] พินัยกรรมรายการทรัพย์ครบ ลูกวัว',
 [bg('zq6','#fce7f3','#ede9fe','#a88a9a'), desk(240,134,100,'#be185d'), LETTER(204,98,'พินัยกรรม',['บ้าน → คนโต','เงินฝาก → ?','รถ → ?','ทรัพย์อื่น → ?'],'#be185d',80,-2,1,11), CALF(96,120,.7),
  FLOOR('#831843',.06), vignette('zq6')]+person('W',292,'#db2777','#e8b896','smile'))
open('/home/claude/work/s768.js','w').write(o)
