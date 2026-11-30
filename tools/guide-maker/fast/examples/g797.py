import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('fmclinic','[ภาพประกอบนิทาน เช้าที่คลินิก โทนฟ้าเขียว] ใบรับรองแพทย์จริง ปฏิทินลา 3 วัน',
 [bg('zg1x','#e0f2fe','#dcfce7','#7a9a9a',wall_tex=False), CALGRID(214,92,'ลาป่วย',{20:'#dc2626',21:'#dc2626',22:'#dc2626'},None,'#0369a1',70), '<g transform="translate(126 104)"><rect x="-18" y="-22" width="36" height="44" rx="2" fill="#fff" stroke="#0369a1" stroke-width="2"/><path d="M-6 -12h12M0 -18v12" stroke="#dc2626" stroke-width="3"/><path d="M-12 2h24M-12 8h18M-12 14h22" stroke="#bae6fd" stroke-width="2.4"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,797,'#fff',.5), vignette('zg1x')]+person('W',318,'#0284c7','#e8b896','laugh'))
o+=P('fmforged','[ภาพประกอบนิทาน บ่ายห้อง HR โทนแดงครีม] ใบรับรองจากเพจออนไลน์ ตราประทับปลอม โทรศัพท์ถามคลินิก',
 [bg('zg2x','#fee2e2','#fef3c7','#a88a7a'), '<g transform="translate(236 104)"><rect x="-32" y="-26" width="40" height="50" rx="2" fill="#fff" stroke="#b91c1c" stroke-width="2"/><path d="M-18 -16h12M-12 -22v12" stroke="#94a3b8" stroke-width="3"/><circle cx="-4" cy="12" r="8" fill="none" stroke="#b91c1c" stroke-width="2" stroke-dasharray="2 2"/><text x="-12" y="6" font-size="4.5" font-weight="900" text-anchor="middle" fill="#b91c1c">ไม่มีหมอคนนี้</text><rect x="14" y="-18" width="22" height="36" rx="4" fill="#0f172a"/><rect x="17" y="-13" width="16" height="24" rx="2" fill="#fecaca"/><text x="25" y="0" font-size="4.5" font-weight="900" text-anchor="middle" fill="#b91c1c">โทรถาม</text></g>', SEAL(128,104,'ใช้เอกสารปลอม','#b91c1c',-8,60),
  FLOOR('#7f1d1d',.07), vignette('zg2x')]+person('M',60,'#dc2626','#d8a882','sad'))
o+=P('fmafter','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงเหลือง] หนังสือชี้แจง ทนาย สลอธ',
 [bg('zg3x','#ede9fe','#fef9c3','#8a7aa8'), desk(240,134,100,'#7c3aed'), DOC(204,104,76,40,'หนังสือชี้แจง',[('ให้ทนายดูก่อนส่ง','#7c3aed')],'#6d28d9'), SLOTH(96,118,.7),
  FLOOR('#3b0764',.06), vignette('zg3x')]+person('W',292,'#7c3aed','#e8b896','smile'))
open('/home/claude/work/s797.js','w').write(o)
