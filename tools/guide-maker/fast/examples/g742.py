import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bfhr','[ภาพประกอบนิทาน เช้าที่ห้องฝ่ายบุคคล โทนฟ้าเทา] แชตขอให้เป็นพยาน หนังสือเตือนที่ไม่เคยเห็น',
 [bg('zk1','#e0f2fe','#e2e8f0','#7a8a9a',wall_tex=False), CHAT(200,62,[('l','ช่วยไปเป็นพยานหน่อย'),('l','บอกว่าเห็นใบเตือน'),('r','ผมไม่เคยเห็นครับ')],84,92,'#0f172a'), '<g transform="translate(128 104)"><rect x="-20" y="-24" width="40" height="48" rx="2" fill="#fff" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><text y="-8" font-size="7" font-weight="900" text-anchor="middle" fill="#64748b">หนังสือเตือน</text><text y="10" font-size="16" font-weight="900" text-anchor="middle" fill="#dc2626">?</text></g>',
  FLOOR('#0c4a6e',.06), DUST(7,742,'#fff',.5), vignette('zk1')]+person('W',318,'#0284c7','#e8b896','wink'))
o+=P('bfconfess','[ภาพประกอบนิทาน บ่ายที่ศาล โทนเหลืองครีม] คำแถลงความจริง ค้อนศาล นาฬิกาทราย',
 [bg('zk2','#fef9c3','#fef3c7','#9a9a7a'), DOC(236,100,82,44,'คำแถลงต่อศาล',[('ขอแก้ถ้อยคำ','#a16207'),('ความจริงคือ…','#15803d')],'#ca8a04'), GAVEL(128,110,.9),
  FLOOR('#713f12',.07), vignette('zk2')]+person('M',60,'#ca8a04','#d8a882','smile'))
o+=P('bfnotes','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวมิ้นต์] สมุดจดสิ่งที่เห็นเอง แพนด้าแดง',
 [bg('zk3','#dcfce7','#ccfbf1','#7a9a8a'), desk(240,134,100,'#0f766e'), '<g transform="translate(206 110)"><rect x="-30" y="-22" width="44" height="40" rx="2" fill="#fff" stroke="#0f766e" stroke-width="2"/><path d="M-26 -12h30M-26 -4h26M-26 4h30" stroke="#99f6e4" stroke-width="2.4"/><path d="M-24 12l4 4 8 -8" stroke="#16a34a" stroke-width="2.6" fill="none"/><path d="M20 -18l10 30" stroke="#f59e0b" stroke-width="4"/></g>', REDPANDA(96,120,.78),
  FLOOR('#134e4a',.06), vignette('zk3')]+person('W',292,'#0f766e','#e8b896','laugh'))
open('/home/claude/work/s742.js','w').write(o)
