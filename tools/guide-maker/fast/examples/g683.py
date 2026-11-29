import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tswarehouse','[ภาพประกอบนิทาน เช้าหน้าโกดังเครื่องสำอาง โทนชมพูเทา] หนังสือคำสั่งค้น กล่องเอกสารถูกปิดผนึก',
 [bg('b1','#fce7f3','#e2e8f0','#9a7a8a',wall_tex=False), WAREHOUSEBLDG(236,104) if 'WAREHOUSEBLDG' in dir() else '', EVIDBOX(146,112,'#9d174d'),
  FLOOR('#831843',.06), DUST(7,683,'#fff',.5), vignette('b1')]+person('W',318,'#db2777','#e8b896','firm'))
o+=P('tsdoor','[ภาพประกอบนิทาน บ่ายหน้าประตูออฟฟิศ โทนแดงครีม] ประตูปิด ป้ายจำคุก 1 เดือน',
 [bg('b2','#fee2e2','#fef3c7','#a87a6a'), '<g transform="translate(236 102)"><rect x="-26" y="-40" width="52" height="72" rx="2" fill="#a16207" stroke="#78350f" stroke-width="2"/><circle cx="16" cy="0" r="3" fill="#fde68a"/><rect x="-18" y="-32" width="36" height="22" rx="2" fill="#78350f" opacity=".4"/></g>', FINESLIP(146,96,'5,000','#b91c1c'),
  FLOOR('#7f1d1d',.07), vignette('b2')]+person('M',60,'#b91c1c','#d8a882','sad'))
o+=P('tstranslate','[ภาพประกอบนิทาน เย็นที่โต๊ะแปลเอกสาร โทนฟ้าม่วง] สัญญาอังกฤษ ลูกศรแปลไทย เมียร์แคท',
 [bg('b3','#e0e7ff','#e0f2fe','#7a7aa8'), desk(240,134,100,'#4338ca'), DOC(220,86,60,32,'CONTRACT',[],'#64748b'), '<path d="M252 86h16l-4 -4M268 86l-4 4" stroke="#4338ca" stroke-width="2.4" fill="none"/>', DOC(296,90,56,30,'ฉบับแปลไทย',[],'#6366f1'), BEAVER(96,124,.72),
  FLOOR('#312e81',.06), vignette('b3')]+person('W',292,'#4f46e5','#e8b896','wink'))
open('/home/claude/work/s683.js','w').write(o)
