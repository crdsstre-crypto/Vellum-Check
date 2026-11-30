import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ptclip','[ภาพประกอบนิทาน ค่ำที่บ้าน โทนม่วงฟ้า] คลิปร้านยา ภาพกล้องวงจรปิดเห็นหน้า ยอดวิว 300K',
 [bg('zs1x','#ede9fe','#e0f2fe','#8a7aa8',wall_tex=False), '<g transform="translate(214 104)"><rect x="-26" y="-34" width="52" height="68" rx="7" fill="#0f172a"/><rect x="-22" y="-28" width="44" height="56" rx="3" fill="#334155"/><rect x="-18" y="-24" width="36" height="24" fill="#94a3b8"/><circle cy="-14" r="6" fill="#e8b896"/><rect x="-10" y="-6" width="20" height="6" fill="#7c3aed"/><text y="10" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">ลูกค้าซื้อยาอะไร?</text><text y="22" font-size="5.5" font-weight="900" text-anchor="middle" fill="#f472b6">♥ 300K</text></g>', SEAL(128,104,'ความลับลูกค้า','#7c3aed',-8,56),
  FLOOR('#3b0764',.07), DUST(7,835,'#fff',.5), vignette('zs1x')]+person('W',318,'#7c3aed','#e8b896','hmm'))
o+=P('ptreport','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเขียวชมพู] แคปหน้าจอ ลิงก์ ร้องเรียนสภาวิชาชีพ',
 [bg('zs2x','#dcfce7','#fce7f3','#8a9a8a'), DOC(236,104,84,46,'หลักฐาน',[('ลิงก์+ยอดวิว+วันเวลา','#15803d'),('คอมเมนต์ที่จำได้','#be185d')],'#16a34a'), '<g transform="translate(128 106)"><rect x="-16" y="-22" width="32" height="44" rx="3" fill="#fff" stroke="#15803d" stroke-width="2"/><path d="M-6 -12h12M0 -18v12" stroke="#15803d" stroke-width="3"/><rect x="-10" y="2" width="20" height="10" rx="2" fill="#bbf7d0"/><text y="9.5" font-size="5" font-weight="900" text-anchor="middle" fill="#15803d">ร้องเรียน</text></g>',
  FLOOR('#14532d',.07), vignette('zs2x')]+person('M',60,'#16a34a','#d8a882','sad'))
o+=P('ptprivacy','[ภาพประกอบนิทาน เย็นที่บ้าน โทนฟ้าครีม] เช็กลิสต์ซื้อยาเป็นส่วนตัว นกยูงน้อย',
 [bg('zs3x','#e0f2fe','#fef3c7','#7a8aa8'), desk(240,134,100,'#0369a1'), LETTER(204,98,'ซื้อยาเป็นส่วนตัว',['คุยในมุมส่วนตัว','ถามนโยบายกล้อง','เลือกร้านมีมาตรฐาน'],'#0369a1',86,-2,1,11), PEACOCK(96,122,.8),
  FLOOR('#0c4a6e',.06), vignette('zs3x')]+person('W',292,'#0284c7','#e8b896','think'))
open('/home/claude/work/s835.js','w').write(o)
