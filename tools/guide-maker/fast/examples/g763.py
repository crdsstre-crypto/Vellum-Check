import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ditwo','[ภาพประกอบนิทาน เช้าที่บ้านพ่อ โทนครีมเขียว] สองทางเลือก พินัยกรรม กับ หนังสือมอบเจ้าหน้าที่',
 [bg('zl4','#fef3c7','#dcfce7','#a8987a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-40" y="-24" width="36" height="46" rx="2" fill="#fff" stroke="#a16207" stroke-width="2"/><text x="-22" y="-12" font-size="6" font-weight="900" text-anchor="middle" fill="#a16207">พินัยกรรม</text><path d="M-34 -2h24M-34 6h20" stroke="#fde68a" stroke-width="3"/><rect x="4" y="-24" width="36" height="46" rx="2" fill="#fff" stroke="#15803d" stroke-width="2"/><text x="22" y="-12" font-size="5.5" font-weight="900" text-anchor="middle" fill="#15803d">หนังสือมอบ</text><text x="22" y="-4" font-size="5.5" font-weight="900" text-anchor="middle" fill="#15803d">เจ้าหน้าที่</text><text y="34" font-size="7" font-weight="900" text-anchor="middle" fill="#334155">หรือ</text></g>', '<g transform="translate(128 104)"><path d="M0 22v-22M0 0l-14 -14M0 0l14 -14M-14 -14l-6 -8M14 -14l6 -8" stroke="#78350f" stroke-width="3"/><circle cx="-20" cy="-24" r="6" fill="#86efac"/><circle cx="20" cy="-24" r="6" fill="#86efac"/><circle cx="0" cy="-20" r="5" fill="#d6d3d1"/><path d="M-4 -24l8 8M4 -24l-8 8" stroke="#dc2626" stroke-width="2"/></g>',
  FLOOR('#78350f',.06), DUST(7,763,'#fff',.5), vignette('zl4')]+person('W',318,'#a16207','#e8b896','sleepy'))
o+=P('dialloc','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าม่วง] พินัยกรรมแบ่งทรัพย์ให้ลูกสองคน',
 [bg('zl5','#e0f2fe','#ede9fe','#7a8aa8'), LETTER(196,70,'พินัยกรรม',['บ้าน → ลูกคนโต','ที่ดิน → ลูกคนเล็ก','เงินฝาก → แบ่งสองคน','ลูกคนกลาง: ตัด'],'#4f46e5',98,2,1,12), SEAL(128,104,'ชัดแจ้ง','#4f46e5',-8,50),
  FLOOR('#312e81',.07), vignette('zl5')]+person('M',60,'#4f46e5','#d8a882','firm'))
o+=P('diundo','[ภาพประกอบนิทาน เย็นที่บ้าน โทนส้มชมพู] รูปพ่อลูกจับมือ พินัยกรรมใหม่ ลูกแมว',
 [bg('zl6','#ffedd5','#fce7f3','#a8988a'), desk(240,134,100,'#c2410c'), DOC(204,104,76,40,'พินัยกรรมใหม่',[('ถอนการตัด','#16a34a')],'#ea580c'), KITTEN(96,122,.78),
  FLOOR('#7c2d12',.06), vignette('zl6')]+person('W',292,'#ea580c','#e8b896','sad'))
open('/home/claude/work/s763.js','w').write(o)
