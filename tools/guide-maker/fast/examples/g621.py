import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lkcold','[ภาพประกอบนิทาน ซูเปอร์มาร์เก็ตยามค่ำ ไฟดับครึ่งร้าน ประตูกระจกล็อกโซ่ ป้ายห้องน้ำมีแสงลอด นาฬิกาสี่ทุ่ม โทนน้ำเงินกลางคืนกับเหลืองไฟ แสงไฟฉุกเฉิน] ประตูล็อก ห้องน้ำ นาฬิกา แมวน้อย ชายเกาหัว (น้องม้วนขวา)',
 [bg('lk1','#1e3a8a','#fde68a','#57534e'), '<g transform="translate(236 60)"><rect width="50" height="76" fill="#bae6fd" opacity=".45" stroke="#e2e8f0" stroke-width="3"/><path d="M14 40h22" stroke="#94a3b8" stroke-width="4"/><circle cx="25" cy="48" r="6" fill="none" stroke="#facc15" stroke-width="3"/></g>', '<g transform="translate(300 74)"><rect width="32" height="50" fill="#334155"/><rect x="0" y="48" width="32" height="3" fill="#fde68a"/><text x="16" y="20" text-anchor="middle" font-size="7" fill="#fde68a" font-family="sans-serif" font-weight="900">WC</text></g>', wallclock(316,56,10), KITTEN(348,142,.34),
  LETTER(122,64,'ล็อกคนไว้ในร้าน',['ประมาทจนถูกกักขัง ม.311','คุก ≤ 1 ปี ปรับ ≤ 2 หมื่น','ตั้งใจขัง ม.310 หนักกว่า'],'#1e3a8a',124,-2,1,12),
  FLOOR('#0f172a',.05), DUST(7,6211,'#fff',.4), vignette('lk1'), FG('r','#0f172a',.12)]+person('M',60,'#3b82f6','#d8a882','worried'))
o+=P('lkclose','[ภาพประกอบนิทาน ประตูห้องเย็นสแตนเลส น้ำแข็งเกาะ กลอนด้านในหัก เทอร์โมมิเตอร์ลบสิบ ไอเย็นลอย โทนฟ้าน้ำแข็งกับขาว แสงเย็นจัด] ประตูห้องเย็น กลอนหัก เทอร์โม หญิงตกใจ (น้องม้วนซ้าย)',
 [bg('lk2','#e0f2fe','#f8fafc','#a8a29e'), '<g transform="translate(236 58)"><rect width="60" height="78" rx="4" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/><rect x="44" y="34" width="12" height="6" fill="#64748b"/><path d="M48 44l6 6" stroke="#dc2626" stroke-width="3"/>'+''.join(f'<path d="M{6+i*12} 4l4 6l-4 6" stroke="#fff" stroke-width="2" fill="none"/>' for i in range(4))+'</g>', THERMO(316,70,'-10°','#0ea5e9'),
  LETTER(56,64,'ติดห้องเย็น',['ถ้าสาหัส → โทษ ม.300','ถ้าตาย → โทษ ม.291','กลอนเสียไม่ซ่อม เสี่ยงประมาท'],'#0369a1',146,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(6,6212,'#fff',.4), vignette('lk2')]+person('W',318,'#0ea5e9','#e8b88f','worried'))
o+=P('lkharm','[ภาพประกอบนิทาน เช้าหน้าร้าน คลิปบอร์ดเช็กลิสต์ปิดร้านติ๊กครบ ไมโครโฟนประกาศ กริ่งฉุกเฉินสีแดง ไฟฉาย โทนเขียวสดกับส้ม แสงเช้า] เช็กลิสต์ ไมค์ กริ่ง ชายมั่นใจ (น้องม้วนกลาง)',
 [bg('lk3','#dcfce7','#ffedd5','#57534e'), '<g transform="translate(240 66)"><rect width="40" height="56" rx="3" fill="#fef3c7" stroke="#92400e" stroke-width="2"/><rect x="13" y="-5" width="14" height="8" rx="2" fill="#92400e"/>'+''.join(f'<path d="M6 {14+i*10}l3 3l5 -6" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M18 {14+i*10}h16" stroke="#a8a29e"/>' for i in range(4))+'</g>', '<g transform="translate(306 84)"><circle r="12" fill="#dc2626" stroke="#7f1d1d" stroke-width="3"/><circle r="5" fill="#fca5a5"/></g>',
  STEPCARD(10,84,'1','ประกาศก่อนปิด','15 นาที','#15803d',ICON('clock','#15803d')), ARROW(70,102,'#dcfce7'),
  STEPCARD(80,84,'2','เดินตรวจทุกห้อง','ห้องน้ำ ห้องเย็น','#ea580c',ICON('mag','#ea580c')),
  NOTEBAR(10,128,'ห้องเย็นต้องเปิดจากด้านในได้','#15803d',140,-2),
  FLOOR('#000',.12), DUST(7,6213,'#dcfce7',.45), vignette('lk3')]+person('M',292,'#22c55e','#d8a882','happy'))
open('/home/claude/work/s621.js','w').write(o)
