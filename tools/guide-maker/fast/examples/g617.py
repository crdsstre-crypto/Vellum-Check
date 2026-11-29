import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cnnowrite','[ภาพประกอบนิทาน ไซต์บ้านน็อคดาวน์ โครงเหล็กครึ่งหลัง มือถือแชตตกลงราคา สลิปมัดจำห้าหมื่น ไม่มีสัญญากระดาษ โทนส้มอิฐกับฟ้าใส แสงเช้า] โครงบ้าน มือถือ สลิป ลามะ ชายงง (น้องม้วนขวา)',
 [bg('cn1','#ffedd5','#e0f2fe','#a8a29e'), '<g transform="translate(232 64)" stroke="#64748b" stroke-width="3" fill="none"><path d="M0 60v-40l36 -22l36 22v40M0 20h72M18 60v-34M54 60v-34"/></g>', '<g transform="translate(312 84)"><rect width="26" height="44" rx="4" fill="#1e293b"/><rect x="3" y="5" width="20" height="30" fill="#ecfdf5"/><rect x="5" y="9" width="12" height="5" rx="2" fill="#86efac"/><rect x="9" y="17" width="12" height="5" rx="2" fill="#bae6fd"/><rect x="5" y="25" width="10" height="5" rx="2" fill="#86efac"/></g>', ALPACA(348,142,.32),
  LETTER(122,64,'ไม่มีสัญญากระดาษ',['ผู้บริโภคฟ้องได้ ม.10','มัดจำแล้ว บังคับทำตามแบบได้','สืบพยานบุคคลได้'],'#c2410c',124,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,6171,'#fff',.4), vignette('cn1'), FG('r','#7c2d12',.12)]+person('M',60,'#f97316','#d8a882','worried'))
o+=P('cngood','[ภาพประกอบนิทาน ตาชั่งความสุจริต ฝั่งหนึ่งถุงต้นทุน อีกฝั่งหัวใจลูกค้า เส้นกราฟราคาเหล็กพุ่ง โทนเขียวทีลกับชมพู แสงนุ่ม] ตาชั่ง ถุงเงิน หัวใจ กราฟ หญิงคิด (น้องม้วนซ้าย)',
 [bg('cn2','#ccfbf1','#fce7f3','#a8a29e'), JSCALE(262,64,4,'#0f766e','',''), '<g transform="translate(240 100)"><path d="M0 0c-6 -8 6 -14 10 -6c4 -8 16 -2 10 6l-10 10z" fill="#f472b6"/></g>', '<g transform="translate(300 100)"><path d="M0 30l12 -10l10 6l16 -24" stroke="#dc2626" stroke-width="3" fill="none"/><path d="M38 2l-6 0l6 6z" fill="#dc2626"/></g>',
  LETTER(56,64,'ร้านต้องสุจริต',['ใช้สิทธิ/ชำระหนี้โดยสุจริต ม.12','ตามมาตรฐานการค้าที่เหมาะสม','ต้นทุนขึ้นไม่ใช่เหตุทิ้งงาน'],'#0f766e',146,-2,1,12),
  FLOOR('#134e4a',.05), DUST(6,6172,'#fff',.4), vignette('cn2')]+person('W',318,'#14b8a6','#e8b88f','calm'))
o+=P('cnofficer','[ภาพประกอบนิทาน ห้องไกล่เกลี่ยศาลคดีผู้บริโภค เจ้าพนักงานคดีถือแฟ้ม หนังสือเรียกส่งเอกสาร ป้ายประธานศาลอุทธรณ์ชี้ขาด โทนม่วงอ่อนกับเหลือง แสงห้องประชุม] แฟ้ม หนังสือ ป้าย ชายตั้งใจ (น้องม้วนกลาง)',
 [bg('cn3','#ede9fe','#fef9c3','#57534e'), envelope(240,72,.9,'#fffaf0','#e6dccb',-4,'#7c3aed'), SIGN(286,66,60,'คดีผู้บริโภค','#7c3aed','#fff',7,0), '<g transform="translate(296 96)"><rect width="34" height="28" fill="#c4b5fd" stroke="#6d28d9"/><rect x="4" y="4" width="26" height="4" fill="#fff"/></g>',
  STEPCARD(10,84,'1','เจ้าพนักงานคดี','เรียกส่งเอกสาร ม.4','#7c3aed',ICON('mail','#7c3aed')), ARROW(70,102,'#ede9fe'),
  STEPCARD(80,84,'2','ใช่คดีผู้บริโภคไหม','ประธานศาลอุทธรณ์ ม.8','#ca8a04',ICON('mag','#ca8a04')),
  NOTEBAR(10,128,'ผิดระเบียบ ศาลให้แก้ ม.9','#7c3aed',140,-2),
  FLOOR('#000',.12), DUST(7,6173,'#ede9fe',.45), vignette('cn3')]+person('M',292,'#8b5cf6','#d8a882','calm'))
open('/home/claude/work/s617.js','w').write(o)
