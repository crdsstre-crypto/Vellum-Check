import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ddwarehouse','[ภาพประกอบนิทาน บ่ายในโกดัง โทนเหลืองเทา] รถยก พาเลท กระป๋องเบียร์',
 [bg('zf7','#fef9c3','#e2e8f0','#9a9a8a',wall_tex=False), '<g transform="translate(214 108)"><rect x="-26" y="-14" width="30" height="24" rx="3" fill="#f59e0b" stroke="#92400e" stroke-width="2"/><rect x="-22" y="-28" width="20" height="14" fill="none" stroke="#475569" stroke-width="2"/><path d="M4 -30v40M10 -30v40" stroke="#475569" stroke-width="3"/><path d="M4 6h22" stroke="#475569" stroke-width="3"/><circle cx="-18" cy="12" r="5" fill="#1f2937"/><circle cx="-2" cy="12" r="5" fill="#1f2937"/><rect x="12" y="-6" width="20" height="12" fill="#d6a06a" stroke="#92400e"/></g>', '<g transform="translate(128 108)"><rect x="-8" y="-14" width="16" height="26" rx="3" fill="#facc15" stroke="#a16207"/><rect x="-8" y="-6" width="16" height="8" fill="#fff"/><path d="M-14 -20l28 40" stroke="#dc2626" stroke-width="3"/></g>',
  FLOOR('#713f12',.06), DUST(7,792,'#fff',.5), vignette('zf7')]+person('W',318,'#ca8a04','#e8b896','firm'))
o+=P('ddtest','[ภาพประกอบนิทาน บ่ายห้อง HR โทนฟ้าม่วง] เครื่องเป่าแอลกอฮอล์ หนังสือเลิกจ้าง',
 [bg('zf8','#e0f2fe','#ede9fe','#7a8aa8'), DOC(236,104,84,44,'หนังสือเลิกจ้าง',[('อ้างกรณีร้ายแรง','#b91c1c'),('ขอผลตรวจ+ข้อบังคับ','#15803d')],'#4f46e5'), '<g transform="translate(128 104)"><rect x="-10" y="-22" width="20" height="40" rx="5" fill="#334155"/><rect x="-6" y="-16" width="12" height="10" rx="2" fill="#4ade80"/><text y="-9" font-size="4.6" font-weight="900" text-anchor="middle" fill="#14532d">0.03</text><rect x="-3" y="-30" width="6" height="8" rx="2" fill="#94a3b8"/></g>',
  FLOOR('#312e81',.07), vignette('zf8')]+person('M',60,'#4f46e5','#d8a882','smile'))
o+=P('ddnodrive','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวส้ม] ป้ายดื่มไม่ขับ บีเวอร์',
 [bg('zf9','#dcfce7','#ffedd5','#8a9a8a'), desk(240,134,100,'#15803d'), DOC(204,104,76,40,'ข้อบังคับ',[('ห้ามดื่มก่อนขับเครื่องจักร','#15803d')],'#16a34a'), BEAVER(96,122,.72),
  FLOOR('#14532d',.06), vignette('zf9')]+person('W',292,'#16a34a','#e8b896','sleepy'))
open('/home/claude/work/s792.js','w').write(o)
