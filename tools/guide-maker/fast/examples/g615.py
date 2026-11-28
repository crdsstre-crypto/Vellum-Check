import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('dddead','[ภาพประกอบนิทาน ร้านขนมเปี๊ยะเก่าแก่ ตู้กระจกขนมเรียง รูปขาวดำผู้ก่อตั้งกรอบทองบนผนัง พวงมาลัยดาวเรือง มือถือแสดงโพสต์ใส่ความ โทนแดงจีนกับทองเก่า แสงอุ่นภายในร้าน] รูปผู้ก่อตั้ง พวงมาลัย มือถือ นกฮูก ชายเศร้า (น้องม้วนขวา)',
 [bg('dd1','#fee2e2','#fde68a','#a8a29e'), '<g transform="translate(244 58)"><rect width="40" height="48" fill="#a16207"/><rect x="4" y="4" width="32" height="40" fill="#e7e5e4"/><circle cx="20" cy="20" r="8" fill="#78716c"/><path d="M8 40c4 -10 20 -10 24 0" fill="#78716c"/></g>', '<path d="M240 108c10 8 38 8 48 0" stroke="#f59e0b" stroke-width="6" fill="none" stroke-dasharray="4 2"/>', '<g transform="translate(300 90)"><rect width="26" height="44" rx="4" fill="#1e293b"/><rect x="3" y="5" width="20" height="30" fill="#fef2f2"/><path d="M6 12h14M6 18h10M6 24h12" stroke="#dc2626" stroke-width="2"/></g>', OWL(348,142,.34),
  LETTER(122,64,'ใส่ความผู้ล่วงลับ',['ทำให้ลูก/คู่สมรสเสียชื่อ ม.327','โทษตาม ม.326','โพสต์เผยแพร่ หนักขึ้น ม.328'],'#b91c1c',124,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,6151,'#fff',.4), vignette('dd1'), FG('r','#7f1d1d',.12)]+person('M',60,'#dc2626','#d8a882','worried'))
o+=P('ddcourt','[ภาพประกอบนิทาน ห้องพิจารณา ทนายยืนแถลงที่โพเดียม ฟองคำพูดมีโล่คุ้มกัน ตาชั่ง ผนังไม้ โทนน้ำตาลไม้กับฟ้าเงิน แสงห้องพิจารณา] โพเดียม โล่ ตาชั่ง หญิงยิ้ม (น้องม้วนซ้าย)',
 [bg('dd2','#fef3c7','#e0f2fe','#a8a29e'), '<g transform="translate(240 92)"><path d="M0 0h40l-6 44h-28z" fill="#7c4a1e"/><rect x="-4" y="-6" width="48" height="8" rx="2" fill="#92400e"/></g>', '<g transform="translate(300 70)"><path d="M0 0h40v20h-26l-8 8v-8h-6z" fill="#fff" stroke="#0369a1" stroke-width="2"/><path d="M20 4l8 3v6c0 4 -8 7 -8 7s-8 -3 -8 -7v-6z" fill="#7dd3fc" stroke="#0369a1"/></g>', JSCALE(318,112,4,'#a16207','',''),
  LETTER(56,64,'ร้องทุกข์และพูดในศาล',['ยอมความได้ ม.333','ผู้เสียหายตาย → ลูกร้องได้','พูดในศาลเพื่อคดี ไม่ผิด ม.331'],'#0369a1',146,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(6,6152,'#fff',.4), vignette('dd2')]+person('W',318,'#0ea5e9','#e8b88f','happy'))
o+=P('ddpublish','[ภาพประกอบนิทาน แท่นพิมพ์หนังสือพิมพ์ หน้าข่าวพาดหัวคำพิพากษา เครื่องทำลายเอกสารกินโปสเตอร์ใส่ความ โทนเทาหมึกพิมพ์กับเหลืองสด แสงโรงพิมพ์] หนังสือพิมพ์ เครื่องทำลาย ชายพอใจ (น้องม้วนกลาง)',
 [bg('dd3','#e5e7eb','#fef08a','#57534e'), '<g transform="translate(236 62)"><rect width="56" height="66" fill="#fff" stroke="#334155" stroke-width="2"/><rect x="4" y="4" width="48" height="10" fill="#334155"/><text x="28" y="12" text-anchor="middle" font-size="6.5" fill="#fef08a" font-family="sans-serif" font-weight="900">คำพิพากษา</text>'+''.join(f'<rect x="6" y="{20+i*8}" width="{44-i*4}" height="4" fill="#94a3b8"/>' for i in range(5))+'</g>', '<g transform="translate(304 96)"><rect width="36" height="30" rx="3" fill="#475569"/>'+''.join(f'<path d="M{6+i*6} 30v10" stroke="#dc2626" stroke-width="2"/>' for i in range(5))+'<rect x="6" y="-10" width="24" height="12" fill="#fecaca"/></g>',
  STEPCARD(10,84,'1','ยึดทำลาย','ของที่มีข้อความ ม.332','#334155',ICON('shield','#334155')), ARROW(70,102,'#e5e7eb'),
  STEPCARD(80,84,'2','ลงประกาศ','จำเลยจ่ายค่าโฆษณา','#ca8a04',ICON('mail','#ca8a04')),
  NOTEBAR(10,128,'ขอให้ทนายใส่คำขอนี้ในคำฟ้อง','#334155',140,-2),
  FLOOR('#000',.12), DUST(7,6153,'#e5e7eb',.45), vignette('dd3')]+person('M',292,'#64748b','#d8a882','happy'))
open('/home/claude/work/s615.js','w').write(o)
