import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wgvisit','[ภาพประกอบนิทาน โรงงานขนมเล็ก สายพานคุกกี้ ถาดอบ แฟ้มข้อมูลค่าแรง กระดานแบบสำรวจ เจ้าหน้าที่ถือแท็บเล็ต โทนช็อกโกแลตกับฟ้าอ่อน แสงโรงงาน] สายพาน คุกกี้ แฟ้ม แท็บเล็ต บีเวอร์ ชายระวัง (น้องม้วนขวา)',
 [bg('wg1','#e7d3b8','#e0f2fe','#a8a29e'), '<g transform="translate(228 104)"><rect width="110" height="10" rx="5" fill="#475569"/>'+''.join(f'<circle cx="{10+i*18}" cy="-3" r="6" fill="#a16207"/>' for i in range(6))+'</g>', '<g transform="translate(240 60)"><rect width="40" height="34" fill="#fef3c7" stroke="#92400e"/><text x="20" y="14" text-anchor="middle" font-size="6.5" fill="#92400e" font-family="sans-serif" font-weight="900">ค่าแรง</text><path d="M6 22h28M6 28h22" stroke="#d6b48a"/></g>', '<g transform="translate(296 62)"><rect width="34" height="44" rx="3" fill="#334155"/><rect x="3" y="4" width="28" height="34" fill="#e0f2fe"/><path d="M8 30l6 -10l6 6l6 -12" stroke="#0369a1" stroke-width="2" fill="none"/></g>', BEAVER(348,142,.34),
  LETTER(122,64,'คณะกรรมการค่าจ้าง',['เรียกถ้อยคำ/เอกสาร ม.85','เข้าสำรวจในเวลาทำการ','นายจ้างต้องอำนวยความสะดวก'],'#92400e',124,-2,1,12),
  FLOOR('#451a03',.05), DUST(7,6241,'#fff',.4), vignette('wg1'), FG('r','#451a03',.12)]+person('M',60,'#b45309','#d8a882','worried'))
o+=P('wgcard','[ภาพประกอบนิทาน ประตูออฟฟิศโรงงาน มือยื่นบัตรกรรมการค่าจ้าง หนังสือมอบหมายมีตรา กล้องถ่ายบัตร โทนเขียวสดกับครีม แสงสาย] บัตร หนังสือมอบ กล้อง หญิงตรวจ (น้องม้วนซ้าย)',
 [bg('wg2','#dcfce7','#fffbeb','#a8a29e'), idcard(240,70,-6), '<g transform="translate(286 66) rotate(4)"><rect width="40" height="50" fill="#fff" stroke="#15803d" stroke-width="2"/><text x="20" y="14" text-anchor="middle" font-size="6.5" fill="#15803d" font-family="sans-serif" font-weight="900">หนังสือมอบ</text><circle cx="28" cy="38" r="7" fill="none" stroke="#dc2626" stroke-width="2"/></g>', '<g transform="translate(250 112)"><rect width="30" height="20" rx="3" fill="#334155"/><circle cx="15" cy="10" r="6" fill="#94a3b8"/></g>',
  LETTER(56,64,'ขอดูบัตรได้',['ต้องแสดงบัตร/หนังสือมอบ ม.86','ส่งเท่าที่ขอ เก็บสำเนา','ห้ามขัดขวาง'],'#15803d',146,-2,1,12),
  FLOOR('#14532d',.05), DUST(6,6242,'#fff',.4), vignette('wg2')]+person('W',318,'#22c55e','#e8b88f','calm'))
o+=P('wgsue','[ภาพประกอบนิทาน ศาลแรงงาน ทนายภาครัฐถือแฟ้มแทนลูกจ้าง ข้างนอกคนนั่งเย็บผ้าที่บ้านกับจักรเย็บผ้า ลูกศรสองทาง โทนม่วงอมเทากับส้ม แสงบ่าย] ศาล แฟ้ม จักรเย็บผ้า ชายตั้งใจ (น้องม้วนกลาง)',
 [bg('wg3','#ede9fe','#ffedd5','#57534e'), COURTHOUSE(262,62,.5,'#6d28d9'), '<g transform="translate(300 100)"><rect width="40" height="22" rx="4" fill="#475569"/><path d="M8 0v-12h20v12" stroke="#475569" stroke-width="4" fill="none"/><circle cx="30" cy="11" r="4" fill="#cbd5e1"/></g>',
  STEPCARD(10,84,'1','รัฐฟ้องแทนลูกจ้าง','พนักงานเจ้าหน้าที่ ม.8','#6d28d9',ICON('shield','#6d28d9')), ARROW(70,102,'#ede9fe'),
  STEPCARD(80,84,'2','งานรับไปทำที่บ้าน','กฎกระทรวงต่าง ม.22','#ea580c',ICON('pen','#ea580c')),
  NOTEBAR(10,128,'สิทธินี้ไม่ตัดกฎหมายอื่น ม.7','#6d28d9',140,-2),
  FLOOR('#000',.12), DUST(7,6243,'#ede9fe',.45), vignette('wg3')]+person('M',292,'#8b5cf6','#d8a882','calm'))
open('/home/claude/work/s624.js','w').write(o)
