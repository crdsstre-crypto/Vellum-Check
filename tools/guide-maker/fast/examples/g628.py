import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('rschange','[ภาพประกอบนิทาน หน้าร้านกาแฟ ป้ายภาษาอังกฤษล้วนถูกขีดคำถาม ป้ายใหม่ภาษาไทยตัวใหญ่พร้อมอังกฤษตัวเล็ก ร้านสาขาสองมีคำว่าสาขา โทนน้ำตาลกาแฟกับครีม แสงเช้า] ป้ายเก่า ป้ายใหม่ สาขา นาก ชายลังเล (น้องม้วนขวา)',
 [bg('rs1','#e7d3b8','#fffbeb','#a8a29e'), SIGN(234,58,50,'DOI HOUSE','#78350f','#fde68a',7,-6), '<path d="M236 58l50 20" stroke="#dc2626" stroke-width="3"/>', '<g transform="translate(240 90)"><rect width="82" height="26" rx="3" fill="#fff" stroke="#78350f" stroke-width="2"/><text x="41" y="13" text-anchor="middle" font-size="9" fill="#78350f" font-family="sans-serif" font-weight="900">บ้านกาแฟดอย</text><text x="41" y="22" text-anchor="middle" font-size="5.5" fill="#a16207" font-family="sans-serif">DOI HOUSE · สาขา 2</text></g>', OTTER(348,142,.32),
  LETTER(122,64,'ป้ายร้าน',['ต้องเป็นอักษรไทย อ่านง่าย ม.15','ชื่อต้องตรงที่จด','สาขาต้องมีคำว่า “สาขา”'],'#78350f',124,-2,1,12),
  FLOOR('#451a03',.05), DUST(7,6281,'#fff',.4), vignette('rs1'), FG('r','#451a03',.12)]+person('M',60,'#b45309','#d8a882','worried'))
o+=P('rssign','[ภาพประกอบนิทาน รถขนย้ายกล่องร้าน ใบทะเบียนพาณิชย์ในกรอบบนผนัง ปฏิทินสามสิบวัน ใบแทนใบทะเบียน โทนเขียวมิ้นต์กับส้ม แสงบ่าย] กล่องย้าย กรอบใบทะเบียน ปฏิทิน หญิงจัดของ (น้องม้วนซ้าย)',
 [bg('rs2','#d1fae5','#ffedd5','#a8a29e'), ''.join(f'<rect x="{232+(i%3)*22}" y="{108-(i//3)*18}" width="20" height="18" fill="#d6b48a" stroke="#92400e"/>' for i in range(5)), '<g transform="translate(300 60)"><rect width="40" height="32" fill="#a16207"/><rect x="4" y="4" width="32" height="24" fill="#fffbeb"/><text x="20" y="18" text-anchor="middle" font-size="5.5" fill="#15803d" font-family="sans-serif" font-weight="900">ใบทะเบียน</text></g>', DAYRING(316,116,'30','วัน',.8,'#059669',14),
  LETTER(56,64,'เปลี่ยน ย้าย เลิก',['เปลี่ยน/เลิก แจ้งใน 30 วัน ม.13','ใบหาย ขอใบแทนใน 30 วัน','แสดงใบทะเบียนที่เปิดเผย ม.14'],'#059669',146,-2,1,12),
  FLOOR('#064e3b',.05), DUST(6,6282,'#fff',.4), vignette('rs2')]+person('W',318,'#10b981','#e8b88f','calm'))
o+=P('rsrevoke','[ภาพประกอบนิทาน โกดังสินค้าปลอมถูกตีตรา ใบทะเบียนพาณิชย์ถูกฉีก นายทะเบียนถือแฟ้มตรวจ ป้ายห้ามประกอบกิจการ โทนแดงเข้มกับเทา แสงเย็น] กล่องตรา ใบทะเบียนฉีก แฟ้ม ชายตกใจ (น้องม้วนกลาง)',
 [bg('rs3','#fee2e2','#e5e7eb','#57534e'), ''.join(f'<rect x="{236+i*24}" y="{100}" width="20" height="22" fill="#a8a29e" stroke="#57534e"/>' for i in range(3)), SEAL(262,82,'ปลอม','#b91c1c',-10,40), '<g transform="translate(306 66)"><path d="M0 0h20l-4 30h-16z" fill="#fffbeb" stroke="#a16207"/><path d="M20 0h14v30h-18z" fill="#fffbeb" stroke="#a16207" transform="rotate(10 27 15)"/></g>',
  STEPCARD(10,84,'1','ปลอม/ปนสินค้า','ถอนใบทะเบียน ม.16','#b91c1c',ICON('shield','#b91c1c')), ARROW(70,102,'#fee2e2'),
  STEPCARD(80,84,'2','ทำต่อหลังถูกถอน','คุก ≤ 1 ปี ม.21','#57534e',ICON('coin','#57534e')),
  NOTEBAR(10,128,'ใครก็ขอดู/คัดสำเนาทะเบียนได้ ม.18','#b91c1c',156,-2),
  FLOOR('#000',.12), DUST(7,6283,'#fee2e2',.45), vignette('rs3')]+person('M',292,'#ef4444','#d8a882','worried'))
open('/home/claude/work/s628.js','w').write(o)
