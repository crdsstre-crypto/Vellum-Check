import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('acduty','[ภาพประกอบนิทาน ร้านเครื่องสำอางหลังบ้าน หนังสือรับรองบริษัทใหม่ใส่กรอบ สมุดบัญชีเปิดหน้าแรก กล่องใบเสร็จ เครื่องคิดเลข โทนชมพูกุหลาบกับทอง แสงเช้า] กรอบหนังสือรับรอง สมุดบัญชี กล่องใบเสร็จ นกฮูก ชายตั้งใจ (น้องม้วนขวา)',
 [bg('ac1','#fce7f3','#fef3c7','#a8a29e'), '<g transform="translate(236 58)"><rect width="42" height="34" fill="#a16207"/><rect x="4" y="4" width="34" height="26" fill="#fffbeb"/><text x="21" y="19" text-anchor="middle" font-size="6" fill="#be185d" font-family="sans-serif" font-weight="900">บจก.</text></g>', LEDGERBOOK(290,70,'#be185d'), '<g transform="translate(240 104)"><rect width="40" height="24" fill="#d6b48a" stroke="#92400e"/>'+''.join(f'<rect x="{4+i*9}" y="-6" width="7" height="10" fill="#fff" stroke="#94a3b8"/>' for i in range(4))+'</g>', OWL(348,142,.32),
  LETTER(122,64,'ใครต้องทำบัญชี',['ห้าง/บริษัท ต้องทำ ม.8','เริ่มตั้งแต่วันจดทะเบียน ม.9','ไม่ทำ ปรับ ≤ 3 หมื่น + รายวัน'],'#be185d',124,-2,1,12),
  FLOOR('#831843',.05), DUST(7,6311,'#fff',.4), vignette('ac1'), FG('r','#831843',.12)]+person('M',60,'#ec4899','#d8a882','calm'))
o+=P('ackeep','[ภาพประกอบนิทาน ห้องเก็บเอกสารน้ำท่วมถึงข้อเท้า กล่องเอกสารเปียก กล่องกันน้ำบนชั้นสูง สแกนเนอร์ ปฏิทินสิบห้าวัน โทนฟ้าน้ำกับเทา แสงหม่น] น้ำท่วม กล่องเปียก สแกนเนอร์ หญิงตกใจ (น้องม้วนซ้าย)',
 [bg('ac2','#bae6fd','#e5e7eb','#a8a29e'), '<path d="M220 124h140v24h-140z" fill="#38bdf8" opacity=".5"/>', ''.join(f'<rect x="{236+i*22}" y="106" width="18" height="22" fill="#a8a29e" stroke="#57534e"/>' for i in range(3)), '<g transform="translate(300 62)"><rect width="34" height="26" rx="3" fill="#0ea5e9" stroke="#0369a1"/><text x="17" y="17" text-anchor="middle" font-size="6" fill="#fff" font-family="sans-serif" font-weight="900">กันน้ำ</text></g>', DAYRING(266,74,'15','วัน',.6,'#0369a1',13),
  LETTER(56,64,'เก็บเอกสาร',['เก็บที่สำนักงาน ม.13','อย่างน้อย 5 ปี ม.14','หาย/เสียหาย แจ้งใน 15 วัน ม.15'],'#0369a1',146,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(6,6312,'#fff',.4), vignette('ac2')]+person('W',318,'#0ea5e9','#e8b88f','worried'))
o+=P('acfalse','[ภาพประกอบนิทาน โต๊ะบัญชีกลางคืน ยางลบลบตัวเลขรายรับ เครื่องย่อยเอกสาร ค้อนศาลเงาด้านหลัง โทนม่วงเข้มกับแดง แสงโคมไฟ] ยางลบ เครื่องย่อย ค้อน ชายลังเล (น้องม้วนกลาง)',
 [bg('ac3','#ede9fe','#fecaca','#57534e'), lamp(300,58,'#f2c94c',8), '<g transform="translate(238 74)"><rect width="44" height="44" fill="#fff" stroke="#6d28d9" stroke-width="2"/>'+''.join(f'<path d="M6 {10+i*8}h32" stroke="#cbd5e1"/>' for i in range(4))+'<rect x="20" y="22" width="16" height="6" fill="#fda4af" opacity=".8"/></g>', '<g transform="translate(296 96)"><rect width="36" height="28" rx="3" fill="#475569"/>'+''.join(f'<path d="M{6+i*6} 28v10" stroke="#e2e8f0" stroke-width="2"/>' for i in range(5))+'<rect x="6" y="-10" width="24" height="12" fill="#fff"/></g>',
  STEPCARD(10,84,'1','ไม่ลงรายรับ','คุก ≤ 3 ปี ม.39','#6d28d9',ICON('pen','#6d28d9')), ARROW(70,102,'#ede9fe'),
  STEPCARD(80,84,'2','ทำลาย/ซ่อน','คุก ≤ 2 ปี ม.38','#dc2626',ICON('shield','#dc2626')),
  NOTEBAR(10,128,'เลิกไม่ชำระบัญชี ส่งเอกสารใน 90 วัน','#6d28d9',160,-2),
  FLOOR('#000',.12), DUST(7,6313,'#ede9fe',.45), vignette('ac3')]+person('M',292,'#8b5cf6','#d8a882','worried'))
open('/home/claude/work/s631.js','w').write(o)
