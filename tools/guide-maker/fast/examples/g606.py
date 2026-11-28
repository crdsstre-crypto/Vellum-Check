import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('mgold','[ภาพประกอบนิทาน ร้านอาหารสองสาขา ป้ายหน้าร้านคู่ หนังสือรับรองห้างมีชื่อผู้จัดการเก่า ปฏิทินวงสิบสี่วัน ตราห้างกลม โทนแดงพริกกับครีม แสงไฟร้านอุ่น] ป้ายสาขา หนังสือรับรอง ปฏิทิน ตรา สล็อธ ชายลังเล (น้องม้วนขวา)',
 [bg('mg1','#fee2e2','#fffbeb','#a8a29e'), SHOPFRONT(232,62,46,'#b91c1c','สาขา1'), SHOPFRONT(282,62,46,'#b91c1c','สาขา2'), CALGRID(236,104,'14 วัน',{1:'#fca5a5',14:'#dc2626'},None,'#b91c1c',54), SLOTH(346,142,.36),
  LETTER(122,64,'เปลี่ยนผู้จัดการ',['จดภายใน 14 วัน ม.1064/2','ห้างจำกัด ม.1078/2','ทะเบียนมีชื่อ + ข้อจำกัด'],'#b91c1c',124,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,6061,'#fff',.4), vignette('mg1'), FG('r','#7f1d1d',.12)]+person('M',60,'#ef4444','#d8a882','worried'))
o+=P('mgsign','[ภาพประกอบนิทาน โกดังวัตถุดิบ ลังผักและกระสอบข้าว ใบสั่งซื้อสามแสนประทับตราห้าง มือผู้จัดการเก่าถือตรา โทนส้มอิฐกับเขียวผัก แสงโกดัง] ลังผัก ใบสั่งซื้อ ตรา หญิงตกใจ (น้องม้วนซ้าย)',
 [bg('mg2','#ffedd5','#dcfce7','#a8a29e'), ''.join(f'<rect x="{232+(i%3)*24}" y="{100+(i//3)*-18}" width="22" height="16" fill="#d6b48a" stroke="#92400e"/>' for i in range(5)), '<g transform="translate(300 70) rotate(5)"><rect width="40" height="50" fill="#fff" stroke="#c2410c" stroke-width="2"/><text x="20" y="16" text-anchor="middle" font-size="8" fill="#c2410c" font-family="sans-serif" font-weight="900">฿300k</text><circle cx="26" cy="36" r="8" fill="none" stroke="#dc2626" stroke-width="2"/></g>',
  LETTER(56,64,'ผู้จัดการเก่าเซ็น',['ยังไม่จด อ้างคนนอกไม่ได้','คนสุจริต อ้างไม่มีอำนาจไม่ได้','ซัพรู้แล้ว อาจไม่คุ้มครอง'],'#c2410c',146,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(6,6062,'#fff',.4), vignette('mg2')]+person('W',318,'#f97316','#e8b88f','worried'))
o+=P('mgregister','[ภาพประกอบนิทาน เช้าสำนักงานทะเบียนธุรกิจ แบบฟอร์มจดเปลี่ยน ตราห้างกับกุญแจคืนในกล่อง จดหมายแจ้งคู่ค้า โทนฟ้าทะเลกับเหลืองอ่อน แสงเช้า] ฟอร์ม กล่องกุญแจ จดหมาย ชายมั่นใจ (น้องม้วนกลาง)',
 [bg('mg3','#cffafe','#fef9c3','#57534e'), '<g transform="translate(236 70)"><rect width="44" height="56" fill="#fff" stroke="#0e7490" stroke-width="2"/><text x="22" y="14" text-anchor="middle" font-size="6.5" fill="#0e7490" font-family="sans-serif" font-weight="900">จดเปลี่ยน</text>'+''.join(f'<rect x="6" y="{22+i*9}" width="32" height="5" fill="#e0f2fe"/>' for i in range(3))+'</g>', '<g transform="translate(290 96)"><rect width="34" height="24" rx="3" fill="#a16207"/><circle cx="12" cy="12" r="6" fill="#fde68a"/><path d="M18 12h10" stroke="#fde68a" stroke-width="3"/></g>',
  STEPCARD(10,84,'1','เก็บตรา/รหัสคืน','แจ้งธนาคาร','#0e7490',ICON('shield','#0e7490')), ARROW(70,102,'#cffafe'),
  STEPCARD(80,84,'2','แจ้งคู่ค้า','เป็นหนังสือ','#ca8a04',ICON('mail','#ca8a04')),
  NOTEBAR(10,128,'ได้เงินก่อนจด ไม่ต้องคืน ม.1023','#0e7490',156,-2),
  FLOOR('#000',.12), DUST(7,6063,'#cffafe',.45), vignette('mg3')]+person('M',292,'#06b6d4','#d8a882','calm'))
open('/home/claude/work/s606.js','w').write(o)
