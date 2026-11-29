import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ibappeal','[ภาพประกอบนิทาน ห้องประชุมกรมทรัพย์สินทางปัญญา โต๊ะยาวคณะกรรมการ โลโก้แบรนด์สตรีทบนจอ ตราไม่รับจดถูกขีดคำถาม โทนดำเท่กับเหลืองนีออน แสงห้องประชุม] โต๊ะยาว จอโลโก้ ตรา ฮิปโป หญิงตั้งใจ (น้องม้วนขวา)',
 [bg('ib1','#e5e7eb','#fef08a','#a8a29e'), '<g transform="translate(236 58)"><rect width="76" height="44" rx="3" fill="#111827"/><circle cx="38" cy="22" r="14" fill="none" stroke="#facc15" stroke-width="3"/><path d="M30 22l6 6l10 -12" stroke="#facc15" stroke-width="3" fill="none"/></g>', '<rect x="232" y="112" width="96" height="10" rx="3" fill="#7c4a1e"/>', SEAL(320,100,'อุทธรณ์','#2563eb',-8,46), HIPPO(350,142,.28),
  LETTER(122,64,'คณะกรรมการเครื่องหมาย',['วินิจฉัยอุทธรณ์นายทะเบียน ม.96','สั่งเพิกถอนการจดทะเบียน','ให้คำปรึกษารัฐมนตรี'],'#ca8a04',124,-2,1,12),
  FLOOR('#111827',.05), DUST(7,6201,'#fff',.4), vignette('ib1'), FG('r','#111827',.12)]+person('W',60,'#eab308','#e8b88f','calm'))
o+=P('ibsummon','[ภาพประกอบนิทาน สตูดิโอแบรนด์เสื้อ ราวแขวนเสื้อพิมพ์โลโก้ กล่องหลักฐานยอดขาย ภาพป้ายร้าน ซองหนังสือเรียก โทนชมพูสตรีทกับฟ้า แสงสตูดิโอ] ราวเสื้อ กล่องหลักฐาน ซอง ชายเตรียมเอกสาร (น้องม้วนซ้าย)',
 [bg('ib2','#fce7f3','#dbeafe','#a8a29e'), '<path d="M232 62h70" stroke="#64748b" stroke-width="3"/>'+''.join(f'<g transform="translate({238+i*22} 64)"><path d="M0 0l-8 8v28h20v-28l-8 -8z" fill="{c}"/><circle cx="2" cy="18" r="4" fill="#111827"/></g>' for i,c in enumerate(['#fbcfe8','#bae6fd','#fef08a'])), '<g transform="translate(296 104)"><rect width="40" height="28" fill="#d6b48a" stroke="#92400e"/><path d="M6 8h28M6 14h22M6 20h26" stroke="#92400e"/></g>', envelope(240,112,.6,'#fffaf0','#e6dccb',-6,'#db2777'),
  LETTER(56,64,'ถูกเรียกไปชี้แจง',['เรียกให้ข้อเท็จจริง/เอกสาร ม.102','ส่งหลักฐานใช้โลโก้จริง','ไม่ไป อุทธรณ์อาจอ่อน'],'#db2777',146,-2,1,12),
  FLOOR('#831843',.05), DUST(6,6202,'#fff',.4), vignette('ib2')]+person('M',318,'#ec4899','#d8a882','calm'))
o+=P('ibfine','[ภาพประกอบนิทาน ประตูร้านเจ้าหน้าที่ลิขสิทธิ์ยืนรอพร้อมบัตร ป้ายห้ามขัดขวาง ปฏิทินวันนัดวงแดง ค้อนกำกับโทษ โทนแดงเลือดหมูกับครีม แสงเย็น] ประตู ป้าย ปฏิทิน หญิงรีบ (น้องม้วนกลาง)',
 [bg('ib3','#fee2e2','#fffbeb','#57534e'), '<g transform="translate(240 58)"><rect width="44" height="72" rx="3" fill="#7c4a1e"/><circle cx="36" cy="38" r="3" fill="#fde68a"/></g>', idcard(296,64,-6), CALGRID(292,98,'วันนัด',{9:'#dc2626'},None,'#b91c1c',50),
  STEPCARD(10,84,'1','ไม่มา/ไม่ส่ง','คุก ≤ 3 ด. ม.71','#b91c1c',ICON('mail','#b91c1c')), ARROW(70,102,'#fee2e2'),
  STEPCARD(80,84,'2','ขัดขวางเจ้าหน้าที่','คุก ≤ 3 ด. ม.72','#57534e',ICON('shield','#57534e')),
  NOTEBAR(10,128,'ไปไม่ได้ ทำหนังสือขอเลื่อน','#b91c1c',140,-2),
  FLOOR('#000',.12), DUST(7,6203,'#fee2e2',.45), vignette('ib3')]+person('W',292,'#e11d48','#e8b88f','worried'))
open('/home/claude/work/s620.js','w').write(o)
