import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('dcmonth','[ภาพประกอบนิทาน ร้านทำป้ายโฆษณา ป้ายไวนิลม้วน ปฏิทินวงวันที่ 1 และ 8 ด้วยปากกาแดง สัญญาวางบนโต๊ะเขียนภายในเจ็ดวัน โทนแดงสดกับครีม แสงไฟสตูดิโอ] ป้ายม้วน ปฏิทิน สัญญา ลาม่า ชายตกใจ (น้องม้วนขวา)',
 [bg('dc1','#fee2e2','#fffbeb','#a8a29e'), ''.join(f'<rect x="{232+i*16}" y="{98}" width="12" height="40" rx="6" fill="{c}"/>' for i,c in enumerate(['#f87171','#60a5fa','#fbbf24'])), CALGRID(284,58,'ภายใน 7 วัน',{1:'#cbd5e1',8:'#dc2626'},None,'#b91c1c',62), ALPACA(346,142,.36),
  LETTER(122,64,'นับวันในสัญญา',['กำหนดเป็นวัน ไม่นับวันแรก','สัญญากำหนดเองได้ ม.193/1','ธุรกิจ วัน = เวลาทำการ'],'#b91c1c',124,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,5991,'#fff',.4), vignette('dc1'), FG('r','#7f1d1d',.12)]+person('M',60,'#ef4444','#d8a882','worried'))
o+=P('dcholiday','[ภาพประกอบนิทาน ปฏิทินกุมภาพันธ์ยักษ์บนผนัง ช่องวันที่สามสิบสามสิบเอ็ดว่างหาย ธงวันหยุดสีแดง พวงริบบิ้นสงกรานต์ โทนชมพูพีชกับฟ้า แสงสาย] ปฏิทิน ธงวันหยุด หญิงคิด (น้องม้วนซ้าย)',
 [bg('dc2','#ffe4e6','#e0f2fe','#a8a29e'), '<g transform="translate(236 60)"><rect width="78" height="70" rx="4" fill="#fff" stroke="#be123c" stroke-width="2"/><rect width="78" height="14" rx="4" fill="#be123c"/><text x="39" y="10" text-anchor="middle" font-size="7.5" fill="#fff" font-family="sans-serif" font-weight="900">กุมภาพันธ์</text>'+''.join(f'<rect x="{4+(i%7)*10.5}" y="{18+(i//7)*10}" width="9" height="8" fill="{"#fecdd3" if i==27 else "#f1f5f9"}"/>' for i in range(28))+'<text x="66" y="66" font-size="6" fill="#94a3b8" font-family="sans-serif">30? 31?</text></g>',
  '<g transform="translate(326 70)"><path d="M0 0v50" stroke="#475569" stroke-width="2"/><path d="M0 0h22l-6 8l6 8h-22z" fill="#dc2626"/></g>',
  LETTER(56,64,'เดือนและวันหยุด',['ไม่มีวันตรง → วันสิ้นเดือน','เดือน+วัน นับเดือนเต็มก่อน','ตรงวันหยุด → วันทำการถัดไป'],'#be123c',146,-2,1,12),
  FLOOR('#881337',.05), DUST(6,5992,'#fff',.4), vignette('dc2')]+person('W',318,'#f43f5e','#e8b88f','calm'))
o+=P('dcextend','[ภาพประกอบนิทาน เย็นโต๊ะทำงาน ไม้บรรทัดยาวต่อด้วยชิ้นใหม่ ลูกศรต่อเส้นเวลา บันทึกขยายเวลาติดกระดาษโน้ต โทนเขียวมะนาวกับกรมท่า แสงโคมไฟ] ไม้บรรทัด เส้นเวลา โน้ต ชายมั่นใจ (น้องม้วนกลาง)',
 [bg('dc3','#ecfccb','#1e3a8a','#57534e'), lamp(300,58,'#f2c94c',8), '<g transform="translate(232 104)"><rect width="60" height="12" fill="#fde68a" stroke="#a16207"/><rect x="60" width="34" height="12" fill="#bbf7d0" stroke="#15803d"/>'+''.join(f'<path d="M{6+i*8} 0v5" stroke="#a16207"/>' for i in range(11))+'<text x="77" y="9" text-anchor="middle" font-size="6" fill="#15803d" font-family="sans-serif" font-weight="900">+10</text></g>',
  STEPCARD(10,84,'1','วันสุดท้ายเดิม','ครบตามสัญญา','#4d7c0f',ICON('clock','#4d7c0f')), ARROW(70,102,'#ecfccb'),
  STEPCARD(80,84,'2','ขยาย 10 วัน','เริ่มวันถัดไป ม.193/7','#1d4ed8',ICON('pen','#1d4ed8')),
  NOTEBAR(10,128,'เขียนวันสิ้นสุดใหม่เป็นวันที่','#4d7c0f',140,-2),
  FLOOR('#000',.12), DUST(7,5993,'#ecfccb',.45), vignette('dc3')]+person('M',292,'#65a30d','#d8a882','calm'))
open('/home/claude/work/s599.js','w').write(o)
