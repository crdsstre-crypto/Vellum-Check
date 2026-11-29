import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('arkitchen','[ภาพประกอบนิทาน เช้าที่ครัวต่อเติม โทนฟ้าครีม] หยดน้ำรั่วจากหลังคาครัว สัญญาข้อ 12',
 [bg('xx1','#e0f2fe','#fef3c7','#7a8aa8',wall_tex=False), '<g transform="translate(214 112)"><path d="M-40 -24h80l-8 -10h-64z" fill="#94a3b8"/><rect x="-36" y="-24" width="72" height="44" fill="#fef3c7" stroke="#92400e"/>'+''.join(f'<path d="M{-14+i*14} {-14+i*4}q-3 5 0 8q3 -3 0 -8" fill="#38bdf8"/>' for i in range(3))+'</g>', DOC(128,98,56,32,'สัญญา ข้อ 12',[('อนุญาโตฯ','#0369a1')],'#0284c7'),
  FLOOR('#0c4a6e',.06), DUST(7,731,'#fff',.5), vignette('xx1')]+person('W',318,'#0284c7','#e8b896','laugh'))
o+=P('aroldclause','[ภาพประกอบนิทาน บ่ายที่สถาบันอนุญาโตฯ โทนเหลืองน้ำตาล] สัญญาเก่าปี 2541 ตรายังสมบูรณ์',
 [bg('xx2','#fef9c3','#ffedd5','#a8987a'), '<g transform="translate(236 98)"><rect x="-30" y="-28" width="60" height="54" rx="2" fill="#fffbeb" stroke="#a16207" stroke-width="2"/><text y="-14" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">สัญญา ปี 2541</text><g transform="rotate(-12)"><rect x="-26" y="-2" width="52" height="14" rx="3" fill="none" stroke="#15803d" stroke-width="2.4"/><text y="9" font-size="7" font-weight="900" text-anchor="middle" fill="#15803d">ยังสมบูรณ์</text></g></g>', FINESLIP(126,104,'ค่าธรรมเนียม','#a16207'),
  FLOOR('#78350f',.07), vignette('xx2')]+person('M',60,'#b45309','#d8a882','firm'))
o+=P('arprep','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนชมพูเขียว] ตารางค่าธรรมเนียม เครื่องคิดเลข เม่น',
 [bg('xx3','#fce7f3','#dcfce7','#9a8a8a'), desk(240,134,100,'#be185d'), '<g transform="translate(206 112)"><rect x="-36" y="-20" width="40" height="38" rx="2" fill="#fff" stroke="#be185d" stroke-width="2"/>'+''.join(f'<path d="M-32 {-12+i*8}h20" stroke="#fbcfe8" stroke-width="3"/><path d="M-8 {-12+i*8}h8" stroke="#be185d" stroke-width="3"/>' for i in range(4))+'<rect x="10" y="-14" width="24" height="32" rx="3" fill="#334155"/><rect x="13" y="-11" width="18" height="7" fill="#bbf7d0"/>'+''.join(f'<rect x="{13+(i%3)*6}" y="{-1+(i//3)*6}" width="4" height="4" fill="#94a3b8"/>' for i in range(6))+'</g>', HEDGEHOG(96,124,.8),
  FLOOR('#831843',.06), vignette('xx3')]+person('W',292,'#db2777','#e8b896','think'))
open('/home/claude/work/s731.js','w').write(o)
