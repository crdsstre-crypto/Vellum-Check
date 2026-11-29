import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cogym','[ภาพประกอบนิทาน เช้าหน้าฟิตเนสปิด โทนม่วงเทา] ประตูปิดป้ายปิดกิจการ ดัมเบล',
 [bg('ee1','#ede9fe','#e2e8f0','#8a7aa8',wall_tex=False), '<g transform="translate(214 112)"><rect x="-34" y="-30" width="68" height="54" fill="#cbd5e1" stroke="#475569" stroke-width="2"/><path d="M-34 -30l68 54M34 -30l-68 54" stroke="#475569" stroke-width="1.6" opacity=".5"/><rect x="-24" y="-8" width="48" height="14" rx="2" fill="#fff" stroke="#dc2626"/><text y="2" font-size="6.5" font-weight="900" text-anchor="middle" fill="#dc2626">ปิดกิจการ</text></g>', '<g transform="translate(128 108)"><rect x="-14" y="-2" width="28" height="4" fill="#475569"/><rect x="-20" y="-8" width="6" height="16" rx="1" fill="#7c3aed"/><rect x="14" y="-8" width="6" height="16" rx="1" fill="#7c3aed"/></g>',
  FLOOR('#3b0764',.06), DUST(7,736,'#fff',.5), vignette('ee1')]+person('W',318,'#7c3aed','#e8b896','smile'))
o+=P('cocall','[ภาพประกอบนิทาน บ่ายที่โต๊ะสมาชิก โทนฟ้าครีม] โทรศัพท์จากเจ้าพนักงาน แฟ้มหลักฐาน',
 [bg('ee2','#e0f2fe','#fef3c7','#7a8aa8'), DOC(240,96,80,40,'หลักฐานสมาชิก',[('สัญญา+สลิป','#0369a1')],'#0284c7'), '<g transform="translate(130 106)"><rect x="-12" y="-22" width="24" height="42" rx="4" fill="#0f172a"/><rect x="-9" y="-17" width="18" height="30" rx="2" fill="#bae6fd"/><path d="M-4 -4a6 6 0 0 1 8 0" stroke="#0369a1" stroke-width="2" fill="none"/></g>',
  FLOOR('#0c4a6e',.07), vignette('ee2')]+person('M',60,'#0284c7','#d8a882','star'))
o+=P('corules','[ภาพประกอบนิทาน เย็นที่ห้องศาล โทนเหลืองชมพู] ข้อกำหนดประธานศาลฎีกา กลุ่มคน กระต่าย',
 [bg('ee3','#fef9c3','#fce7f3','#9a9a8a'), desk(240,134,100,'#a16207'), '<g transform="translate(206 112)"><rect x="-34" y="-22" width="36" height="42" rx="2" fill="#fffbeb" stroke="#a16207" stroke-width="2"/><text x="-16" y="-8" font-size="6" font-weight="900" text-anchor="middle" fill="#a16207">ข้อกำหนด</text>'+''.join(f'<circle cx="{10+(i%3)*9}" cy="{-8+(i//3)*12}" r="4" fill="#{["fda4af","93c5fd","fde68a","86efac","c4b5fd","fda4af"][i]}"/>' for i in range(6))+'</g>', RABBIT(96,122,.75),
  FLOOR('#713f12',.06), vignette('ee3')]+person('W',292,'#ca8a04','#e8b896','relief'))
open('/home/claude/work/s736.js','w').write(o)
