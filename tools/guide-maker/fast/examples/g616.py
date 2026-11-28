import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('fsdollar','[ภาพประกอบนิทาน เคาน์เตอร์แลกเงินย่านท่องเที่ยว ป้ายอัตราแลกเปลี่ยนไฟวิ่ง แบงก์ร้อยดอลลาร์ใต้ไฟยูวีเรืองผิดปกติ ปากกาตรวจแบงก์ โทนเขียวดอลลาร์กับม่วงยูวี แสงไฟนีออน] ป้ายอัตรา แบงก์ ไฟยูวี ฮิปโป หญิงตกใจ (น้องม้วนขวา)',
 [bg('fs1','#dcfce7','#ede9fe','#a8a29e'), '<g transform="translate(232 58)"><rect width="80" height="22" rx="3" fill="#0f172a"/>'+''.join(f'<text x="{6+i*26}" y="15" font-size="8" fill="#4ade80" font-family="monospace" font-weight="900">{t}</text>' for i,t in enumerate(['USD','EUR','GBP']))+'</g>', '<g transform="translate(240 96) rotate(-6)"><rect width="58" height="26" rx="2" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><circle cx="29" cy="13" r="8" fill="none" stroke="#15803d"/><text x="8" y="10" font-size="7" fill="#15803d" font-family="sans-serif" font-weight="900">100</text></g>', '<g transform="translate(306 84)"><rect width="22" height="12" rx="3" fill="#7c3aed"/><path d="M2 12l-6 22M20 12l6 22" stroke="#a78bfa" stroke-width="3" opacity=".6"/></g>', HIPPO(348,142,.3),
  LETTER(122,64,'ดอลลาร์ปลอม',['รู้แล้วยังใช้ คุก ≤ 10 ปี ม.245','เงินต่างประเทศ โทษกึ่งหนึ่ง ม.247','มีไว้ใช้ คุก 1–15 ปี ม.244'],'#15803d',124,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,6161,'#fff',.4), vignette('fs1'), FG('r','#14532d',.12)]+person('W',60,'#22c55e','#e8b88f','worried'))
o+=P('fsstamp','[ภาพประกอบนิทาน โต๊ะบัญชีหลังร้าน สัญญาเก่ามีอากรแสตมป์ขีดฆ่า แหนบลอกแสตมป์ กาวแท่ง สัญญาใหม่รอติด โทนน้ำเงินเข้มกับแดงสแตมป์ แสงโคมโต๊ะ] สัญญา แสตมป์ขีดฆ่า แหนบ ชายครุ่นคิด (น้องม้วนซ้าย)',
 [bg('fs2','#dbeafe','#fecaca','#a8a29e'), lamp(300,58,'#f2c94c',8), '<g transform="translate(236 72)"><rect width="42" height="52" fill="#fff" stroke="#1e3a8a" stroke-width="2"/><rect x="24" y="6" width="14" height="16" fill="#fca5a5" stroke="#b91c1c"/><path d="M24 6l14 16M38 6l-14 16" stroke="#1e3a8a" stroke-width="2"/></g>', '<g transform="translate(290 96)"><path d="M0 0l20 24M4 -2l20 24" stroke="#64748b" stroke-width="3"/></g>', '<g transform="translate(316 100)"><rect width="30" height="38" fill="#fff" stroke="#1e3a8a"/><rect x="16" y="4" width="10" height="12" fill="none" stroke="#94a3b8" stroke-dasharray="2 2"/></g>',
  LETTER(56,64,'อากรแสตมป์ใช้แล้ว',['ลอกมาใช้ใหม่ คุก ≤ 3 ปี ม.256','อากร/ไปรษณีย์ = แสตมป์รัฐบาล','ใช้สัญญานั้นก็เสี่ยง ม.257'],'#1e3a8a',146,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(6,6162,'#fff',.4), vignette('fs2')]+person('M',318,'#3b82f6','#d8a882','worried'))
o+=P('fsimport','[ภาพประกอบนิทาน ตรอกหลังร้าน ชายแปลกหน้าเปิดกระเป๋าแสตมป์ไปรษณีย์ปึกใหญ่ ป้ายราคาถูกผิดปกติ ไฟถนนสลัว โทนม่วงค่ำกับส้มไฟ แสงไฟถนน] กระเป๋าแสตมป์ ป้ายราคา หญิงปฏิเสธ (น้องม้วนกลาง)',
 [bg('fs3','#ede9fe','#fed7aa','#57534e'), '<g transform="translate(240 92)"><rect width="56" height="34" rx="4" fill="#78350f"/><rect x="4" y="-10" width="48" height="14" fill="#fef3c7"/>'+''.join(f'<rect x="{6+i*9}" y="-8" width="7" height="9" fill="#fca5a5" stroke="#b91c1c"/>' for i in range(5))+'</g>', SIGN(306,70,40,'-80%','#ea580c','#fff',9,8),
  STEPCARD(10,84,'1','ทำปลอมแสตมป์','คุก 1–7 ปี ม.254','#6d28d9',ICON('shield','#6d28d9')), ARROW(70,102,'#ede9fe'),
  STEPCARD(80,84,'2','ขาย/ใช้','คุก ≤ 3 ปี ม.257','#ea580c',ICON('coin','#ea580c')),
  NOTEBAR(10,128,'ราคาถูกผิดปกติ อย่าซื้อ','#6d28d9',140,-2),
  FLOOR('#000',.12), DUST(7,6163,'#ede9fe',.45), vignette('fs3')]+person('W',292,'#8b5cf6','#e8b88f','calm'))
open('/home/claude/work/s616.js','w').write(o)
