import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('o22form','[ภาพประกอบนิทาน เช้าที่สำนักงานเขต ทะเบียนสมรส สัญญาก่อนสมรสแนบท้าย พยานสองคน โทนชมพูพาสเทลกับฟ้าใส แสงเช้า] ทะเบียนสมรส สัญญาแนบ พยานสองคน แหวน หนูแฮมสเตอร์ ชายมั่นใจ (น้องม้วนขวา)',
 [bg('o21','#fce7f3','#e0f2fe','#a8a29e'), '<g transform="translate(226 74)"><rect width="46" height="56" rx="2" fill="#fff" stroke="#be185d" stroke-width="2"/><text x="23" y="14" text-anchor="middle" font-size="6" fill="#be185d" font-family="sans-serif" font-weight="900">ทะเบียนสมรส</text><rect x="30" y="34" width="22" height="28" rx="2" fill="#fbcfe8" stroke="#be185d" transform="rotate(8 30 34)"/></g>', ''.join(f'<g transform="translate({296+i*20} 104)"><circle cx="6" cy="0" r="6" fill="#f9a8d4"/><rect x="0" y="6" width="12" height="18" rx="5" fill="#f9a8d4"/></g>' for i in range(2)), HAMSTER(214,148,.32),
  LETTER(122,132,'ทำสัญญาก่อนแต่ง',['จดทะเบียนพร้อมกัน + พยาน 2 คน (ม.1466)'],'#be185d',150,-2,1,12),
  FLOOR('#831843',.05), DUST(7,793,'#fff',.45), vignette('o21')]+person('M',60,'#ec4899','#d8a882','proud'))
o+=P('o22change','[ภาพประกอบนิทาน บ่ายที่ศาลครอบครัว คำร้องขอแก้สัญญาก่อนสมรส ปากกาแก้ ตาชั่ง โทนเขียวมรกตกับครีม แสงบ่าย] คำร้อง ปากกา ตาชั่ง ถ้วยกาแฟ ลูกเพนกวิน หญิงสงบ (น้องม้วนซ้าย)',
 [bg('o22','#d1fae5','#fefce8','#a8a29e'), '<g transform="translate(224 76) rotate(-4)"><rect width="42" height="50" rx="2" fill="#fff" stroke="#047857" stroke-width="2"/><text x="21" y="14" text-anchor="middle" font-size="7" fill="#047857" font-family="sans-serif" font-weight="900">คำร้อง</text><path d="M8 30l26 0M8 38l20 0" stroke="#a7f3d0" stroke-width="3"/></g>', JSCALE(300,86,0,'#047857','',''), cup(290,128,'#fff','#92400e'), PENGUIN(170,140,.32),
  LETTER(56,64,'แต่งแล้วอยากแก้',['ต้องได้รับอนุญาตศาล (ม.1467)','ไม่กระทบคนนอกสุจริต (ม.1468)'],'#047857',130,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,794,'#fff',.4), vignette('o22')]+person('W',318,'#10b981','#e8b88f','calm'))
o+=P('o22gift','[ภาพประกอบนิทาน เย็นที่โรงจอดรถบ้าน กุญแจรถผูกโบ หนังสือยกให้ ปฏิทิน 1 ปี โทนส้มอิฐกับฟ้าคราม แสงเย็น] รถผูกโบ กุญแจ หนังสือยกให้ ปฏิทิน ลูกวัว ชายหนักแน่น (น้องม้วนกลาง)',
 [bg('o23','#ffedd5','#dbeafe','#a8a29e'), '<g transform="translate(222 104)"><rect y="10" width="70" height="20" rx="6" fill="#0ea5e9"/><path d="M12 10l10 -12h26l10 12z" fill="#38bdf8"/><circle cx="16" cy="32" r="6" fill="#1e293b"/><circle cx="54" cy="32" r="6" fill="#1e293b"/><path d="M30 -2l5 -6l5 6l-5 6z" fill="#dc2626"/></g>', DAYRING(316,80,'1','ปี',.5,'#c2410c',15), CALF(330,140,.3),
  STEPCARD(10,84,'1','สัญญาระหว่างสมรส','บอกล้างได้ (ม.1469)','#c2410c',ICON('pen','#c2410c')), ARROW(70,102,'#c2410c'),
  STEPCARD(80,84,'2','หลังหย่า','ภายใน 1 ปี','#0369a1',ICON('clock','#0369a1')),
  NOTEBAR(10,128,'ผู้ซื้อสุจริตจากภายนอกไม่กระทบ','#c2410c',124,-2),
  FLOOR('#7c2d12',.05), DUST(7,795,'#fff',.45), vignette('o23')]+person('M',292,'#f97316','#c99a74','firm',glasses=True))
open('/home/claude/work/s930.js','w').write(o)
