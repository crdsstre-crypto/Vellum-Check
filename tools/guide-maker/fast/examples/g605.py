import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('kcclass','[ภาพประกอบนิทาน ห้องคลาสศิลปะเด็ก ขาตั้งวาดรูปเล็ก ขวดสีกระเด็น มือถือจอแตกบนพื้น ภาพวาดเด็กติดผนัง โทนเหลืองสดใสกับฟ้าสด แสงหน้าต่างสว่าง] ขาตั้ง ขวดสี มือถือแตก ลูกเป็ด ครูหญิงตกใจ (น้องม้วนขวา)',
 [bg('kc1','#fef9c3','#bae6fd','#a8a29e'), ''.join(f'<rect x="{232+i*22}" y="58" width="18" height="16" fill="{c}" stroke="#a16207"/>' for i,c in enumerate(['#fca5a5','#86efac','#93c5fd','#fde68a'])), '<g transform="translate(244 84)"><path d="M0 50l12 -50l12 50M4 34h16" stroke="#92400e" stroke-width="2.5" fill="none"/><rect x="2" y="4" width="20" height="22" fill="#fff" stroke="#92400e"/></g>',
  '<g transform="translate(286 124) rotate(-14)"><rect width="20" height="30" rx="3" fill="#1e293b"/><path d="M4 6l12 10l-8 4l10 8" stroke="#e2e8f0" stroke-width="1.2" fill="none"/></g><g transform="translate(316 112)"><rect width="10" height="16" rx="2" fill="#ec4899"/><path d="M10 6c10 -2 14 6 20 2" stroke="#ec4899" stroke-width="3" fill="none"/></g>', DUCKLING(348,142,.38),
  LETTER(122,64,'เด็กทำของพัง',['เด็กต้องรับผิดเอง ม.429','พ่อแม่รับผิดร่วม','ครู/ผู้ดูแล รับผิดร่วม ม.430'],'#ca8a04',124,-2,1,12),
  FLOOR('#713f12',.05), DUST(7,6051,'#fff',.4), vignette('kc1'), FG('r','#713f12',.12)]+person('W',60,'#f59e0b','#e8b88f','worried'))
o+=P('kcbreak','[ภาพประกอบนิทาน กระดานกฎคลาสพร้อมไอคอนห้ามขว้าง กล้องวงจรปิดมุมเพดาน ตะกร้าเก็บมือถือผู้ปกครองนอกห้อง โทนเขียวใบไม้กับครีม แสงสาย] กระดานกฎ กล้อง ตะกร้า ชายครูชี้ (น้องม้วนซ้าย)',
 [bg('kc2','#dcfce7','#fffbeb','#a8a29e'), '<g transform="translate(236 62)"><rect width="62" height="50" rx="3" fill="#166534"/>'+''.join(f'<path d="M8 {12+i*11}h46" stroke="#bbf7d0" stroke-width="2" stroke-dasharray="{6+i*3} 3"/>' for i in range(4))+'</g>', '<g transform="translate(318 60)"><rect width="22" height="12" rx="3" fill="#334155"/><circle cx="20" cy="6" r="4" fill="#0f172a"/><circle cx="20" cy="6" r="1.6" fill="#ef4444"/></g>', '<g transform="translate(300 112)"><path d="M0 0h34l-4 22h-26z" fill="#d6b48a" stroke="#92400e"/>'+''.join(f'<rect x="{5+i*9}" y="-10" width="7" height="12" rx="2" fill="#1e293b"/>' for i in range(3))+'</g>',
  LETTER(56,64,'ระมัดระวังตามสมควร',['ผู้เสียหายพิสูจน์ (ม.430)','มีกฎคลาส/อัตราครู','บันทึกเหตุทันที'],'#15803d',146,-2,1,12),
  FLOOR('#14532d',.05), DUST(6,6052,'#fff',.4), vignette('kc2')]+person('M',318,'#22c55e','#d8a882','calm'))
o+=P('kcrecourse','[ภาพประกอบนิทาน เย็นห้องเงียบหลังคลาส ใบเสร็จค่าซ่อมจอ ลูกศรวนกลับไปหาครอบครัวเด็ก แฟ้มใบสมัครคลาส โทนส้มคาราเมลกับน้ำเงิน แสงเย็น] ใบเสร็จ ลูกศรวน แฟ้ม หญิงจริงจัง (น้องม้วนกลาง)',
 [bg('kc3','#fed7aa','#1e3a8a','#57534e'), '<g transform="translate(236 74)"><rect width="40" height="50" fill="#fff" stroke="#c2410c" stroke-width="2"/><text x="20" y="14" text-anchor="middle" font-size="6.5" fill="#c2410c" font-family="sans-serif" font-weight="900">ค่าซ่อมจอ</text><path d="M6 24h28M6 32h22M6 40h26" stroke="#cbd5e1"/></g>', '<path d="M290 80c26 -10 40 20 20 34" stroke="#c2410c" stroke-width="3" fill="none"/><path d="M306 116l6 -8l4 8z" fill="#c2410c"/>',
  STEPCARD(10,84,'1','ร้านจ่ายแทน','ค่าเสียหายผู้ปกครอง','#c2410c',ICON('coin','#c2410c')), ARROW(70,102,'#fed7aa'),
  STEPCARD(80,84,'2','ไล่เบี้ย','ม.431 + ม.426','#1e3a8a',ICON('pen','#1e3a8a')),
  NOTEBAR(10,128,'ใบสมัครบอกกฎความปลอดภัย','#c2410c',140,-2),
  FLOOR('#000',.12), DUST(7,6053,'#fed7aa',.45), vignette('kc3')]+person('W',292,'#ea580c','#e8b88f','calm'))
open('/home/claude/work/s605.js','w').write(o)
