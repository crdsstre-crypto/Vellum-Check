import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('tcoffice','[ภาพประกอบนิทาน เช้าที่บริษัททัวร์ โทนฟ้าชมพู] ป้ายยกเลิกเพราะคนไม่ครบ ใบเสร็จ 156,000',
 [bg('zo7','#e0f2fe','#fce7f3','#7a8aa8',wall_tex=False), DOC(214,104,84,44,'ทัวร์ JP-1201',[('ยกเลิก: คนไม่ครบ','#dc2626'),('จ่ายแล้ว 156,000','#0369a1')],'#0284c7'), '<g transform="translate(128 102)"><path d="M-24 0l20 -6 8 -16 4 2 -4 16 16 -2 4 4 -18 6 4 12 -4 2 -8 -10 -18 4z" fill="#f8fafc" stroke="#475569" stroke-width="1.6"/><path d="M-26 -16l52 32" stroke="#dc2626" stroke-width="3"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,786,'#fff',.5), vignette('zo7')]+person('W',318,'#0284c7','#e8b896','star'))
o+=P('tcclaim','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเหลืองม่วง] เงินคืนเต็มกับเงินคืน 70% เทียบ ใบเสร็จโรงแรม',
 [bg('zo8','#fef9c3','#ede9fe','#9a9a7a'), '<g transform="translate(236 104)"><rect x="-40" y="-20" width="34" height="40" rx="3" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/><text x="-23" y="-6" font-size="5.5" font-weight="900" text-anchor="middle" fill="#b91c1c">บริษัทเสนอ</text><text x="-23" y="8" font-size="9" font-weight="900" text-anchor="middle" fill="#b91c1c">70%</text><rect x="6" y="-20" width="34" height="40" rx="3" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><text x="23" y="-6" font-size="5.5" font-weight="900" text-anchor="middle" fill="#15803d">หลักกฎหมาย</text><text x="23" y="6" font-size="8" font-weight="900" text-anchor="middle" fill="#15803d">100%</text><text x="23" y="14" font-size="5" font-weight="900" text-anchor="middle" fill="#15803d">+ดอกเบี้ย</text></g>', SEAL(128,104,'ฐานะเดิม','#7c3aed',-8,50),
  FLOOR('#3b0764',.07), vignette('zo8')]+person('M',60,'#7c3aed','#d8a882','shock'))
o+=P('tcterms','[ภาพประกอบนิทาน เย็นที่บ้าน โทนส้มเขียว] เช็กลิสต์ก่อนจองทัวร์ นกกระทุงถือกระเป๋า',
 [bg('zo9','#ffedd5','#dcfce7','#a8988a'), desk(240,134,100,'#c2410c'), LETTER(204,98,'ก่อนจองทัวร์',['ยกเลิกโดยบริษัท','คนขั้นต่ำต่อกรุ๊ป','กำหนดคืนเงิน','เลขใบอนุญาต'],'#c2410c',84,-2,1,11), PELICAN(96,118,.85),
  FLOOR('#7c2d12',.06), vignette('zo9')]+person('W',292,'#ea580c','#e8b896','hmm'))
open('/home/claude/work/s786.js','w').write(o)
