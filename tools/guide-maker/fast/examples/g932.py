import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('b23revoke','[ภาพประกอบนิทาน เช้าในห้องนั่งเล่นบ้านไม้ พินัยกรรมสองฉบับ ฉบับหนึ่งถูกฉีก อีกฉบับอยู่ในแฟ้มทนาย โทนเหลืองมะนาวกับฟ้าหม่น แสงเช้า] พินัยกรรมฉีก แฟ้มทนาย ซองเอกสาร ลูกแมว หญิงตื่นตัว (น้องม้วนขวา)',
 [bg('u44','#fef9c3','#e0f2fe','#a8a29e'), '<g transform="translate(222 80)"><path d="M0 0h22l-4 30l6 26h-24z" fill="#fff" stroke="#a16207" stroke-width="2"/><path d="M28 2h20v54h-26l-4 -26z" fill="#fff" stroke="#a16207" stroke-width="2" transform="rotate(8 30 30)"/></g>', doc(288,72,'ฉบับ 2','#0369a1',4,40,50), KITTEN(330,146,.34),
  LETTER(122,132,'ฉีกฉบับเดียว',['มีหลายต้นฉบับ ต้องทำทุกฉบับ (ม.1695)'],'#a16207',134,-2,1,12),
  FLOOR('#713f12',.05), DUST(7,804,'#fff',.45), vignette('u44')]+person('W',60,'#eab308','#e8b88f','curious'))
o+=P('b23sold','[ภาพประกอบนิทาน บ่ายลานขายรถมือสอง รถกระบะติดป้ายขายแล้ว นาฬิกาทราย สมุดหนี้ โทนส้มพีชกับเทาเขียว แสงบ่าย] รถกระบะ ป้ายขายแล้ว นาฬิกาทราย สมุดหนี้ เต่า ชายภูมิใจ (น้องม้วนซ้าย)',
 [bg('u45','#ffedd5','#e2e8f0','#a8a29e'), '<g transform="translate(220 90)"><rect y="14" width="76" height="22" rx="5" fill="#94a3b8"/><path d="M8 14l8 -14h22l6 14z" fill="#cbd5e1"/><circle cx="16" cy="38" r="7" fill="#1e293b"/><circle cx="60" cy="38" r="7" fill="#1e293b"/></g>', SIGN(282,66,44,'ขายแล้ว','#c2410c','#fff',8), TURTLE(170,140,.34),
  LETTER(56,64,'ขายของที่ยกให้',['ขายโดยตั้งใจ → ข้อนั้นถอน (ม.1696)','ยกหนี้ → ได้เท่ายอดค้าง (ม.1682)'],'#c2410c',136,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,805,'#fff',.4), vignette('u45')]+person('M',318,'#f97316','#d8a882','proud',glasses=True))
o+=P('b23lapse','[ภาพประกอบนิทาน เย็นในศาลาวัด พวงมาลัย พินัยกรรมม้วน ลูกศรทรัพย์กลับไปหาทายาท โทนม่วงลาเวนเดอร์กับทอง แสงเทียน] พวงมาลัย พินัยกรรม ลูกศร ผังทายาท แพะ หญิงยิ้ม (น้องม้วนกลาง)',
 [bg('u46','#ede9fe','#fef3c7','#a8a29e'), SCROLL(224,70,'พินัยกรรม','#6d28d9',60), '<g transform="translate(296 104)"><circle r="12" fill="none" stroke="#f59e0b" stroke-width="5" stroke-dasharray="4 3"/></g>', GOAT(330,146,.3),
  STEPCARD(10,84,'1','ผู้รับตายก่อน','ข้อนั้นตกไป (ม.1698)','#6d28d9',ICON('clock','#6d28d9')), ARROW(70,102,'#6d28d9'),
  STEPCARD(80,84,'2','ทรัพย์ส่วนนั้น','ทายาทโดยธรรม (ม.1699)','#ca8a04',ICON('coin','#ca8a04')),
  NOTEBAR(10,128,'เขียนผู้รับสำรองไว้ในพินัยกรรม','#6d28d9',124,-2),
  FLOOR('#4c1d95',.05), DUST(7,806,'#fff',.45), vignette('u46')]+person('W',292,'#8b5cf6','#e8b88f','smile'))
open('/home/claude/work/s932.js','w').write(o)
