import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('efjoin','[ภาพประกอบนิทาน อู่ซ่อมรถ รถยกบนลิฟต์ ช่างสิบสองคนเป็นเงาเรียงแถว กระปุกกองทุนใหญ่ ป้ายกองทุนสำรองเลี้ยงชีพเทียบกัน โทนน้ำเงินช่างกับส้มเหลือง แสงอู่] ลิฟต์รถ เงาช่าง กระปุก ป้าย หมูหลุม ชายสงสัย (น้องม้วนขวา)',
 [bg('ef1','#dbeafe','#fed7aa','#a8a29e'), '<g transform="translate(232 60)"><rect width="56" height="20" rx="4" fill="#475569"/><path d="M6 20v30M50 20v30" stroke="#f59e0b" stroke-width="4"/></g>', ''.join(f'<rect x="{232+i*9}" y="112" width="6" height="18" rx="3" fill="#1e3a8a" opacity=".5"/>' for i in range(12)), PIGGY(312,96,.8,'#93c5fd','10+'), PANGOLIN(350,142,.32),
  LETTER(122,64,'ต้องเข้ากองทุนไหม',['ลูกจ้าง ≥ 10 คน เป็นสมาชิก ม.130','มีกองทุนสำรองเลี้ยงชีพ ยกเว้น','ต่ำกว่า 10 สมัครใจได้'],'#1d4ed8',124,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,6251,'#fff',.4), vignette('ef1'), FG('r','#1e3a8a',.12)]+person('M',60,'#3b82f6','#d8a882','worried'))
o+=P('effile','[ภาพประกอบนิทาน โต๊ะธุรการอู่ แบบรายการชื่อลูกจ้าง หนังสือสำคัญขึ้นทะเบียนใส่กรอบ แจ้งเปลี่ยนแปลงคนเข้าออก ปากกาแดงวงตัวเลขเงินเดือน โทนเขียวมะกอกกับครีม แสงสาย] แบบรายการ กรอบทะเบียน หญิงกรอก (น้องม้วนซ้าย)',
 [bg('ef2','#ecfccb','#fffbeb','#a8a29e'), '<g transform="translate(236 66)"><rect width="46" height="58" fill="#fff" stroke="#4d7c0f" stroke-width="2"/><text x="23" y="12" text-anchor="middle" font-size="6.5" fill="#4d7c0f" font-family="sans-serif" font-weight="900">รายชื่อลูกจ้าง</text>'+''.join(f'<path d="M6 {20+i*7}h34" stroke="#cbd5e1"/>' for i in range(5))+'<ellipse cx="32" cy="34" rx="9" ry="4" fill="none" stroke="#dc2626" stroke-width="1.6"/></g>', '<g transform="translate(296 62)"><rect width="40" height="32" fill="#a16207"/><rect x="4" y="4" width="32" height="24" fill="#fffbeb"/><circle cx="28" cy="20" r="4" fill="#16a34a"/></g>',
  LETTER(56,64,'ยื่นแบบและแจ้งเปลี่ยน',['ยื่นรายชื่อ → ได้หนังสือขึ้นทะเบียน','คนเข้าออก แจ้งเป็นหนังสือ','ไม่ยื่น/เท็จ คุก ≤ 6 ด. ม.156'],'#4d7c0f',146,-2,1,12),
  FLOOR('#365314',.05), DUST(6,6252,'#fff',.4), vignette('ef2')]+person('W',318,'#65a30d','#e8b88f','calm'))
o+=P('efprotect','[ภาพประกอบนิทาน ตู้เซฟกองทุนมีโล่ป้องกัน มือเจ้าหนี้ถือหมายยึดถูกกันออก ลูกศรโอนถูกขีดฆ่า โทนม่วงเข้มกับทอง แสงนุ่ม] ตู้เซฟ โล่ หมายยึด ชายโล่งใจ (น้องม้วนกลาง)',
 [bg('ef3','#ede9fe','#fef3c7','#57534e'), SAFEBOX(250,78,'#6d28d9'), '<g transform="translate(308 82)"><path d="M14 0l14 5v12c0 10 -14 16 -14 16s-14 -6 -14 -16v-12z" fill="#fde68a" stroke="#a16207" stroke-width="2"/></g>', '<g transform="translate(300 122)"><path d="M0 0h30l-6 -5M30 0l-6 5" stroke="#64748b" stroke-width="2.5" fill="none"/><path d="M4 -6l22 12" stroke="#dc2626" stroke-width="3"/></g>',
  STEPCARD(10,84,'1','เจ้าหนี้ขอยึด','ยึดไม่ได้ ม.137','#6d28d9',ICON('shield','#6d28d9')), ARROW(70,102,'#ede9fe'),
  STEPCARD(80,84,'2','โอนสิทธิแทนหนี้','โอนไม่ได้','#a16207',ICON('coin','#a16207')),
  NOTEBAR(10,128,'ส่งเงินกองทุนตรงเวลา เก็บใบเสร็จ','#6d28d9',150,-2),
  FLOOR('#000',.12), DUST(7,6253,'#ede9fe',.45), vignette('ef3')]+person('M',292,'#8b5cf6','#d8a882','happy'))
open('/home/claude/work/s625.js','w').write(o)
