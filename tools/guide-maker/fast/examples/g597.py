import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('pdold','[ภาพประกอบนิทาน เช้าร้านวัสดุก่อสร้าง กระสอบปูนซ้อน เหล็กเส้นพิงผนัง แฟ้มบิลเชื่อเก่าฝุ่นจับ ปฏิทินสองปีขีดฆ่า โทนเทาปูนกับส้มอิฐ แสงเช้าลอดหลังคา] กระสอบปูน แฟ้มบิล ปฏิทิน หนู ชายเกาหัว (น้องม้วนขวา)',
 [bg('pd1','#f5f5f4','#fed7aa','#a8a29e'), ''.join(f'<rect x="{232+(i%3)*24}" y="{108-(i//3)*14}" width="22" height="14" rx="3" fill="#d6d3d1" stroke="#78716c"/>' for i in range(5)), '<path d="M318 60l6 80M326 60l6 80M334 60l6 80" stroke="#57534e" stroke-width="3"/>',
  CALGRID(236,58,'ค้าง 3 ปี',{5:'#dc2626',18:'#dc2626'},None,'#c2410c',56), HAMSTER(346,142,.38),
  LETTER(122,64,'บิลเชื่อค้างนาน',['ไม่ทวงในเวลา → ขาด ม.193/9','ค่าของร้าน 2 ปี ม.193/34','ต้องทวงก่อน นับเมื่อทวงได้'],'#c2410c',124,-2,1,12),
  FLOOR('#44403c',.05), DUST(7,5971,'#fff',.4), vignette('pd1'), FG('r','#44403c',.12)]+person('M',60,'#f97316','#d8a882','worried'))
o+=P('pdpaid','[ภาพประกอบนิทาน สายวันมือถือแจ้งเงินเข้า สลิปโอนบนเคาน์เตอร์ ใบรับสภาพหนี้มีช่องลงชื่อ ปากกา โทนเขียวมิ้นต์กับครีม แสงสาย] มือถือ สลิป ใบรับหนี้ หญิงโล่งใจ (น้องม้วนซ้าย)',
 [bg('pd2','#d1fae5','#fffbeb','#a8a29e'), '<g transform="translate(236 66)"><rect width="30" height="52" rx="5" fill="#1e293b"/><rect x="3" y="6" width="24" height="38" fill="#ecfdf5"/><text x="15" y="24" text-anchor="middle" font-size="7" fill="#047857" font-family="sans-serif" font-weight="900">+฿</text><path d="M8 32l5 5l9 -10" stroke="#16a34a" stroke-width="2.5" fill="none"/></g>',
  '<g transform="translate(276 74) rotate(4)"><rect width="52" height="62" fill="#fff" stroke="#047857" stroke-width="2"/><text x="26" y="12" text-anchor="middle" font-size="6.5" fill="#047857" font-family="sans-serif" font-weight="900">รับสภาพหนี้</text><path d="M8 22h36M8 30h30M8 38h34" stroke="#cbd5e1"/><path d="M10 52h20" stroke="#334155"/><path d="M12 48c3 -5 6 3 10 -2" stroke="#2563eb" stroke-width="1.6" fill="none"/></g>',
  LETTER(56,64,'จ่ายหลังขาดอายุความ',['จ่ายแล้วเรียกคืนไม่ได้ ม.193/28','สละประโยชน์ได้ ม.193/24','เซ็นรับหนี้ → นับใหม่ 2 ปี'],'#047857',146,-2,1,12),
  FLOOR('#064e3b',.05), DUST(6,5972,'#fff',.4), vignette('pd2')]+person('W',318,'#10b981','#e8b88f','happy'))
o+=P('pdinterest','[ภาพประกอบนิทาน เย็นหลังร้าน กล่องเครื่องมือของลูกค้าที่ยึดไว้ล็อกกุญแจ เครื่องคิดเลขดอกเบี้ย ใบไม้แห้งร่วงจากกิ่ง โทนน้ำตาลอำพันกับฟ้าหม่น แสงเย็น] กล่องเครื่องมือ เครื่องคิดเลข ชายคิด (น้องม้วนกลาง)',
 [bg('pd3','#fef3c7','#cbd5e1','#57534e'), '<g transform="translate(240 92)"><rect width="56" height="34" rx="4" fill="#b91c1c"/><rect x="18" y="-8" width="20" height="10" rx="3" fill="none" stroke="#7f1d1d" stroke-width="3"/><circle cx="28" cy="18" r="5" fill="#fde68a"/></g>', '<g transform="translate(306 82)"><rect width="30" height="40" rx="4" fill="#334155"/><rect x="4" y="4" width="22" height="10" fill="#bbf7d0"/>'+''.join(f'<rect x="{4+(i%3)*8}" y="{18+(i//3)*7}" width="6" height="5" fill="#94a3b8"/>' for i in range(9))+'</g>',
  STEPCARD(10,84,'1','ต้นเงินขาด','ดอกเบี้ยขาดด้วย 193/26','#b45309',ICON('coin','#b45309')), ARROW(70,102,'#fef3c7'),
  STEPCARD(80,84,'2','ยึดของไว้','ยังบังคับได้ 193/27','#0f766e',ICON('shield','#0f766e')),
  NOTEBAR(10,128,'ดอกเบี้ยย้อนเกิน 5 ปีไม่ได้','#b45309',140,-2),
  FLOOR('#000',.12), DUST(7,5973,'#fef3c7',.45), vignette('pd3')]+person('M',292,'#d97706','#d8a882','calm'))
open('/home/claude/work/s597.js','w').write(o)
