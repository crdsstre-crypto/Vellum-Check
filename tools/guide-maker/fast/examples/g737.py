import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lhfile','[ภาพประกอบนิทาน เช้าที่ศาลแรงงาน โทนฟ้าเขียว] โต๊ะรับฟ้องด้วยวาจา ใบบันทึกให้ลงชื่อ',
 [bg('ff1','#e0f2fe','#dcfce7','#7a9a9a',wall_tex=False), DOC(214,106,80,40,'บันทึกคำฟ้องวาจา',[('ลงชื่อโจทก์','#0369a1')],'#0284c7'), '<g transform="translate(128 106)"><path d="M-14 -16h28l-4 34h-20z" fill="#e2e8f0" stroke="#64748b"/><path d="M-10 -8h20M-10 0h20" stroke="#94a3b8"/><circle cy="-22" r="6" fill="#1d4ed8"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,737,'#fff',.5), vignette('ff1')]+person('W',318,'#0284c7','#e8b896','sad'))
o+=P('lhmiss','[ภาพประกอบนิทาน บ่ายที่โรงพยาบาล โทนชมพูเทา] ปฏิทินวันนัดถูกวง นาฬิกา ป้ายจำหน่ายคดี',
 [bg('ff2','#fce7f3','#e2e8f0','#9a8a8a'), CALGRID(236,92,'ธันวาคม',{5:'#dc2626'},None,'#be185d',70), SEAL(130,104,'จำหน่ายคดี','#dc2626',-8,58),
  FLOOR('#831843',.07), vignette('ff2')]+person('M',60,'#db2777','#d8a882','sleepy'))
o+=P('lhfix','[ภาพประกอบนิทาน เย็นที่ศาล โทนเหลืองม่วง] วง 7 วัน ใบรับรองแพทย์ นกพิราบ',
 [bg('ff3','#fef9c3','#ede9fe','#9a9a8a'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 112)"><rect x="-34" y="-18" width="32" height="36" rx="2" fill="#fff" stroke="#16a34a" stroke-width="2"/><path d="M-22 -8h8M-18 -12v8" stroke="#16a34a" stroke-width="3"/><path d="M-30 4h24M-30 10h18" stroke="#bbf7d0" stroke-width="2.4"/></g>', DAYRING(250,112,'7','วัน',.5,'#7c3aed',18), PIGEON(96,120,.9),
  FLOOR('#3b0764',.06), vignette('ff3')]+person('W',292,'#7c3aed','#e8b896','shock'))
open('/home/claude/work/s737.js','w').write(o)
