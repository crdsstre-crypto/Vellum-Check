import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('n24equal','[ภาพประกอบนิทาน เช้าระเบียงบ้านไม้ยกพื้น โต๊ะไม้ แผนผังบ้านแบ่งสามส่วนเท่ากัน กุญแจรถเก่า โทนเขียวมะกอกกับครีม แสงเช้า] แผนผัง 3 ส่วน กุญแจรถ บ้านไม้ ต้นมะพร้าว ลูกโคอาล่า หญิงมีหวัง (น้องม้วนขวา)',
 [bg('u62','#ecfccb','#fefce8','#a8a29e'), '<g transform="translate(222 74)"><rect width="66" height="50" rx="3" fill="#fff" stroke="#4d7c0f" stroke-width="2"/><path d="M22 0v50M44 0v50" stroke="#4d7c0f" stroke-dasharray="3 2"/>'+''.join(f'<text x="{11+i*22}" y="30" text-anchor="middle" font-size="10" fill="#4d7c0f" font-family="sans-serif" font-weight="900">⅓</text>' for i in range(3))+'</g>', KOALA(330,96,.3),
  LETTER(122,132,'พี่เคยได้รถไปแล้ว',['ไม่ตัดสิทธิแบ่งมรดก (ม.1747)'],'#4d7c0f',130,-2,1,12),
  FLOOR('#365314',.05), DUST(7,822,'#fff',.45), vignette('u62')]+person('W',60,'#84cc16','#e8b88f','hopeful'))
o+=P('n24share','[ภาพประกอบนิทาน บ่ายในห้องรับแขกบ้านเก่า ปฏิทินผ่านไป 15 ปี สัญญาห้ามแบ่ง 20 ปีถูกขีด โทนฟ้าน้ำทะเลกับส้มพีช แสงบ่าย] ปฏิทิน 15 ปี สัญญาถูกขีด โฉนด โซฟา ลูกนาก ชายยิ้ม (น้องม้วนซ้าย)',
 [bg('u63','#cffafe','#ffedd5','#a8a29e'), doc(222,72,'ห้ามแบ่ง 20 ปี','#0e7490',-4,50,54), '<path d="M220 96l54 24" stroke="#dc2626" stroke-width="3"/>', DAYRING(306,104,'10','ปี',.55,'#0e7490',14), OTTER(170,144,.3),
  LETTER(56,64,'อยู่บ้านมา 15 ปี',['ครอบครอง → เรียกแบ่งได้','ห้ามแบ่งได้คราวละ ≤ 10 ปี','ญาติฟ้อง → ร้องสอดเอง (ม.1749)'],'#0e7490',138,-2,1,12),
  FLOOR('#164e63',.05), DUST(7,823,'#fff',.4), vignette('u63')]+person('M',318,'#06b6d4','#d8a882','smile',glasses=True))
o+=P('n24lost','[ภาพประกอบนิทาน เย็นที่แปลงที่ดินแบ่งเสร็จ หมุดเขตถูกถอน หมายศาลจากคนนอก ปฏิทิน 3 เดือน โทนน้ำตาลดินกับม่วงอ่อน แสงเย็น] หมุดเขต หมายศาล ปฏิทิน 3 เดือน รั้ว ลูกแพะ หญิงจดจ่อ (น้องม้วนกลาง)',
 [bg('u64','#f5e6d3','#ede9fe','#a8a29e'), '<g transform="translate(224 112)">'+''.join(f'<rect x="{i*16}" width="4" height="22" fill="#92400e"/>' for i in range(4))+'<path d="M0 6h52M0 14h52" stroke="#92400e" stroke-width="2"/></g>', DAYRING(300,88,'3','เดือน',.5,'#6d28d9',14), GOAT(330,148,.28),
  STEPCARD(10,84,'1','ส่วนที่แบ่งหลุดมือ','ทายาทอื่นทดแทน','#92400e',ICON('shield','#92400e')), ARROW(70,102,'#92400e'),
  STEPCARD(80,84,'2','ฟ้องเรียก','ภายใน 3 เดือน','#6d28d9',ICON('clock','#6d28d9')),
  NOTEBAR(10,128,'ไม่มีทายาทเลย → ตกแก่แผ่นดิน','#92400e',126,-2),
  FLOOR('#78350f',.05), DUST(7,824,'#fff',.45), vignette('u64')]+person('W',292,'#b45309','#e8b88f','focus'))
open('/home/claude/work/s938.js','w').write(o)
