import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('itack','[ภาพประกอบนิทาน ร้านเครื่องใช้ไฟฟ้า ตู้เย็นพัดลมเรียง สมุดผ่อนรายเดือนมีตราประทับจ่ายแล้วบางช่อง นาฬิกาทรายหยุดกลางทาง โทนฟ้าน้ำแข็งกับเหลืองมะนาว แสงร้านสว่าง] ตู้เย็น สมุดผ่อน นาฬิกาทราย ชายยิ้ม (น้องม้วนขวา)',
 [bg('it1','#e0f2fe','#fef9c3','#a8a29e'), '<g transform="translate(232 58)"><rect width="30" height="64" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="2"/><path d="M0 24h30" stroke="#64748b"/><rect x="24" y="8" width="3" height="10" fill="#64748b"/></g><g transform="translate(276 96)"><circle r="14" fill="none" stroke="#64748b" stroke-width="2"/><path d="M0 -12l4 10l-8 0z M10 6l-10 -4l4 -8z" fill="#7dd3fc"/><rect x="-2" y="14" width="4" height="22" fill="#64748b"/></g>',
  SANDGLASS(326,96,'#0369a1',.9), PANDA(348,142,.36),
  LETTER(122,64,'อายุความสะดุดเมื่อ',['ลูกหนี้จ่ายบางส่วน/รับหนี้','เจ้าหนี้ฟ้อง ม.193/14','ผ่อนงวด ขอหนังสือได้ ม.193/16'],'#0369a1',124,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(7,5981,'#fff',.4), vignette('it1'), FG('r','#0c4a6e',.12)]+person('M',60,'#0ea5e9','#d8a882','happy'))
o+=P('itwithdraw','[ภาพประกอบนิทาน หน้าศาลยามบ่าย แฟ้มคำฟ้องถูกดึงกลับ ลูกศรวนย้อน ตราไม่รับฟ้อง ปฏิทินหกสิบวัน โทนม่วงพลัมกับเทาหิน แสงบ่าย] ศาล แฟ้มดึงกลับ ปฏิทิน หญิงงง (น้องม้วนซ้าย)',
 [bg('it2','#f3e8ff','#e7e5e4','#a8a29e'), COURTHOUSE(262,66,.55,'#7c3aed'), '<g transform="translate(320 70)"><rect width="30" height="38" fill="#fff" stroke="#7c3aed" stroke-width="2"/><path d="M-10 40c-14 -10 -6 -30 8 -28" stroke="#dc2626" stroke-width="3" fill="none"/><path d="M-4 8l2 6l-7 0z" fill="#dc2626"/></g>', DAYRING(330,128,'60','วัน',.55,'#7c3aed',14),
  LETTER(56,64,'ฟ้องแล้วถอน',['ถอน/ทิ้ง/ยกฟ้อง → ไม่สะดุด','ผิดศาล → ฟ้องใหม่ใน 60 วัน','อนุญาโตฯ ใช้อนุโลม ม.193/18'],'#7c3aed',146,-2,1,12),
  FLOOR('#4c1d95',.05), DUST(6,5982,'#fff',.4), vignette('it2')]+person('W',318,'#a855f7','#e8b88f','worried'))
o+=P('itflood','[ภาพประกอบนิทาน ฝนตกหนักน้ำท่วมถนนหน้าศาล ป้ายศาลปิด เรือเล็กพาย พวงมาลัยดอกไม้ไว้อาลัยมุมภาพ โทนน้ำเงินฝนกับเทา แสงฟ้าครึ้ม] ฝน ป้ายปิด พวงมาลัย ชายถือร่ม (น้องม้วนกลาง)',
 [bg('it3','#bfdbfe','#94a3b8','#475569'), rain(22,598), '<path d="M220 128h140v20h-140z" fill="#60a5fa" opacity=".55"/>', SIGN(240,68,60,'ศาลปิด','#dc2626','#fff',9,-4), '<g transform="translate(322 84)"><circle r="14" fill="none" stroke="#f8fafc" stroke-width="5" stroke-dasharray="4 3"/><circle r="5" fill="#fde68a"/></g>',
  STEPCARD(10,84,'1','เหตุสุดวิสัย','+30 วัน ม.193/19','#1d4ed8',ICON('clock','#1d4ed8')), ARROW(70,102,'#bfdbfe'),
  STEPCARD(80,84,'2','ลูกหนี้ตาย','+1 ปี ม.193/23','#475569',ICON('mail','#475569')),
  NOTEBAR(10,128,'ทวงทายาท/ผู้จัดการมรดก','#1d4ed8',140,-2),
  FLOOR('#000',.12), DUST(7,5983,'#bfdbfe',.45), vignette('it3')]+person('M',292,'#3b82f6','#d8a882','calm'))
open('/home/claude/work/s598.js','w').write(o)
