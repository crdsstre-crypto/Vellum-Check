import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cvconsent','[ภาพประกอบนิทาน ร้านกาแฟคั่วเอง กระสอบเมล็ดกาแฟ เครื่องคั่ว ใบยินยอมสามลายเซ็นบนบาร์ หนังสือพิมพ์ประกาศ โทนน้ำตาลกาแฟกับครีมนม แสงอบอุ่นยามเช้า] เครื่องคั่ว กระสอบ ใบยินยอม หนังสือพิมพ์ แพะ ชายลังเล (น้องม้วนขวา)',
 [bg('cv1','#fef3c7','#e7d3b8','#a8a29e'), '<g transform="translate(232 70)"><rect width="34" height="44" rx="6" fill="#78350f"/><circle cx="17" cy="20" r="11" fill="#a16207"/><rect x="12" y="44" width="10" height="16" fill="#451a03"/></g>', '<g transform="translate(274 108)"><path d="M0 0h30l-3 30h-24z" fill="#d6b48a" stroke="#78350f"/><text x="15" y="20" text-anchor="middle" font-size="6" fill="#78350f" font-family="sans-serif" font-weight="900">BEANS</text></g>',
  '<g transform="translate(300 64) rotate(5)"><rect width="34" height="40" fill="#f8fafc" stroke="#475569"/><rect x="4" y="4" width="26" height="6" fill="#94a3b8"/><path d="M4 16h26M4 22h20M4 28h24" stroke="#cbd5e1"/></g>', GOAT(346,142,.36),
  LETTER(122,64,'เริ่มแปรสภาพ',['หุ้นส่วน ≥ 3 ยินยอมทุกคน','แจ้งนายทะเบียนใน 14 วัน','เจ้าหนี้คัดค้านใน 30 วัน'],'#92400e',124,-2,1,12),
  FLOOR('#451a03',.05), DUST(7,6001,'#fff',.4), vignette('cv1'), FG('r','#451a03',.12)]+person('M',60,'#b45309','#d8a882','worried'))
o+=P('cvshares','[ภาพประกอบนิทาน ห้องประชุมหลังร้าน ใบหุ้นสามใบเรียง แผนภูมิวงกลมแบ่งหุ้น แถบเติมยี่สิบห้าเปอร์เซ็นต์ โทนเขียวทีลกับทองอ่อน แสงหน้าต่าง] ใบหุ้น วงกลม แถบ 25% หญิงยิ้ม (น้องม้วนซ้าย)',
 [bg('cv2','#ccfbf1','#fef3c7','#a8a29e'), '<g transform="translate(262 84)"><circle r="24" fill="#5eead4"/><path d="M0 0l0 -24a24 24 0 0 1 21 12z" fill="#0f766e"/><path d="M0 0l21 12a24 24 0 0 1 -30 10z" fill="#fbbf24"/></g>', '<g transform="translate(298 66)">'+''.join(f'<rect x="{i*6}" y="{i*8}" width="38" height="26" rx="2" fill="#fff" stroke="#0f766e" stroke-width="1.5"/>' for i in range(3))+'</g>', '<g transform="translate(236 122)"><rect width="100" height="10" rx="5" fill="#e2e8f0"/><rect width="25" height="10" rx="5" fill="#0f766e"/><text x="30" y="8" font-size="7" fill="#0f766e" font-family="sans-serif" font-weight="900">≥ 25%</text></g>',
  LETTER(56,64,'ประชุมกำหนดหุ้น',['บริคณห์สนธิ + ข้อบังคับ','ทุน = ส่วนลงหุ้นทุกคน','ตั้งกรรมการ + ผู้สอบบัญชี'],'#0f766e',146,-2,1,12),
  FLOOR('#134e4a',.05), DUST(6,6002,'#fff',.4), vignette('cv2')]+person('W',318,'#14b8a6','#e8b88f','happy'))
o+=P('cvhandover','[ภาพประกอบนิทาน ป้ายร้านเก่าห้างจำกัดถูกปลดลง ป้ายใหม่บริษัทจำกัดขึ้นแทน กล่องเอกสารบัญชีส่งต่อ โซ่หนี้เก่าเชื่อมสองป้าย โทนส้มพระอาทิตย์ตกกับน้ำเงิน แสงเย็น] ป้ายเก่า ป้ายใหม่ กล่องเอกสาร ชายครุ่นคิด (น้องม้วนกลาง)',
 [bg('cv3','#ffedd5','#1e3a8a','#57534e'), SIGN(236,62,60,'หจก. เดิม','#94a3b8','#fff',8,-8), SIGN(296,70,60,'บจก. ใหม่','#ea580c','#fff',8,3), '<path d="M268 84c10 12 26 12 36 0" stroke="#475569" stroke-width="3" stroke-dasharray="5 3" fill="none"/>',
  STEPCARD(10,84,'1','ส่งมอบ 14 วัน','จดทะเบียนอีก 14 วัน','#ea580c',ICON('clock','#ea580c')), ARROW(70,102,'#ffedd5'),
  STEPCARD(80,84,'2','หนี้เก่า','บริษัทรับไป ม.1246/6','#1e3a8a',ICON('coin','#1e3a8a')),
  NOTEBAR(10,128,'บริษัทจ่ายไม่ได้ หุ้นส่วนเดิมรับผิด','#ea580c',160,-2),
  FLOOR('#000',.12), DUST(7,6003,'#ffedd5',.45), vignette('cv3')]+person('M',292,'#f97316','#d8a882','calm'))
open('/home/claude/work/s600.js','w').write(o)
