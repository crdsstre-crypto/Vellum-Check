import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('edcall','[ภาพประกอบนิทาน บ่ายที่บ้านแม่ โทนส้มครีม] โทรศัพท์บ้านดัง ฟองคำพูดลูกเกิดอุบัติเหตุ',
 [bg('zi4','#ffedd5','#fef3c7','#a8988a',wall_tex=False), '<g transform="translate(214 104)"><path d="M-40 -28h72v30h-44l-10 10v-10h-18z" fill="#fff" stroke="#c2410c" stroke-width="2"/><text x="-4" y="-16" font-size="6" font-weight="900" text-anchor="middle" fill="#c2410c">แม่ ผมรถชน!</text><text x="-4" y="-6" font-size="6" font-weight="900" text-anchor="middle" fill="#c2410c">โอนด่วน ห้ามบอกใคร</text><rect x="-14" y="14" width="34" height="18" rx="4" fill="#78350f"/><path d="M-10 14q13 -12 26 0" stroke="#451a03" stroke-width="4" fill="none"/></g>', SEAL(128,104,'แสดงตนเป็นคนอื่น','#c2410c',-8,70),
  FLOOR('#7c2d12',.06), DUST(7,780,'#fff',.5), vignette('zi4')]+person('W',318,'#ea580c','#e8b896','star'))
o+=P('edbank','[ภาพประกอบนิทาน เย็นที่ธนาคาร โทนฟ้าเหลือง] สลิปโอน 800,000 ใบรับรองแพทย์ หูโทรศัพท์',
 [bg('zi5','#e0f2fe','#fef9c3','#7a8aa8'), '<g transform="translate(236 104)"><rect x="-40" y="-24" width="36" height="46" rx="3" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><text x="-22" y="-10" font-size="5" font-weight="900" text-anchor="middle" fill="#15803d">สลิปโอน</text><text x="-22" y="2" font-size="6.5" font-weight="900" text-anchor="middle" fill="#15803d">800,000</text><rect x="4" y="-24" width="36" height="46" rx="3" fill="#fff" stroke="#0369a1" stroke-width="2"/><path d="M18 -14h8M22 -18v8" stroke="#dc2626" stroke-width="2.4"/><text x="22" y="4" font-size="5" font-weight="900" text-anchor="middle" fill="#0369a1">ใบรับรอง</text><text x="22" y="12" font-size="5" font-weight="900" text-anchor="middle" fill="#0369a1">แพทย์</text></g>', '<g transform="translate(128 104)"><path d="M-14 -14q-6 14 6 28l6 -6q-8 -8 -4 -18z" fill="#0284c7"/><path d="M8 -18l6 4M10 -24l10 6" stroke="#0284c7" stroke-width="2" stroke-linecap="round"/></g>',
  FLOOR('#0c4a6e',.07), vignette('zi5')]+person('M',60,'#0284c7','#d8a882','wink'))
o+=P('edguard','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวชมพู] การ์ดข้างโทรศัพท์ วางสายแล้วโทรหาลูก ลูกเสือ',
 [bg('zi6','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'การ์ดข้างโทรศัพท์',['วางสายก่อน','โทรหาลูก','ถามคำลับ','ไม่โอนด่วน'],'#15803d',86,-2,1,11), TIGERCUB(96,122,.72),
  FLOOR('#14532d',.06), vignette('zi6')]+person('W',292,'#16a34a','#e8b896','sleepy'))
open('/home/claude/work/s780.js','w').write(o)
