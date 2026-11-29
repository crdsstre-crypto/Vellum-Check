import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vsrepair','[ภาพประกอบนิทาน เช้าที่ร้านซ่อมแอร์ โทนฟ้ามิ้นต์] เครื่องคิดเงิน สลิปอย่างย่อ แอร์ติดผนัง',
 [bg('d1','#ccfbf1','#e0f2fe','#6a9a9a',wall_tex=False), CASHREG(236,110), '<g transform="translate(150 78)"><rect x="-30" y="-10" width="60" height="20" rx="4" fill="#fff" stroke="#64748b"/><path d="M-24 4h48" stroke="#94a3b8" stroke-width="2"/>'+''.join(f'<path d="M{-16+i*16} 12q3 8 0 14" stroke="#7dd3fc" stroke-width="2" fill="none"/>' for i in range(3))+'</g>',
  CHIP(150,124,'ขออนุมัติก่อน','#0f766e'), FLOOR('#134e4a',.06), DUST(7,660,'#fff',.5), vignette('d1')]+person('W',318,'#0d9488','#e8b896','laugh'))
o+=P('vsagent','[ภาพประกอบนิทาน บ่ายในโชว์รูมตัวแทน โทนม่วงส้ม] ลูกโลก ใบกำกับออกแทน ป้ายรับผิดร่วม',
 [bg('d2','#f3e8ff','#ffedd5','#9a7a8a'), GLOBEPIN(150,96,'#7c3aed'), DOC(240,80,88,44,'ใบกำกับภาษี',[('ออกแทนในนาม','#7c3aed')],'#8b5cf6'),
  SEAL(270,130,'รับผิดร่วม','#6d28d9',10,56), FLOOR('#3b0764',.07), vignette('d2')]+person('M',60,'#7c3aed','#d8a882','wink'))
o+=P('vsauction','[ภาพประกอบนิทาน เย็นที่ลานประมูล โทนเหลืองน้ำตาล] ค้อนประมูล เครื่องจักร หมีน้อย',
 [bg('d3','#fef9c3','#fef3c7','#9a8a6a'), '<g transform="translate(246 108)"><rect x="-34" y="-20" width="50" height="34" rx="3" fill="#94a3b8" stroke="#475569"/><circle cx="-18" cy="-3" r="8" fill="#cbd5e1" stroke="#475569"/><rect x="2" y="-12" width="10" height="18" fill="#64748b"/><rect x="18" y="-6" width="16" height="20" fill="#475569"/></g>', GAVEL(160,92) if 'GAVEL' in dir() else '', PANGOLIN(96,124,.72),
  CHIP(250,72,'ผู้ทอดตลาดออกแทน','#a16207'), FLOOR('#713f12',.06), vignette('d3')]+person('W',292,'#ca8a04','#e8b896','star'))
open('/home/claude/work/s660.js','w').write(o)
