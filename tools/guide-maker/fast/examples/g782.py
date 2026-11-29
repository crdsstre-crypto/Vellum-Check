import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wehandbook','[ภาพประกอบนิทาน เช้าที่คลังสินค้า โทนฟ้าเทา] คู่มือพนักงานภาษาอังกฤษล้วน เครื่องหมายคำถาม',
 [bg('zk7','#e0f2fe','#e2e8f0','#7a8a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-30" y="-30" width="52" height="60" rx="3" fill="#1e3a8a"/><rect x="-26" y="-26" width="44" height="52" rx="2" fill="#f8fafc"/><text x="-4" y="-14" font-size="6" font-weight="900" text-anchor="middle" fill="#1e3a8a">EMPLOYEE</text><text x="-4" y="-6" font-size="6" font-weight="900" text-anchor="middle" fill="#1e3a8a">HANDBOOK</text><path d="M-20 4h32M-20 10h28M-20 16h32" stroke="#cbd5e1" stroke-width="2"/><text x="30" y="-10" font-size="20" font-weight="900" fill="#dc2626">?</text></g>', SEAL(128,104,'ต้องมีฉบับไทย','#0369a1',-8,60),
  FLOOR('#0c4a6e',.06), DUST(7,782,'#fff',.5), vignette('zk7')]+person('W',318,'#0284c7','#e8b896','smile'))
o+=P('wewarning','[ภาพประกอบนิทาน บ่ายห้อง HR โทนเหลืองแดง] หนังสือเตือน ช่องรับทราบแต่ไม่เห็นด้วย',
 [bg('zk8','#fef9c3','#fee2e2','#a89a7a'), DOC(236,104,84,44,'หนังสือเตือน',[('ฝ่าฝืนนโยบายมือถือ','#b91c1c'),('รับทราบ แต่ไม่เห็นด้วย','#15803d')],'#dc2626'), '<g transform="translate(128 104)"><rect x="-14" y="-24" width="28" height="46" rx="4" fill="#0f172a"/><rect x="-11" y="-19" width="22" height="34" rx="2" fill="#fecaca"/><path d="M-16 -26l32 50" stroke="#dc2626" stroke-width="3"/></g>',
  FLOOR('#713f12',.07), vignette('zk8')]+person('M',60,'#ca8a04','#d8a882','think'))
o+=P('wecheck','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวม่วง] ข้อบังคับฉบับภาษาไทย แพนด้า',
 [bg('zk9','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), DOC(204,104,76,40,'ข้อบังคับ (ไทย)',[('เวลาทำงาน วันหยุด โทษ','#15803d')],'#16a34a'), PANDA(96,120,.7),
  FLOOR('#14532d',.06), vignette('zk9')]+person('W',292,'#16a34a','#e8b896','cry'))
open('/home/claude/work/s782.js','w').write(o)
