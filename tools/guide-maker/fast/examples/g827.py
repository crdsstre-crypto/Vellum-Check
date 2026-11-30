import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ffline','[ภาพประกอบนิทาน เช้าหน้าโรงงาน โทนฟ้าเหลือง] ป้ายหยุดกิจการชั่วคราว จักรเย็บผ้าว่าง',
 [bg('zk1x','#e0f2fe','#fef9c3','#7a8aa8',wall_tex=False), DOC(214,104,84,46,'ประกาศหยุดงาน',[('หยุดชั่วคราว 2 เดือน','#0369a1'),('จ่าย 75%?','#c2410c')],'#0284c7'), '<g transform="translate(128 108)"><rect x="-22" y="-4" width="44" height="18" rx="3" fill="#cbd5e1" stroke="#64748b"/><path d="M-14 -4v-14h20v8" stroke="#475569" stroke-width="4" fill="none"/><path d="M6 -10v8" stroke="#94a3b8" stroke-width="2"/><rect x="-30" y="14" width="60" height="4" fill="#94a3b8"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,827,'#fff',.5), vignette('zk1x')]+person('W',318,'#0284c7','#e8b896','sad'))
o+=P('ffash','[ภาพประกอบนิทาน บ่ายหลังไฟไหม้ โทนส้มเทา] สายไฟไหม้ ปลั๊กดำ คำถามเหตุสุดวิสัย',
 [bg('zk2x','#ffedd5','#e2e8f0','#a8988a'), '<g transform="translate(236 104)"><rect x="-40" y="-24" width="80" height="48" rx="3" fill="#57534e" opacity=".8"/><path d="M-30 10q10 -30 20 0q8 -20 16 0q8 -24 18 0" fill="#fb923c" opacity=".55"/><path d="M-30 -14q12 6 20 -2t22 4" stroke="#1c1917" stroke-width="3" fill="none"/><rect x="18" y="-20" width="14" height="10" rx="2" fill="#1c1917"/><text y="34" font-size="6" font-weight="900" text-anchor="middle" fill="#c2410c">ไฟลัดวงจร</text></g>', SEAL(128,104,'สุดวิสัย?','#c2410c',-8,46),
  FLOOR('#7c2d12',.07), vignette('zk2x')]+person('M',60,'#ea580c','#d8a882','smile'))
o+=P('ffwait','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวชมพู] เช็กลิสต์ระหว่างหยุดงาน ฮิปโป',
 [bg('zk3x','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ระหว่างหยุดงาน',['ขอประกาศเป็นหนังสือ','สลิปก่อนหยุด','ผลตรวจไฟไหม้'],'#15803d',86,-2,1,11), HIPPO(96,124,.7),
  FLOOR('#14532d',.06), vignette('zk3x')]+person('W',292,'#16a34a','#e8b896','sleepy'))
open('/home/claude/work/s827.js','w').write(o)
