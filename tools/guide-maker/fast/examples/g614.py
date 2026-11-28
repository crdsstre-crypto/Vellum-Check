import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cfscope','[ภาพประกอบนิทาน ไร่กาแฟบนดอยหมอกเช้า ต้นกล้าในถุงดำเรียงสิบสองถุง กระสอบปุ๋ยแจก ภูเขาซ้อนชั้น โทนเขียวป่ากับน้ำตาลกาแฟ แสงหมอกเช้า] ต้นกล้า กระสอบปุ๋ย ภูเขา แพะ ชายตื่นเต้น (น้องม้วนขวา)',
 [bg('cf1','#dcfce7','#d6b48a','#a8a29e'), '<path d="M220 100l40 -40l30 26l40 -36l30 30v60h-140z" fill="#86efac" opacity=".55"/>', ''.join(f'<g transform="translate({232+(i%6)*14} {112+(i//6)*14})"><rect width="10" height="10" fill="#1e293b"/><path d="M5 0v-8M5 -6l-4 -3M5 -4l4 -3" stroke="#16a34a" stroke-width="2"/></g>' for i in range(12)), '<g transform="translate(318 104)"><path d="M0 0h22l-2 26h-18z" fill="#fef3c7" stroke="#92400e"/><text x="11" y="16" text-anchor="middle" font-size="5" fill="#92400e" font-family="sans-serif" font-weight="900">ปุ๋ย</text></g>', GOAT(348,142,.32),
  LETTER(122,64,'เข้าข่ายพันธสัญญาไหม',['เกษตรกร ≥ 10 ราย ประเภทเดียวกัน','ให้พันธุ์/กำหนดวิธี = มีส่วนผลิต','กลุ่ม/วิสาหกิจก็นับ'],'#15803d',124,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,6141,'#fff',.4), vignette('cf1'), FG('r','#14532d',.12)]+person('M',60,'#16a34a','#d8a882','happy'))
o+=P('cfnotify','[ภาพประกอบนิทาน สำนักงานกระทรวงเกษตร แบบฟอร์มแจ้งประกอบธุรกิจ จอคอมพิวเตอร์แสดงทะเบียนสาธารณะ ตราประทับรับแจ้ง โทนเหลืองข้าวกับฟ้า แสงสำนักงาน] ฟอร์ม จอทะเบียน ตรา หญิงหัวเราะ (น้องม้วนซ้าย)',
 [bg('cf2','#fef9c3','#e0f2fe','#a8a29e'), '<g transform="translate(236 62)"><rect width="66" height="44" rx="3" fill="#1e293b"/><rect x="4" y="4" width="58" height="34" fill="#e0f2fe"/>'+''.join(f'<rect x="8" y="{8+i*8}" width="{40-i*6}" height="4" fill="#0369a1" opacity=".5"/>' for i in range(4))+'<rect x="26" y="44" width="14" height="10" fill="#334155"/></g>', SEAL(312,108,'รับแจ้ง','#16a34a',-8,44),
  LETTER(56,64,'ต้องแจ้งก่อนเริ่ม',['แจ้งสำนักงานปลัดฯ ม.16','ไม่แจ้ง ปรับ ≤ 300,000 ม.38','เปรียบเทียบ จ่าย 30 วันจบ'],'#a16207',146,-2,1,12),
  FLOOR('#713f12',.05), DUST(6,6142,'#fff',.4), vignette('cf2')]+person('W',318,'#eab308','#e8b88f','happy'))
o+=P('cfold','[ภาพประกอบนิทาน โรงตากกาแฟ แคร่ไม้ตากเมล็ดแดง สัญญาเก่ากระดาษเหลืองมีลายเซ็น ปฏิทินสามสิบวัน โทนแดงเชอร์รี่กาแฟกับครีม แสงแดดอุ่น] แคร่ตาก สัญญาเก่า ปฏิทิน ชายโล่งใจ (น้องม้วนกลาง)',
 [bg('cf3','#ffe4e6','#fffbeb','#57534e'), '<g transform="translate(234 104)"><rect width="100" height="8" fill="#a16207"/>'+''.join(f'<circle cx="{8+i*10}" cy="-3" r="3.5" fill="#dc2626"/>' for i in range(10))+'</g>', '<g transform="translate(250 60) rotate(-4)"><rect width="42" height="36" fill="#fef3c7" stroke="#a16207"/><path d="M6 28c3 -4 6 2 9 -2M24 28c3 -4 6 2 9 -2" stroke="#2563eb" stroke-width="1.4" fill="none"/></g>',
  STEPCARD(10,84,'1','ทำอยู่เดิม','แจ้งใน 30 วัน ม.43','#be123c',ICON('clock','#be123c')), ARROW(70,102,'#ffe4e6'),
  STEPCARD(80,84,'2','สัญญาเก่า','ผูกพันต่อ ม.46','#a16207',ICON('pen','#a16207')),
  NOTEBAR(10,128,'กฎหมายเฉพาะมี ใช้ก่อน ม.3','#be123c',140,-2),
  FLOOR('#000',.12), DUST(7,6143,'#ffe4e6',.45), vignette('cf3')]+person('M',292,'#f43f5e','#d8a882','happy'))
open('/home/claude/work/s614.js','w').write(o)
