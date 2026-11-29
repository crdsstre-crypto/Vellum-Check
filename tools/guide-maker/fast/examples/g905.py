import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('o17refrain','[ภาพประกอบนิทาน บ่ายในร้านขนมไทย ถาดขนมชั้น ป้ายห้ามเปิดร้านในตำบล แผนที่วงรัศมี โทนเขียวใบเตยกับชมพูขนม แสงบ่ายอุ่น] ถาดขนม แผนที่วงกลม ป้ายห้าม เหรียญ หนูแฮมสเตอร์ ชายมั่นใจ (น้องม้วนขวา)',
 [bg('o71','#dcfce7','#fce7f3','#a8a29e'), '<g transform="translate(230 70)"><rect width="70" height="50" rx="4" fill="#fff" stroke="#15803d" stroke-width="2"/><circle cx="35" cy="25" r="18" fill="#bbf7d0" opacity=".7" stroke="#15803d" stroke-dasharray="3 2"/><circle cx="35" cy="25" r="3" fill="#dc2626"/></g>', '<g transform="translate(300 118)">'+''.join(f'<rect x="{i*10}" y="0" width="8" height="12" rx="1" fill="{c}"/>' for i,c in enumerate(['#4ade80','#f472b6','#fde047','#4ade80']))+'</g>', HAMSTER(214,146,.45),
  LETTER(122,124,'สัญญาว่าจะไม่เปิดร้าน',['งดเว้นก็เป็นการชำระหนี้ (ม.194)'],'#15803d',124,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,693,'#fff',.45), vignette('o71')]+person('M',60,'#22c55e','#d8a882','calm'))
o+=P('o17vet','[ภาพประกอบนิทาน เช้าที่คลินิกสัตว์ ครอกลูกสุนัขในตะกร้า สัตวแพทย์ยกมือปฏิเสธ โทนฟ้าอ่อนกับเหลืองมะนาว แสงหน้าต่างคลินิก] ตะกร้าลูกสุนัข หูฟังหมอ ป้ายเลือก จับมือตกลง ลูกสุนัข หญิงมีหวัง (น้องม้วนซ้าย)',
 [bg('o72','#e0f2fe','#fef9c3','#a8a29e'), '<g transform="translate(226 110)"><path d="M0 0h70l-6 30h-58z" fill="#d6a46a" stroke="#92400e" stroke-width="2"/></g>', dog(244,108,'#fbbf24',.45), dog(270,106,'#f8fafc',.45), dog(294,108,'#a8a29e',.45), SIGN(290,66,46,'เลือก?','#0369a1','#fff',8),
  LETTER(56,64,'ให้หมอเลือกให้',['หมอแจ้งคนขาย → แจ้งคนซื้อ','หมอไม่เลือก → คนขายเลือก','(ม.201)'],'#0369a1',134,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(7,694,'#fff',.4), vignette('o72')]+person('W',318,'#38bdf8','#e8b88f','hopeful'))
o+=P('o17coin','[ภาพประกอบนิทาน เย็นที่โต๊ะคืนเงิน ธนบัตรรุ่นเก่ามีกากบาท ธนบัตรปัจจุบัน ตาชั่ง โทนม่วงพลัมกับทองอ่อน แสงโคมโต๊ะ] ธนบัตรเก่า ธนบัตรใหม่ ตาชั่ง สัญญายืม แรคคูน ชายอยากรู้ (น้องม้วนกลาง)',
 [bg('o73','#f3e8ff','#fef3c7','#a8a29e'), JSCALE(250,82,0,'#7c3aed','',''), '<g transform="translate(216 108) rotate(-8)"><rect width="34" height="18" rx="2" fill="#d6d3d1" stroke="#78716c"/><path d="M2 2l30 14M32 2l-30 14" stroke="#dc2626" stroke-width="2"/></g><g transform="translate(272 108) rotate(6)"><rect width="34" height="18" rx="2" fill="#bbf7d0" stroke="#15803d"/></g>', RACCOON(330,140,.4),
  STEPCARD(10,84,'1','ระบุเงินที่เลิกใช้','ถือว่าไม่ได้ระบุ (ม.197)','#7c3aed',ICON('coin','#7c3aed')), ARROW(70,102,'#7c3aed'),
  STEPCARD(80,84,'2','นิติกรรม','ใจสมัคร ชอบด้วยกฎหมาย (ม.149)','#ca8a04',ICON('pen','#ca8a04')),
  NOTEBAR(10,128,'คืนตามจำนวน + เก็บหลักฐานการโอน','#7c3aed',128,-2),
  FLOOR('#4c1d95',.05), DUST(7,695,'#fff',.45), vignette('o73')]+person('M',292,'#a78bfa','#c99a74','curious',glasses=True))
open('/home/claude/work/s905.js','w').write(o)
