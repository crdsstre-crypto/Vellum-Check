import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('w18claim','[ภาพประกอบนิทาน เช้าที่สำนักงานประกันสังคม ไม้ค้ำยันพิงเก้าอี้ แฟ้มผลวินิจฉัย โทนฟ้าครามกับเหลืองอ่อน แสงเช้าใส] ไม้ค้ำยัน แฟ้ม บัตรคิว เก้าอี้ เต่า ชายสงบ (น้องม้วนขวา)',
 [bg('w81','#e0f2fe','#fef9c3','#a8a29e'), '<g transform="translate(300 80)"><path d="M0 0l6 66M14 0l-6 66" stroke="#64748b" stroke-width="3"/><rect x="-4" y="-4" width="22" height="6" rx="3" fill="#94a3b8"/></g>', chair(240,146,'#64748b'), TURTLE(214,142,.4),
  LETTER(122,64,'ทุพพลภาพนอกงาน',['ส่งสมทบ ≥ 3 ใน 15 เดือน (ม.69)','ตรวจ รักษา ฟื้นฟู (ม.70)'],'#0369a1',124,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(7,701,'#fff',.45), vignette('w81')]+person('M',60,'#0ea5e9','#d8a882','calm'))
o+=P('w18income','[ภาพประกอบนิทาน บ่ายในห้องกายภาพบำบัด ราวจับเดิน กราฟอาการขึ้นลง ธนบัตร โทนเขียวมิ้นต์กับพีช แสงนุ่ม] ราวฝึกเดิน กราฟลูกศรขึ้นลง ซองเงิน ลูกนาก หญิงตั้งใจ (น้องม้วนซ้าย)',
 [bg('w82','#d1fae5','#ffedd5','#a8a29e'), '<g stroke="#64748b" stroke-width="3"><path d="M206 112h90M206 132h90M210 112v34M292 112v34"/></g><g transform="translate(240 66)"><rect width="56" height="34" rx="3" fill="#fff" stroke="#059669"/><path d="M6 26l12 -10l12 6l12 -14l8 4" stroke="#059669" stroke-width="2" fill="none"/></g>', OTTER(170,142,.4),
  LETTER(56,64,'เงินทดแทนรายเดือน',['≤ 50% ค่าจ้าง / รุนแรง ตลอดชีวิต','ดีขึ้น → ลด · เสื่อม → เพิ่ม (ม.72)'],'#047857',140,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,702,'#fff',.4), vignette('w82')]+person('W',318,'#10b981','#e8b88f','focus'))
o+=P('w18family','[ภาพประกอบนิทาน เย็นที่บ้านครอบครัว แจกันดอกไม้ขาว รูปถ่ายบนโต๊ะ แฟ้มสวัสดิการบริษัท โทนลาเวนเดอร์กับครีม แสงเย็นสงบ] แจกันดอกไม้ กรอบรูป แฟ้มสวัสดิการ ลูกแกะ หญิงโล่งใจ (น้องม้วนกลาง)',
 [bg('w83','#ede9fe','#fefce8','#a8a29e'), '<g transform="translate(232 96)"><path d="M6 20h16l-3 22h-10z" fill="#c4b5fd"/>'+''.join(f'<circle cx="{8+i*6}" cy="{12-(i%2)*6}" r="5" fill="#fff" stroke="#a78bfa"/>' for i in range(3))+'</g><g transform="translate(276 92)"><rect width="30" height="38" rx="2" fill="#fff" stroke="#7c3aed" stroke-width="2"/><circle cx="15" cy="16" r="7" fill="#ddd6fe"/></g>', LAMB(330,142,.4),
  STEPCARD(10,84,'1','เสียชีวิตภายหลัง','ค่าทำศพ + สงเคราะห์','#7c3aed',ICON('shield','#7c3aed')), ARROW(70,102,'#7c3aed'),
  STEPCARD(80,84,'2','ใช้เงินเดือนสุดท้าย','เป็นเกณฑ์ (ม.73/1)','#ca8a04',ICON('coin','#ca8a04')),
  NOTEBAR(10,128,'สวัสดิการเดิมสูงกว่า → ขอลดอัตรา (ม.55)','#7c3aed',132,-2),
  FLOOR('#4c1d95',.05), DUST(7,703,'#fff',.45), vignette('w83')]+person('W',292,'#a78bfa','#e8b88f','relief'))
open('/home/claude/work/s906.js','w').write(o)
