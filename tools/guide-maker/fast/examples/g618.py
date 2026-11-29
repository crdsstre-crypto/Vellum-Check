import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bjoffer','[ภาพประกอบนิทาน ร้านมือถือมือสอง ตู้กระจกมือถือเรียง ซองเงินหนาถูกยื่นข้ามเคาน์เตอร์ มือปัดออก เงาคนใส่สูทลับๆ โทนเทาเข้มกับแดงเตือน แสงไฟร้านเย็น] ตู้มือถือ ซองเงิน มือปัด แรคคูน ชายปฏิเสธ (น้องม้วนขวา)',
 [bg('bj1','#e5e7eb','#fecaca','#a8a29e'), '<g transform="translate(232 60)"><rect width="76" height="40" rx="3" fill="#cbd5e1" opacity=".6" stroke="#334155"/>'+''.join(f'<rect x="{6+i*18}" y="8" width="12" height="22" rx="2" fill="#1e293b"/>' for i in range(4))+'</g>', '<g transform="translate(262 108) rotate(-8)"><rect width="40" height="22" rx="2" fill="#a16207"/><path d="M0 0l20 12l20 -12" stroke="#fde68a" fill="none"/></g>', '<path d="M314 112l14 -10M314 102l14 10" stroke="#dc2626" stroke-width="4"/>', RACCOON(348,142,.34),
  LETTER(122,64,'สินบนกระบวนการยุติธรรม',['ให้ตำรวจ/อัยการ/ศาล ม.167','คุก ≤ 7 ปี ปรับ ≤ 1.4 แสน','แค่รับว่าจะให้ ก็ผิด'],'#b91c1c',124,-2,1,12),
  FLOOR('#334155',.05), DUST(7,6181,'#fff',.4), vignette('bj1'), FG('r','#334155',.12)]+person('M',60,'#64748b','#d8a882','worried'))
o+=P('bjbroker','[ภาพประกอบนิทาน ร้านกาแฟมุมมืด ชายใส่แว่นดำอ้างเส้นสาย โทรศัพท์โชว์รูปถ่ายกับเจ้าหน้าที่ ใบเรียกเงินสองแสน โทนน้ำตาลกาแฟกับม่วงหม่น แสงสลัว] โต๊ะกาแฟ มือถือ ใบเรียกเงิน หญิงระแวง (น้องม้วนซ้าย)',
 [bg('bj2','#d6b48a','#ddd6fe','#a8a29e'), '<ellipse cx="282" cy="124" rx="50" ry="8" fill="#78350f"/>', '<g transform="translate(244 104)"><rect width="14" height="16" rx="3" fill="#fff"/><path d="M14 4c6 0 6 8 0 8" stroke="#fff" stroke-width="2" fill="none"/></g>', '<g transform="translate(276 68)"><rect width="26" height="44" rx="4" fill="#1e293b"/><rect x="3" y="5" width="20" height="30" fill="#e9d5ff"/><circle cx="10" cy="16" r="4" fill="#475569"/><circle cx="17" cy="16" r="4" fill="#64748b"/></g>', '<g transform="translate(310 90) rotate(6)"><rect width="30" height="22" fill="#fff" stroke="#7c3aed"/><text x="15" y="15" text-anchor="middle" font-size="8" fill="#dc2626" font-family="sans-serif" font-weight="900">2แสน</text></g>',
  LETTER(56,64,'คนกลางวิ่งเต้น',['เรียกเงินจูงใจเจ้าพนักงาน ม.143','ร้านที่จ่ายก็เสี่ยงผิด','มักเป็นการหลอกเอาเงิน'],'#6d28d9',146,-2,1,12),
  FLOOR('#3b0764',.05), DUST(6,6182,'#fff',.4), vignette('bj2')]+person('W',318,'#a855f7','#e8b88f','worried'))
o+=P('bjreport','[ภาพประกอบนิทาน โต๊ะทนาย มือถืออัดเสียงหน้าจอแสดงคลื่นเสียง แฟ้มหลักฐานกล้องวงจรปิด ใบรับซื้อ โล่ความยุติธรรม โทนน้ำเงินเข้มกับทอง แสงโคมไฟ] มือถืออัดเสียง แฟ้ม โล่ ชายมั่นใจ (น้องม้วนกลาง)',
 [bg('bj3','#dbeafe','#fef3c7','#57534e'), '<g transform="translate(240 70)"><rect width="30" height="50" rx="5" fill="#1e293b"/><rect x="3" y="6" width="24" height="34" fill="#dbeafe"/>'+''.join(f'<rect x="{6+i*4}" y="{23-h}" width="2" height="{h*2}" fill="#1d4ed8"/>' for i,h in enumerate([3,6,9,5,8,4]))+'</g>', '<g transform="translate(296 82)"><path d="M18 0l18 6v14c0 12 -18 20 -18 20s-18 -8 -18 -20v-14z" fill="#fde68a" stroke="#a16207" stroke-width="2"/><path d="M10 18l6 6l10 -12" stroke="#a16207" stroke-width="3" fill="none"/></g>',
  STEPCARD(10,84,'1','ไม่จ่าย ไม่รับปาก','เก็บหลักฐาน','#1d4ed8',ICON('shield','#1d4ed8')), ARROW(70,102,'#dbeafe'),
  STEPCARD(80,84,'2','เจ้าหน้าที่เรียกเงิน','ม.149 โทษหนักมาก','#a16207',ICON('mag','#a16207')),
  NOTEBAR(10,128,'สู้คดีผ่านทนายตามขั้นตอน','#1d4ed8',140,-2),
  FLOOR('#000',.12), DUST(7,6183,'#dbeafe',.45), vignette('bj3')]+person('M',292,'#3b82f6','#d8a882','calm'))
open('/home/claude/work/s618.js','w').write(o)
