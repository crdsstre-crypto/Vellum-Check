import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('fdimpure','[ภาพประกอบนิทาน ห้องเก็บของร้อนอบอ้าว ขวดแยมเรียงบนชั้นมีแมลงวัน เทอร์โมมิเตอร์สูง กล่องพลาสติกไม่ใช่เกรดอาหาร โทนส้มร้อนกับเทา แสงสลัว] ชั้นแยม แมลงวัน เทอร์โม แพนด้า หญิงตกใจ (น้องม้วนขวา)',
 [bg('fd1','#fed7aa','#e5e7eb','#a8a29e'), shelf(232,64,80,('#dc2626','#f97316','#a855f7','#dc2626','#f97316')), shelf(232,96,80,('#a855f7','#dc2626','#f97316','#a855f7','#dc2626')), THERMO(320,70,'38°','#ef4444'), '<g transform="translate(290 70)" fill="#1e293b"><circle r="2"/><circle cx="8" cy="-4" r="2"/><path d="M-2 -2l-3 -3M2 -2l3 -3" stroke="#1e293b"/></g>', PANDA(348,142,.32),
  LETTER(122,64,'อาหารไม่บริสุทธิ์',['เก็บไม่ถูกสุขลักษณะ ม.26(3)','ภาชนะอันตราย ม.26(5)','คุก ≤ 2 ปี/ปรับ ≤ 2 หมื่น ม.58'],'#c2410c',124,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,6291,'#fff',.4), vignette('fd1'), FG('r','#7c2d12',.12)]+person('W',60,'#f97316','#e8b88f','worried'))
o+=P('fdfake','[ภาพประกอบนิทาน โต๊ะผสม ขวดน้ำผึ้งฉลากแท้ร้อยเปอร์เซ็นต์ ถังน้ำเชื่อมเทผสม ป้ายผลิตที่เชียงใหม่ถูกขีด โทนเหลืองน้ำผึ้งกับแดง แสงโคมไฟ] ขวดน้ำผึ้ง ถังน้ำเชื่อม ฉลาก ชายลังเล (น้องม้วนซ้าย)',
 [bg('fd2','#fef3c7','#fecaca','#a8a29e'), '<g transform="translate(240 70)"><rect width="30" height="50" rx="6" fill="#f59e0b"/><rect x="4" y="16" width="22" height="18" fill="#fff"/><text x="15" y="28" text-anchor="middle" font-size="7" fill="#b45309" font-family="sans-serif" font-weight="900">100%</text></g>', '<g transform="translate(282 86)"><rect width="30" height="36" fill="#e0f2fe" stroke="#0369a1"/><path d="M6 0c0 -12 20 -12 18 -2" stroke="#7dd3fc" stroke-width="4" fill="none"/></g>', SIGN(296,58,46,'ผลิตเชียงใหม่','#dc2626','#fff',6,6), '<path d="M296 58l46 16" stroke="#111" stroke-width="2"/>',
  LETTER(56,64,'อาหารปลอม',['ใช้ของอื่นแทน ขายเป็นแท้ ม.27(1)','ฉลากลวงแหล่งผลิต ม.27(4)','คุก 6 ด.–10 ปี + ปรับ ม.59'],'#b91c1c',146,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(6,6292,'#fff',.4), vignette('fd2')]+person('M',318,'#ef4444','#d8a882','worried'))
o+=P('fdstandard','[ภาพประกอบนิทาน ห้องแล็บตรวจอาหาร หลอดทดลองกราฟแท่งเกินเส้นสามสิบเปอร์เซ็นต์ ขวดสีผสมอาหาร ใบรายงานผลวิเคราะห์ โทนฟ้าแล็บกับเขียว แสงขาว] หลอดทดลอง กราฟ ขวดสี หญิงคิด (น้องม้วนกลาง)',
 [bg('fd3','#e0f2fe','#dcfce7','#57534e'), ''.join(f'<rect x="{240+i*14}" y="{120-h}" width="10" height="{h}" fill="{c}"/>' for i,(h,c) in enumerate([(30,'#22c55e'),(42,'#22c55e'),(60,'#dc2626'),(34,'#22c55e')])), '<path d="M236 74h64" stroke="#dc2626" stroke-dasharray="4 3"/><text x="302" y="77" font-size="6" fill="#dc2626" font-family="sans-serif" font-weight="900">30%</text>', '<g transform="translate(316 92)"><rect width="16" height="28" rx="3" fill="#f472b6"/><rect x="3" y="-6" width="10" height="8" fill="#be185d"/></g>',
  STEPCARD(10,84,'1','ผิดมาตรฐาน','ปรับ ≤ 5 หมื่น ม.60','#0369a1',ICON('coin','#0369a1')), ARROW(70,102,'#e0f2fe'),
  STEPCARD(80,84,'2','เกิน 30%/เกิดโทษ','กลายเป็นปลอม','#dc2626',ICON('shield','#dc2626')),
  NOTEBAR(10,128,'สี/สารเจือปน ก็นับเป็นอาหาร ม.4','#0369a1',150,-2),
  FLOOR('#000',.12), DUST(7,6293,'#e0f2fe',.45), vignette('fd3')]+person('W',292,'#0ea5e9','#e8b88f','calm'))
open('/home/claude/work/s629.js','w').write(o)
