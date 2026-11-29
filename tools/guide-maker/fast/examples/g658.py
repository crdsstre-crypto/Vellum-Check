import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vcrepair','[ภาพประกอบนิทาน เช้าหน้าร้านซีฟู้ด โทนฟ้าครีม] ป้ายปิดปรับปรุง นั่งร้าน วง 30 วัน',
 [bg('b1','#e0f2fe','#fef3c7','#7a9aa8',wall_tex=False), '<g transform="translate(236 100)"><rect x="-40" y="-14" width="80" height="28" rx="4" fill="#fde68a" stroke="#b45309" stroke-width="2"/><text y="4" font-size="8" font-weight="900" text-anchor="middle" fill="#92400e">ปิดปรับปรุง 45 วัน</text><path d="M-30 14v20M30 14v20" stroke="#78350f" stroke-width="3"/></g>',
  DAYRING(140,96,'30','วัน+',.7,'#0369a1',18), FLOOR('#0c4a6e',.06), DUST(7,658,'#fff',.5), vignette('b1')]+person('W',318,'#0284c7','#e8b896','star'))
o+=P('vchandover','[ภาพประกอบนิทาน บ่ายในร้าน โทนส้มม่วง] กุญแจร้านส่งต่อ แฟ้มภาษี ใบโอนกิจการ',
 [bg('b2','#ffedd5','#f3e8ff','#9a7a8a'), HANDOVER(236,100) if 'HANDOVER' in dir() else '', DOC(140,92,72,36,'แจ้งโอนกิจการ',[('ก่อน 15 วัน','#c2410c')],'#ea580c'),
  FLOOR('#7c2d12',.07), vignette('b2')]+person('M',60,'#ea580c','#d8a882','sad'))
o+=P('vcclosed','[ภาพประกอบนิทาน เย็นที่สรรพากร โทนเขียวมิ้นต์] คืนใบทะเบียน VAT ป้ายเลิกกิจการ หมีน้อย',
 [bg('b3','#dcfce7','#ccfbf1','#6a9a8a'), desk(240,134,100,'#047857'), VATCERT(246,94,'ใบทะเบียน VAT','#047857','คืน'), CAPY(96,124,.72),
  CHIP(160,86,'แจ้งเลิกใน 15 วัน','#047857'), FLOOR('#064e3b',.06), vignette('b3')]+person('W',292,'#059669','#e8b896','relief'))
open('/home/claude/work/s658.js','w').write(o)
