import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('gdhouse','[ภาพประกอบนิทาน เช้าที่บ้านคุณยาย โทนชมพูครีม] กระดาษยกให้เมื่อตาย ลูกศรไปพินัยกรรม',
 [bg('nn1','#fce7f3','#fef3c7','#9a8a8a',wall_tex=False), '<g transform="translate(214 110)"><rect x="-42" y="-20" width="36" height="40" rx="2" fill="#fff" stroke="#be185d" stroke-width="2"/><text x="-24" y="-6" font-size="6" font-weight="900" text-anchor="middle" fill="#be185d">ยกให้</text><text x="-24" y="4" font-size="6" font-weight="900" text-anchor="middle" fill="#be185d">เมื่อตาย</text><path d="M-2 0h16l-5 -4M14 0l-5 4" stroke="#334155" stroke-width="2.4" fill="none"/><path d="M20 -20h30v40h-30z" fill="#fffbeb" stroke="#a16207" stroke-width="2"/><path d="M20 -20q-6 0 -6 6v32q0 6 6 2" fill="#fde68a" stroke="#a16207"/><text x="35" y="2" font-size="6" font-weight="900" text-anchor="middle" fill="#a16207">พินัยกรรม</text></g>', '<g transform="translate(128 106)"><path d="M-14 -2l14 -12 14 12z" fill="#f9a8d4"/><rect x="-11" y="-2" width="22" height="16" fill="#fff" stroke="#be185d"/><path d="M-3 14v-7h6v7" fill="#be185d"/></g>',
  FLOOR('#831843',.06), DUST(7,721,'#fff',.5), vignette('nn1')]+person('W',318,'#db2777','#e8b896','star'))
o+=P('gdland','[ภาพประกอบนิทาน บ่ายที่สำนักงานที่ดิน โทนเขียวฟ้า] โฉนดกับตราจดทะเบียน',
 [bg('nn2','#dcfce7','#e0f2fe','#8a9a8a'), landtitle(240,96), SEAL(138,104,'ต้องจดทะเบียน','#15803d',-8,72),
  FLOOR('#14532d',.07), vignette('nn2')]+person('M',60,'#16a34a','#d8a882','cry'))
o+=P('gdchoose','[ภาพประกอบนิทาน เย็นที่ห้องรับแขก โทนม่วงส้ม] สองทางเลือก ให้ทันที/พินัยกรรม แฮมสเตอร์',
 [bg('nn3','#ede9fe','#ffedd5','#8a7aa8'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 122)"><path d="M0 18v-18M0 0l-24 -16M0 0l24 -16" stroke="#7c3aed" stroke-width="3" fill="none"/><rect x="-46" y="-30" width="40" height="14" rx="3" fill="#bbf7d0" stroke="#15803d"/><text x="-26" y="-20" font-size="6" font-weight="900" text-anchor="middle" fill="#15803d">ให้ทันที</text><rect x="6" y="-30" width="40" height="14" rx="3" fill="#fde68a" stroke="#a16207"/><text x="26" y="-20" font-size="6" font-weight="900" text-anchor="middle" fill="#a16207">พินัยกรรม</text></g>', SQUIRREL(96,122,.75),
  FLOOR('#3b0764',.06), vignette('nn3')]+person('W',292,'#7c3aed','#e8b896','shock'))
open('/home/claude/work/s721.js','w').write(o)
