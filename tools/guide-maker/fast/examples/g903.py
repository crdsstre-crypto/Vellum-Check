import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('n17gold','[ภาพประกอบนิทาน เช้าที่หลุมเสาเข็มบ้านใหม่ ไหดินเปิดมีทองระยิบ พลั่ว โทนน้ำตาลดินกับทองอ่อน แสงแดดเช้าเฉียง] หลุมดิน ไหทอง พลั่ว หมุดเขต ตัวนิ่ม ชายดีใจ (น้องม้วนขวา)',
 [bg('n71','#fef3c7','#e7e5e4','#a8a29e'), '<ellipse cx="270" cy="140" rx="60" ry="10" fill="#78350f" opacity=".5"/><g transform="translate(250 104)"><path d="M6 0h28l6 10v20a10 10 0 0 1 -10 10h-20a10 10 0 0 1 -10 -10v-20z" fill="#b45309" stroke="#78350f" stroke-width="2"/>'+''.join(f'<circle cx="{10+i*7}" cy="{-2-(i%2)*4}" r="4" fill="#facc15" stroke="#ca8a04"/>' for i in range(4))+'</g><path d="M320 80l-16 60" stroke="#78350f" stroke-width="3"/><path d="M300 136l10 6l-4 8z" fill="#94a3b8"/>', PANGOLIN(214,142,.35,'#a16207'),
  LETTER(122,64,'ขุดเจอไหทอง',['ไม่มีเจ้าของ → ของแผ่นดิน','ส่งตำรวจ รับรางวัล 1/3 (ม.1328)'],'#a16207',124,-2,1,12),
  FLOOR('#78350f',.07), DUST(7,687,'#fde68a',.5), vignette('n71')]+person('M',60,'#d97706','#d8a882','joy'))
o+=P('n17police','[ภาพประกอบนิทาน บ่ายที่ห้องเก็บของกลางสถานีตำรวจ ทีวีติดป้าย สร้อยในถุงซิป กุญแจตู้ โทนกรมท่ากับฟ้าน้ำแข็ง แสงไฟห้องเก็บ] ทีวี ถุงสร้อย ป้ายของกลาง กุญแจ สุนัข หญิงตื่นตัว (น้องม้วนซ้าย)',
 [bg('n72','#e0f2fe','#e2e8f0','#9ca3af'), '<g transform="translate(222 80)"><rect width="56" height="36" rx="3" fill="#1e293b"/><rect x="4" y="4" width="48" height="26" fill="#334155"/><rect x="34" y="40" width="30" height="12" rx="2" fill="#fff" stroke="#1d4ed8"/><text x="49" y="49" text-anchor="middle" font-size="6" fill="#1d4ed8" font-family="sans-serif" font-weight="900">ของกลาง</text></g>', '<g transform="translate(296 108)"><rect width="22" height="26" rx="3" fill="#e0f2fe" stroke="#64748b"/><circle cx="11" cy="14" r="6" fill="none" stroke="#facc15" stroke-width="2"/></g>', dog(170,150,'#d6a46a',.6),
  LETTER(56,64,'ของกลางที่ตำรวจเก็บ',['เรียกคืนใน 1 ปี','ไม่รู้ตัวเจ้าของ → 5 ปี (ม.1327)'],'#1d4ed8',132,-2,1,12),
  FLOOR('#1e3a8a',.06), DUST(7,688,'#fff',.4), vignette('n72')]+person('W',318,'#3b82f6','#e8b88f','alert'))
o+=P('n17under','[ภาพประกอบนิทาน เย็นข้างบ้าน ภาพตัดดินเห็นท่อลอดใต้ดิน สายไฟพาดเหนือหลังคา โทนเขียวหญ้ากับส้มอาทิตย์ตก แสงเย็น] ภาพตัดดิน ท่อ สายไฟ ป้ายที่ดิน นก ชายมีหวัง (น้องม้วนกลาง)',
 [bg('n73','#dcfce7','#fed7aa','#a8a29e'), '<rect x="200" y="118" width="160" height="28" fill="#a16207" opacity=".35"/><rect x="214" y="128" width="120" height="8" rx="4" fill="#64748b"/><path d="M200 70 q80 20 160 0" stroke="#1f2937" stroke-width="2" fill="none"/><path d="M296 118v-22l14 -12l14 12v22z" fill="#fde68a" stroke="#a16207"/>', bird(240,78,'#f59e0b'),
  STEPCARD(10,84,'1','กรรมสิทธิ์ที่ดิน','เหนือ + ใต้ดิน (ม.1335)','#15803d',ICON('shield','#15803d')), ARROW(70,102,'#15803d'),
  STEPCARD(80,84,'2','ที่รกร้าง','ตามกฎหมายที่ดิน (ม.1334)','#c2410c',ICON('mag','#c2410c')),
  NOTEBAR(10,128,'ยอมให้ท่อผ่าน → ทำเป็นหนังสือ','#15803d',124,-2),
  FLOOR('#14532d',.05), DUST(7,689,'#fff',.45), vignette('n73')]+person('M',292,'#22c55e','#c99a74','hopeful'))
open('/home/claude/work/s903.js','w').write(o)
