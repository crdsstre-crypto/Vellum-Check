import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bnnaem','[ภาพประกอบนิทาน เช้าที่ร้านของฝาก โทนชมพูครีม] ห่อแหนมเรียง ป้ายประกาศห้ามขาย',
 [bg('bb1','#fce7f3','#fef3c7','#9a8a8a',wall_tex=False), '<g transform="translate(222 112)">'+''.join(f'<g transform="translate({-30+i*20} {(i%2)*-6})"><rect x="-8" y="-12" width="16" height="24" rx="3" fill="#bbf7d0" stroke="#15803d"/><path d="M-8 -4h16M-8 4h16" stroke="#dc2626" stroke-width="1.6"/></g>' for i in range(4))+'</g>', '<g transform="translate(136 102)"><circle r="17" fill="#fff" stroke="#dc2626" stroke-width="4"/><path d="M-12 12l24 -24" stroke="#dc2626" stroke-width="4"/><text y="4" font-size="6.5" font-weight="900" text-anchor="middle" fill="#7f1d1d">ห้ามขาย</text></g>',
  FLOOR('#831843',.06), DUST(7,709,'#fff',.5), vignette('bb1')]+person('W',318,'#db2777','#e8b896','laugh'))
o+=P('bnfridge','[ภาพประกอบนิทาน บ่ายที่ตู้แช่ โทนฟ้าเย็น] ตู้แช่ เทอร์โมมิเตอร์สูงเกิน',
 [bg('bb2','#e0f2fe','#f1f5f9','#7a8aa8'), '<g transform="translate(236 98)"><rect x="-30" y="-34" width="60" height="68" rx="4" fill="#f8fafc" stroke="#0369a1" stroke-width="2.4"/><path d="M-30 0h60" stroke="#0369a1" stroke-width="2"/><rect x="22" y="-24" width="3" height="14" rx="1.5" fill="#0369a1"/><rect x="22" y="8" width="3" height="14" rx="1.5" fill="#0369a1"/></g>', THERMO(146,100) if 'THERMO' in dir() else '',
  FLOOR('#0c4a6e',.07), vignette('bb2')]+person('M',60,'#0284c7','#d8a882','firm'))
o+=P('bnsummon','[ภาพประกอบนิทาน เย็นที่โต๊ะเจ้าของร้าน โทนม่วงเหลือง] หนังสือเรียกจากคณะกรรมการอาหาร แบบบันทึกอุณหภูมิ',
 [bg('bb3','#ede9fe','#fef9c3','#8a7aa8'), desk(240,134,100,'#7c3aed'), SUMMONS(200,114,'#7c3aed','หนังสือเรียก','คณะกรรมการอาหาร'), HIPPO(96,122,.75),
  FLOOR('#3b0764',.06), vignette('bb3')]+person('W',292,'#7c3aed','#e8b896','wink'))
open('/home/claude/work/s709.js','w').write(o)
