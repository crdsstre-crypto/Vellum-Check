import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wtroom','[ภาพประกอบนิทาน ทางเดินหน้าห้องพิจารณา ม้านั่งยาว ช่างซ่อมรถในชุดหมีนั่งรอ ประตูห้องพิจารณาปิด ป้ายห้ามเข้า ผ้าเบรกในถุงหลักฐาน โทนเทาเหล็กกับส้มเครื่องยนต์ แสงทางเดิน] ม้านั่ง ประตู ถุงหลักฐาน แพนด้า หญิงรอ (น้องม้วนขวา)',
 [bg('wt1','#e2e8f0','#fed7aa','#a8a29e'), '<g transform="translate(290 56)"><rect width="48" height="84" rx="3" fill="#78350f"/><circle cx="40" cy="44" r="3" fill="#fde68a"/></g>', SIGN(232,62,52,'รอเรียก','#ea580c','#fff',8,-2), '<rect x="232" y="116" width="54" height="8" rx="3" fill="#64748b"/><path d="M236 124v14M282 124v14" stroke="#475569" stroke-width="3"/>', '<g transform="translate(244 96)"><rect width="22" height="18" rx="2" fill="#e0f2fe" stroke="#0369a1"/><circle cx="11" cy="9" r="5" fill="#475569"/></g>', PANDA(348,142,.34),
  LETTER(122,64,'ในห้องพิจารณา',['ตอบชื่อ อาชีพ ความเกี่ยวพัน','ศาลถามเอง/ทนายซักถาม','พยานรอนอกห้อง ม.114'],'#ea580c',124,-2,1,12),
  FLOOR('#334155',.05), DUST(7,6091,'#fff',.4), vignette('wt1'), FG('r','#334155',.12)]+person('W',60,'#f97316','#e8b88f','calm'))
o+=P('wtask','[ภาพประกอบนิทาน คอกพยานสองคอกหันหน้าเข้าหากัน ลูกศรขัดกันสองทาง บันทึกคำเบิกความสองแผ่นไม่ตรงกัน ค้อนศาลด้านบน โทนน้ำเงินกรมกับเหลืองเตือน แสงห้องพิจารณา] คอกพยาน ลูกศรขัด ชายช่างงง (น้องม้วนซ้าย)',
 [bg('wt2','#dbeafe','#fef08a','#a8a29e'), ''.join(f'<g transform="translate({236+i*54} 96)"><rect width="36" height="40" rx="3" fill="#7c4a1e"/><rect x="-2" y="-4" width="40" height="6" rx="2" fill="#92400e"/></g>' for i in range(2)), '<path d="M276 80l20 0M296 80l-6 -5M296 80l-6 5M296 70l-20 0M276 70l6 -5M276 70l6 5" stroke="#dc2626" stroke-width="3" fill="none"/>',
  LETTER(56,64,'พยานไม่ตรงกัน',['ขัดในข้อสำคัญ → ถามพร้อมกัน','ศาลถามเพิ่มได้ทุกเมื่อ ม.119','อ้างไม่น่าเชื่อ → สืบสนับสนุน'],'#1d4ed8',146,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(6,6092,'#fff',.4), vignette('wt2')]+person('M',318,'#3b82f6','#d8a882','worried'))
o+=P('wtsign','[ภาพประกอบนิทาน โต๊ะเสมียนศาล บันทึกคำเบิกความมีช่องลงชื่อ ปากกา มือทำภาษามือ ไอคอนกล้องวงจรปิดที่ใช้ร่วมกัน โทนเขียวมิ้นต์กับชมพู แสงนุ่ม] บันทึก ปากกา ภาษามือ กล้อง หญิงตั้งใจ (น้องม้วนกลาง)',
 [bg('wt3','#d1fae5','#fce7f3','#57534e'), '<g transform="translate(236 70)"><rect width="46" height="58" fill="#fff" stroke="#047857" stroke-width="2"/><text x="23" y="12" text-anchor="middle" font-size="6.5" fill="#047857" font-family="sans-serif" font-weight="900">คำเบิกความ</text><path d="M6 22h34M6 30h30M6 38h32" stroke="#cbd5e1"/><path d="M8 50h20" stroke="#334155"/></g>', '<g transform="translate(300 80)"><path d="M0 30v-20M6 30v-26M12 30v-24M18 30v-18" stroke="#e8b88f" stroke-width="5" stroke-linecap="round"/><path d="M-2 30h24v10h-24z" fill="#e8b88f"/></g>',
  STEPCARD(10,84,'1','ฟังที่ศาลอ่าน','ไม่ตรง แจ้งก่อนเซ็น','#047857',ICON('pen','#047857')), ARROW(70,102,'#d1fae5'),
  STEPCARD(80,84,'2','พยานหูหนวก','เขียนตอบได้ ม.96','#be185d',ICON('mail','#be185d')),
  NOTEBAR(10,128,'อ้างพยานร่วมกันได้ ม.91','#047857',140,-2),
  FLOOR('#000',.12), DUST(7,6093,'#d1fae5',.45), vignette('wt3')]+person('W',292,'#10b981','#e8b88f','calm'))
open('/home/claude/work/s609.js','w').write(o)
