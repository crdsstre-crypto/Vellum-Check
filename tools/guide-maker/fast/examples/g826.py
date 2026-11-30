import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('gpflood','[ภาพประกอบนิทาน เช้าที่มหาวิทยาลัย โทนฟ้าเทา] ป้ายยกเลิกพิธี น้ำท่วมลานหน้าหอประชุม',
 [bg('zj1x','#e0f2fe','#e2e8f0','#7a8a9a',wall_tex=False), '<g transform="translate(214 104)"><path d="M-40 -6l40 -24 40 24z" fill="#f1f5f9" stroke="#64748b" stroke-width="2"/>'+''.join(f'<rect x="{-32+i*16}" y="-6" width="6" height="26" fill="#e2e8f0" stroke="#94a3b8"/>' for i in range(5))+'<path d="M-46 20h92v10h-92z" fill="#7dd3fc"/><path d="M-46 22q8 -4 15 0t15 0t15 0t15 0t15 0t15 0" stroke="#fff" stroke-width="1.6" fill="none"/><rect x="-24" y="-46" width="48" height="12" rx="3" fill="#dc2626"/><text y="-37.5" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">ยกเลิกพิธี</text></g>', SEAL(128,104,'พ้นวิสัย','#0369a1',-8,44),
  FLOOR('#0c4a6e',.07), DUST(7,826,'#fff',.5), vignette('zj1x')]+person('W',318,'#0369a1','#e8b896','think'))
o+=P('gpchat','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนชมพูเหลือง] กล้อง หมวกบัณฑิต แชตช่างภาพ',
 [bg('zj2x','#fce7f3','#fef9c3','#a88a9a'), CHAT(198,62,[('l','มัดจำไม่คืนทุกกรณี'),('r','พิธียกเลิกเพราะน้ำท่วม'),('r','ขอเลื่อนหรือคืน 3,000')],84,92,'#be185d'), '<g transform="translate(128 106)"><path d="M-22 -8l22 -10 22 10 -22 10z" fill="#1f2937"/><path d="M-14 -4v10q14 8 28 0v-10" fill="#334155"/><path d="M16 -6v14" stroke="#facc15" stroke-width="2"/><circle cx="16" cy="10" r="2.4" fill="#facc15"/></g>',
  FLOOR('#831843',.07), vignette('zj2x')]+person('M',60,'#db2777','#d8a882','laugh'))
o+=P('gpnext','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนม่วงเขียว] เช็กลิสต์จ้างงานพิธี ลูกเสือ',
 [bg('zj3x','#ede9fe','#dcfce7','#8a7aa8'), desk(240,134,100,'#7c3aed'), LETTER(204,98,'จ้างงานพิธี',['ยกเลิก/เลื่อน ให้เลื่อนตาม','ค่าใช้จ่ายที่หักได้','ใบเสร็จมัดจำ'],'#7c3aed',88,-2,1,11), TIGERCUB(96,120,.7),
  FLOOR('#3b0764',.06), vignette('zj3x')]+person('W',292,'#7c3aed','#e8b896','wink'))
open('/home/claude/work/s826.js','w').write(o)
