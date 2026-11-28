import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cainvite','[ภาพประกอบนิทาน ห้องพิจารณาศาล บัลลังก์ไม้ แฟ้มคดีงานไม้ตกแต่ง ตัวอย่างไม้วีเนียร์วางบนโต๊ะ คำขอร่วมสองลายเซ็น โทนน้ำตาลไม้โอ๊คกับเขียวหยก แสงหน้าต่างสูง] บัลลังก์ แผ่นไม้ คำขอร่วม แพะ ชายยิ้ม (น้องม้วนขวา)',
 [bg('ca1','#fef3c7','#d1fae5','#a8a29e'), '<g transform="translate(232 62)"><rect width="100" height="22" rx="3" fill="#92400e"/><rect x="40" y="-14" width="20" height="16" rx="3" fill="#b45309"/></g>', ''.join(f'<rect x="{236+i*16}" y="{100}" width="12" height="36" rx="2" fill="{c}" stroke="#78350f"/>' for i,c in enumerate(['#d6a46b','#b7791f','#e7c08f'])), '<g transform="translate(292 96) rotate(4)"><rect width="40" height="40" fill="#fff" stroke="#047857" stroke-width="2"/><text x="20" y="12" text-anchor="middle" font-size="6.5" fill="#047857" font-family="sans-serif" font-weight="900">คำขอร่วม</text><path d="M6 30c3 -4 6 2 9 -2M24 30c3 -4 6 2 9 -2" stroke="#2563eb" stroke-width="1.4" fill="none"/></g>', GOAT(346,142,.34),
  LETTER(122,64,'ส่งให้คนกลางชี้',['คดีศาลชั้นต้น ตกลงได้ ม.210','ยื่นคำขอร่วม ศาลอนุญาต','ไม่กำหนดประเด็น → อนุญาโตฯ กำหนด'],'#92400e',124,-2,1,12),
  FLOOR('#451a03',.05), DUST(7,6071,'#fff',.4), vignette('ca1'), FG('r','#451a03',.12)]+person('M',60,'#b45309','#d8a882','happy'))
o+=P('caappoint','[ภาพประกอบนิทาน ห้องประชุมเล็กข้างศาล เก้าอี้สามตัวป้ายชื่ออนุญาโตตุลาการ ตาชั่งยุติธรรม หนังสือตั้งลงวันที่ โทนม่วงเข้มกับทอง แสงนุ่ม] เก้าอี้สามตัว ตาชั่ง หนังสือตั้ง หญิงกังวล (น้องม้วนซ้าย)',
 [bg('ca2','#ede9fe','#fef3c7','#a8a29e'), ''.join(f'<g transform="translate({236+i*30} 92)"><rect width="22" height="26" rx="3" fill="#7c3aed"/><rect x="2" y="26" width="3" height="14" fill="#4c1d95"/><rect x="17" y="26" width="3" height="14" fill="#4c1d95"/><rect x="2" y="-8" width="18" height="8" rx="2" fill="#fef3c7" stroke="#7c3aed"/></g>' for i in range(3)), JSCALE(278,58,6,'#a16207','',''),
  LETTER(56,64,'ตั้งอนุญาโตตุลาการ',['ฝ่ายละคน จำเลยร่วมตั้งคนเดียว','ศาลตั้งใครโดยไม่ยอมไม่ได้','ตั้งแล้วถอนไม่ได้ เว้นอีกฝ่ายยอม'],'#6d28d9',146,-2,1,12),
  FLOOR('#4c1d95',.05), DUST(6,6072,'#fff',.4), vignette('ca2')]+person('W',318,'#8b5cf6','#e8b88f','worried'))
o+=P('cafee','[ภาพประกอบนิทาน เย็นโต๊ะทนาย กระปุกเงินค่าธรรมเนียม ใบแจ้งหนี้อนุญาโตตุลาการ คำร้องต่อศาลมีตรา โทนเขียวมะนาวกับเทา แสงโคมไฟ] กระปุก ใบแจ้งหนี้ ชายอึ้ง (น้องม้วนกลาง)',
 [bg('ca3','#ecfccb','#e5e7eb','#57534e'), PIGGY(250,104,.9,'#bef264','ค่า'), '<g transform="translate(296 72) rotate(5)"><rect width="38" height="48" fill="#fff" stroke="#4d7c0f" stroke-width="2"/><text x="19" y="14" text-anchor="middle" font-size="6.5" fill="#4d7c0f" font-family="sans-serif" font-weight="900">ค่าตอบแทน</text><path d="M6 24h26M6 32h20" stroke="#cbd5e1"/></g>',
  STEPCARD(10,84,'1','ไม่ตกลงค่าธรรมเนียม','อนุญาโตฯ ร้องศาล','#4d7c0f',ICON('coin','#4d7c0f')), ARROW(70,102,'#ecfccb'),
  STEPCARD(80,84,'2','ศาลสั่ง','ตามที่เห็นสมควร ม.214','#334155',ICON('pen','#334155')),
  NOTEBAR(10,128,'เขียนจำนวนและใครจ่ายไว้ก่อน','#4d7c0f',140,-2),
  FLOOR('#000',.12), DUST(7,6073,'#ecfccb',.45), vignette('ca3')]+person('M',292,'#65a30d','#d8a882','worried'))
open('/home/claude/work/s607.js','w').write(o)
