import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('mrbuy','[ภาพประกอบนิทาน ร้านกล้อง ตู้กระจกเลนส์เรียง กล้องตัวใหญ่บนเคาน์เตอร์ สัญญาผ่อนศูนย์เปอร์เซ็นต์ บัตรประชาชนอายุสิบแปด โทนกรมท่ากับส้มสด แสงสปอตไลต์ตู้โชว์] ตู้เลนส์ กล้อง สัญญา บัตร นกฮูก หญิงกังวล (น้องม้วนขวา)',
 [bg('mr1','#e0e7ff','#ffedd5','#a8a29e'), '<g transform="translate(230 58)"><rect width="74" height="44" rx="3" fill="#cbd5e1" opacity=".6" stroke="#334155"/>'+''.join(f'<circle cx="{12+i*17}" cy="22" r="7" fill="#1e293b" stroke="#64748b" stroke-width="2"/>' for i in range(4))+'</g>', '<g transform="translate(240 112)"><rect width="40" height="26" rx="5" fill="#1e293b"/><circle cx="22" cy="13" r="9" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="4" y="-4" width="10" height="5" fill="#1e293b"/></g>', idcard(292,108,-6), OWL(346,142,.36),
  LETTER(122,64,'ใครบอกล้างได้',['พ่อแม่ (ผู้แทน) ม.175','บอกล้าง → กลับฐานะเดิม','เรียกคืนภายใน 1 ปี ม.176'],'#4338ca',124,-2,1,12),
  FLOOR('#312e81',.05), DUST(7,6041,'#fff',.4), vignette('mr1'), FG('r','#312e81',.12)]+person('W',60,'#6366f1','#e8b88f','worried'))
o+=P('mrcancel','[ภาพประกอบนิทาน ห้องนั่งเล่นบ้าน พ่อโอนค่างวดผ่านมือถือ ใบเสร็จงวดที่สามซ้อน ตราประทับยอมรับ โทนเขียวมะกอกกับครีม แสงบ่ายอบอุ่น] มือถือ ใบเสร็จ ตรา ชายยิ้ม (น้องม้วนซ้าย)',
 [bg('mr2','#ecfccb','#fffbeb','#a8a29e'), '<g transform="translate(236 66)"><rect width="30" height="52" rx="5" fill="#1e293b"/><rect x="3" y="6" width="24" height="38" fill="#f7fee7"/><text x="15" y="22" text-anchor="middle" font-size="6" fill="#4d7c0f" font-family="sans-serif" font-weight="900">งวด 3</text><path d="M8 30l5 5l9 -10" stroke="#16a34a" stroke-width="2.5" fill="none"/></g>', ''.join(f'<rect x="{278+i*6}" y="{78+i*6}" width="36" height="26" fill="#fff" stroke="#4d7c0f"/>' for i in range(3)), SEAL(320,120,'ยอมรับ','#16a34a',-8,44),
  LETTER(56,64,'ให้สัตยาบัน',['ยอมรับ → สมบูรณ์แต่แรก','จ่ายงวด/ให้ประกัน = ยอมรับ','ต้องทำหลังมูลเหตุหมด'],'#4d7c0f',146,-2,1,12),
  FLOOR('#365314',.05), DUST(6,6042,'#fff',.4), vignette('mr2')]+person('M',318,'#65a30d','#d8a882','happy'))
o+=P('mrratify','[ภาพประกอบนิทาน เค้กวันเกิดเลขยี่สิบ เทียนไขสองเล่ม ปฏิทินวงหนึ่งปีถัดมา นาฬิกาทราย โทนชมพูบานเย็นกับฟ้า แสงเทียนนุ่ม] เค้ก 20 ปฏิทิน นาฬิกาทราย หญิงคิด (น้องม้วนกลาง)',
 [bg('mr3','#fae8ff','#e0f2fe','#57534e'), '<g transform="translate(240 96)"><rect width="50" height="30" rx="4" fill="#f9a8d4"/><rect y="-8" width="50" height="10" rx="4" fill="#fbcfe8"/><text x="25" y="20" text-anchor="middle" font-size="12" fill="#fff" font-family="sans-serif" font-weight="900">20</text><path d="M18 -8v-10M32 -8v-10" stroke="#f59e0b" stroke-width="3"/><circle cx="18" cy="-20" r="2.5" fill="#f97316"/><circle cx="32" cy="-20" r="2.5" fill="#f97316"/></g>', SANDGLASS(318,96,'#a21caf',.85),
  STEPCARD(10,84,'1','อาจให้สัตยาบันได้','นับ 1 ปี ม.181','#a21caf',ICON('clock','#a21caf')), ARROW(70,102,'#fae8ff'),
  STEPCARD(80,84,'2','ทำสัญญาเกิน 10 ปี','บอกล้างไม่ได้','#0369a1',ICON('shield','#0369a1')),
  NOTEBAR(10,128,'ครบ 20 ผ่อนต่อเอง = ยอมรับ','#a21caf',140,-2),
  FLOOR('#000',.12), DUST(7,6043,'#fae8ff',.45), vignette('mr3')]+person('W',292,'#c026d3','#e8b88f','calm'))
open('/home/claude/work/s604.js','w').write(o)
