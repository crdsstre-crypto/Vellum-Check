import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('f29deposit','[ภาพประกอบนิทาน คืนในห้องนอน จอมือถือเพจรับฝากเงินดอกเบี้ย 3% ต่อเดือน กราฟพุ่ง ลูกโซ่ โทนกรมท่ากับเขียวมะนาว แสงจอ] มือถือ กราฟพุ่ง โซ่ เหรียญ ลูกจิ้งจอก หญิงดีใจ (น้องม้วนขวา)',
 [bg('z50','#172554','#ecfccb','#57534e'), CHAT(214,62,[('l','ฝากเงิน 3%/เดือน'),('l','ถอนได้ทุกเมื่อ')],66,52,'#4d7c0f'), '<g transform="translate(290 112)">'+''.join(f'<ellipse cx="{i*12}" cy="0" rx="7" ry="5" fill="none" stroke="#facc15" stroke-width="3"/>' for i in range(4))+'</g>', FOX(320,72,.22),
  LETTER(122,108,'ฝากเงินดอกเบี้ย 3%/เดือน',['ธุรกิจธนาคารไม่มีใบอนุญาต','2–10 ปี (ม.121)'],'#4d7c0f',134,-2,1,12),
  FLOOR('#000',.14), DUST(7,900,'#d9f99d',.35), vignette('z50')]+person('W',60,'#65a30d','#e8b88f','joy'))
o+=P('f29name','[ภาพประกอบนิทาน บ่ายหน้าห้องแถว ป้ายร้าน XX ไฟแนนซ์ เครดิต ถูกขีด ใบปลิวเงินกู้ โทนแดงอิฐกับครีม แสงบ่าย] ป้ายร้าน ใบปลิว แว่นขยาย ประตูม้วน ลูกโคอาล่า ชายภูมิใจ (น้องม้วนซ้าย)',
 [bg('z51','#fee2e2','#fefce8','#a8a29e'), SIGN(222,70,64,'XX ไฟแนนซ์ เครดิต','#b91c1c','#fff',7), '<path d="M220 70l66 18" stroke="#dc2626" stroke-width="3"/><g transform="translate(232 96)"><rect width="60" height="34" fill="#e5e7eb"/>'+''.join(f'<path d="M0 {4+i*6}h60" stroke="#9ca3af"/>' for i in range(5))+'</g>', KOALA(170,98,.24),
  LETTER(56,64,'ใช้ชื่อไฟแนนซ์/เครดิต',['ไม่ใช่สถาบันการเงิน ห้ามใช้','≤ 1 ปี + วันละ 1 พัน (ม.123)','เว้นแต่ได้รับอนุญาต (ม.12)'],'#b91c1c',138,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,901,'#fff',.4), vignette('z51')]+person('M',318,'#ef4444','#d8a882','proud',glasses=True))
o+=P('f29check','[ภาพประกอบนิทาน เย็นที่โต๊ะทำงาน แล็ปท็อปเปิดหน้ารายชื่อผู้ได้รับอนุญาต แว่นขยาย เครื่องหมายถูกผิด โทนฟ้าอ่อนกับส้ม แสงเย็น] แล็ปท็อป แว่นขยาย เครื่องหมายถูกผิด สมุดจด ลูกหมู หญิงขยิบตา (น้องม้วนกลาง)',
 [bg('z52','#e0f2fe','#ffedd5','#a8a29e'), '<g transform="translate(222 86)"><rect width="60" height="38" rx="3" fill="#1e293b"/><rect x="4" y="4" width="52" height="28" fill="#f0f9ff"/><path d="M10 14l4 4l8 -8M10 26l8 0" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M30 10l8 8M38 10l-8 8" stroke="#dc2626" stroke-width="2"/></g>', PIGLET(330,146,.3),
  STEPCARD(10,84,'1','รับฝาก+ปล่อยกู้','ต้องได้รับอนุญาต','#0369a1',ICON('mag','#0369a1')), ARROW(70,102,'#0369a1'),
  STEPCARD(80,84,'2','ชื่อธนาคาร/ไฟแนนซ์','ตรวจใบอนุญาต','#c2410c',ICON('shield','#c2410c')),
  NOTEBAR(10,128,'ตรวจรายชื่อกับ ธปท. ก่อนโอน','#0369a1',124,-2),
  FLOOR('#0c4a6e',.05), DUST(7,902,'#fff',.45), vignette('z52')]+person('W',292,'#0ea5e9','#e8b88f','wink'))
open('/home/claude/work/s964.js','w').write(o)
