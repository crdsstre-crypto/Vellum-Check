import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('n20apply','[ภาพประกอบนิทาน เช้าหน้าบ้านไม้ของยาย ส.ค.1 กระดาษเก่าสีเหลือง สวนกล้วย โทนเขียวกล้วยกับน้ำตาลไม้ แสงแดดเช้า] บ้านไม้ ใบ ส.ค.1 ต้นกล้วย ตราประทับ นก หญิงมีหวัง (น้องม้วนขวา)',
 [bg('n01','#dcfce7','#fef3c7','#a8a29e'), '<g transform="translate(282 74)"><path d="M0 24l30 -22l30 22z" fill="#a16207"/><rect x="6" y="24" width="48" height="40" fill="#d6a46a" stroke="#78350f" stroke-width="2"/><rect x="22" y="38" width="16" height="26" fill="#78350f"/></g><g transform="translate(222 98) rotate(-6)"><rect width="40" height="30" rx="2" fill="#fef3c7" stroke="#a16207"/><text x="20" y="18" text-anchor="middle" font-size="8" fill="#a16207" font-family="sans-serif" font-weight="900">ส.ค.1</text></g>', bird(214,140,'#f59e0b'),
  LETTER(122,128,'ขอออกโฉนดเฉพาะราย',['ไม่ต้องรอประกาศ (ม.59)'],'#15803d',116,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,747,'#fff',.45), vignette('n01'), FG('r','#166534',.12)]+person('W',60,'#22c55e','#e8b88f','hopeful'))
o+=P('n20survey','[ภาพประกอบนิทาน บ่ายในสวน เจ้าหน้าที่รังวัดตั้งกล้องสามขา หมุดหลักเขต แผนที่ โทนฟ้าใสกับเหลืองฟาง แสงบ่ายจ้า] กล้องรังวัด หมุดเขต แผนที่ ธงแดง กระต่าย ชายตื่นตัว (น้องม้วนซ้าย)',
 [bg('n02','#e0f2fe','#fef9c3','#a8a29e'), '<g transform="translate(260 74)"><rect x="-8" y="-6" width="16" height="10" rx="2" fill="#facc15"/><path d="M0 4l-14 50M0 4l0 50M0 4l14 50" stroke="#475569" stroke-width="2.4"/></g><g transform="translate(296 118)"><rect width="8" height="26" fill="#f8fafc" stroke="#64748b"/><path d="M8 0h14l-4 5l4 5h-14" fill="#dc2626"/></g>', RABBIT(170,144,.35),
  LETTER(56,64,'แบบ/รังวัด/ใบแทน',['ตามกฎกระทรวง (ม.56, 65)','นัดเพื่อนบ้านวันรังวัด'],'#0369a1',124,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(7,748,'#fff',.4), vignette('n02')]+person('M',318,'#0ea5e9','#d8a882','alert'))
o+=P('n20court','[ภาพประกอบนิทาน เย็นที่สำนักงานที่ดิน ซองคำพิพากษาจากศาล ค้อน โฉนดที่ดิน โทนม่วงพลัมกับครีม แสงไฟสำนักงาน] ซองจากศาล ค้อน โฉนด ตราประทับ ลูกวัว ชายตรวจสอบ (น้องม้วนกลาง)',
 [bg('n03','#f3e8ff','#fefce8','#a8a29e'), envelope(226,80,.9,'#fff','#e9d5ff',-6), '<g transform="translate(292 96)"><rect width="40" height="30" rx="2" fill="#fff" stroke="#7e22ce" stroke-width="2"/><text x="20" y="18" text-anchor="middle" font-size="8" fill="#7e22ce" font-family="sans-serif" font-weight="900">โฉนด</text></g>', CALF(330,142,.32),
  STEPCARD(10,84,'1','คดีที่ดินมีโฉนด','ถึงที่สุด','#7e22ce',ICON('shield','#7e22ce')), ARROW(70,102,'#7e22ce'),
  STEPCARD(80,84,'2','ศาลแจ้ง','เจ้าพนักงานที่ดิน (ม.62)','#ca8a04',ICON('mail','#ca8a04')),
  NOTEBAR(10,128,'ยังต้องไปยื่นจดทะเบียนเปลี่ยนชื่อ','#7e22ce',124,-2),
  FLOOR('#3b0764',.05), DUST(7,749,'#fff',.45), vignette('n03')]+person('M',292,'#a855f7','#c99a74','inspect',glasses=True))
open('/home/claude/work/s918.js','w').write(o)
