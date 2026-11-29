import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sistore','[ภาพประกอบนิทาน บ่ายที่ร้านวัสดุ โทนส้มครีม] นายตรวจถือแฟ้ม เล่มใบรับ แว่นขยาย',
 [bg('n1','#ffedd5','#fef3c7','#9a8a6a',wall_tex=False), RECEIPTBOOK(236,104,'#c2410c'), '<g transform="translate(150 96)"><circle r="14" fill="#fff7ed" stroke="#c2410c" stroke-width="4"/><path d="M10 10l12 12" stroke="#c2410c" stroke-width="5"/></g>',
  FLOOR('#7c2d12',.06), DUST(7,670,'#fff',.5), vignette('n1')]+person('W',318,'#c2410c','#e8b896','sad'))
o+=P('sifine','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนแดงชมพู] ใบเรียกเก็บ อากร 640 + 6 เท่า',
 [bg('n2','#fee2e2','#fce7f3','#a87a7a'), FINESLIP(240,96,'4,480','#dc2626'), '<g transform="translate(146 100)"><text y="0" font-size="18" font-weight="900" text-anchor="middle" fill="#dc2626">×6</text><text y="16" font-size="7" font-weight="800" text-anchor="middle" fill="#7f1d1d">หรือ 25 บาท</text></g>',
  FLOOR('#7f1d1d',.07), vignette('n2')]+person('M',60,'#dc2626','#d8a882','laugh'))
o+=P('siappeal','[ภาพประกอบนิทาน เย็นที่สรรพากร โทนเขียวมิ้นต์] ลำดับเรียกเก็บ ผู้ให้เช่าก่อน ผู้เช่าทีหลัง ลูกสิงโต',
 [bg('n3','#ccfbf1','#dcfce7','#6a9a8a'), desk(240,134,100,'#0f766e'), '<g transform="translate(246 92)"><rect x="-42" y="-14" width="36" height="22" rx="4" fill="#0f766e"/><text x="-24" y="1" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">ผู้ให้เช่า</text><path d="M-4 -3h10l-3 -3M6 -3l-3 3" stroke="#0f766e" stroke-width="2" fill="none"/><rect x="8" y="-14" width="36" height="22" rx="4" fill="#99f6e4"/><text x="26" y="1" font-size="7" font-weight="900" text-anchor="middle" fill="#134e4a">ผู้เช่า</text></g>', GOAT(96,124,.72),
  CHIP(160,84,'อุทธรณ์ได้','#0f766e'), FLOOR('#134e4a',.06), vignette('n3')]+person('W',292,'#0d9488','#e8b896','shock'))
open('/home/claude/work/s670.js','w').write(o)
