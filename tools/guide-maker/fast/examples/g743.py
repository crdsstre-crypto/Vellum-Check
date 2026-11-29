import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lacounter','[ภาพประกอบนิทาน เช้าที่เคาน์เตอร์ธนาคาร โทนฟ้าทอง] ป้ายดอกเบี้ย ใบสรุปค่าบริการรายปี',
 [bg('zl1','#e0f2fe','#fef3c7','#7a8aa8',wall_tex=False), DOC(214,104,84,44,'ค่าบริการรายปี',[('ดอกเบี้ย','#0369a1'),('ค่าธรรมเนียม','#a16207')],'#0284c7'), '<g transform="translate(128 98)"><rect x="-24" y="-20" width="48" height="36" rx="3" fill="#0f172a"/><text y="-6" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fde68a">ดอกเบี้ย</text><text y="8" font-size="10" font-weight="900" text-anchor="middle" fill="#4ade80">2.9%</text><path d="M0 16v14" stroke="#64748b" stroke-width="3"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,743,'#fff',.5), vignette('zl1')]+person('W',318,'#0284c7','#e8b896','firm'))
o+=P('lacompare','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนชมพูม่วง] การ์ดเทียบธนาคาร A กับ B',
 [bg('zl2','#fce7f3','#ede9fe','#9a8aa8'), COMPARE2(196,70,96,64,'ธนาคาร A','ธนาคาร B',[('ดอก 2.9%','ดอก 3.5%'),('ค่าธรรม 9,000','ค่าธรรม 1,500'),('รวม/ปี 5.1%','รวม/ปี 4.2%')],'#be185d','#7c3aed'),
  FLOOR('#581c87',.07), vignette('zl2')]+person('M',60,'#9333ea','#d8a882','relief'))
o+=P('lasign','[ภาพประกอบนิทาน เย็นที่บ้าน โทนส้มเขียว] ตารางผ่อน เช็กลิสต์ เมียร์แคท',
 [bg('zl3','#ffedd5','#dcfce7','#a89a7a'), desk(240,134,100,'#c2410c'), '<g transform="translate(206 110)"><rect x="-34" y="-22" width="40" height="40" rx="2" fill="#fff" stroke="#c2410c" stroke-width="2"/>'+''.join(f'<rect x="-30" y="{-16+i*8}" width="32" height="5" fill="{"#fed7aa" if i%2 else "#ffedd5"}"/>' for i in range(4))+'<rect x="10" y="-18" width="24" height="32" rx="2" fill="#fff" stroke="#16a34a" stroke-width="2"/>'+''.join(f'<path d="M14 {-12+i*9}l3 3 5 -6" stroke="#16a34a" stroke-width="2" fill="none"/>' for i in range(3))+'</g>', MEERKAT(96,120,.78),
  FLOOR('#7c2d12',.06), vignette('zl3')]+person('W',292,'#ea580c','#e8b896','think'))
open('/home/claude/work/s743.js','w').write(o)
