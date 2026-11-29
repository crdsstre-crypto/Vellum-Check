import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('f23seal','[ภาพประกอบนิทาน คืนในห้องเช่า จอมือถือเพจรับทำตรายางราชการ ตรายางวางเรียง โทนกรมท่ากับเขียวมะนาว แสงจอ] จอเพจ ตรายาง กล่องพัสดุ โคมไฟ นกฮูก ชายโล่งใจ (น้องม้วนขวา)',
 [bg('u50','#1e3a8a','#ecfccb','#57534e'), CHAT(220,64,[('l','รับทำตราเขต เหมือนจริง'),('l','ส่งไว 1 วัน')],62,60,'#4d7c0f'), seal(300,126,'#1d4ed8','เขต'), OWL(214,140,.34),
  LETTER(122,106,'ร้านรับทำตรารัฐ',['ทำปลอม 1–7 ปี (ม.251)','ตราแผ่นดิน 5–20 ปี (ม.250)'],'#4d7c0f',130,-2,1,12),
  FLOOR('#000',.14), DUST(7,810,'#d9f99d',.4), vignette('u50')]+person('M',60,'#65a30d','#d8a882','relief'))
o+=P('f23use','[ภาพประกอบนิทาน บ่ายร้านถ่ายเอกสาร สำเนาบัตรประชาชนประทับตราปลอม แฟ้มสมัครงาน โทนชมพูบานเย็นกับเทา แสงบ่าย] สำเนาเอกสาร ตราปลอม เครื่องถ่ายเอกสาร แฟ้ม จิ้งจอก หญิงจดจ่อ (น้องม้วนซ้าย)',
 [bg('u51','#fce7f3','#e5e7eb','#a8a29e'), copier(244,146), doc(214,70,'สำเนา','#be185d',-6,40,48), seal(296,96,'#be185d','ปลอม'), FOX(170,140,.32),
  LETTER(56,64,'ซื้อมาประทับเอง',['ใช้ตราปลอม → โทษเท่าคนทำ (ม.252)','เอกสารอาจปลอมอีกฐาน'],'#be185d',136,-2,1,12),
  FLOOR('#831843',.05), DUST(7,811,'#fff',.4), vignette('u51')]+person('W',318,'#ec4899','#e8b88f','focus'))
o+=P('f23real','[ภาพประกอบนิทาน เย็นที่โต๊ะทำงานว่าง กล่องของลาออก ตรายางจริงของสำนักงานโผล่ในกล่อง โทนฟ้าครามกับเหลือง แสงเย็น] กล่องลาออก ตรายางจริง ป้ายคืน ต้นไม้ ลูกหมู หญิงตกใจ (น้องม้วนกลาง)',
 [bg('u52','#e0f2fe','#fef9c3','#a8a29e'), box(220,108,44,30,'#fde68a','#a16207'), seal(242,104,'#0369a1','จริง'), SIGN(292,72,40,'คืนตรา','#0369a1','#fff',8), PIGLET(330,142,.36),
  STEPCARD(10,84,'1','ตราจริงใช้มิชอบ','2/3 ของโทษ (ม.253)','#0369a1',ICON('shield','#0369a1')), ARROW(70,102,'#0369a1'),
  STEPCARD(80,84,'2','ตราปลอม','ใช้ก็โทษเต็ม (ม.252)','#dc2626',ICON('mag','#dc2626')),
  NOTEBAR(10,128,'ลาออกแล้ว คืนตรายางทุกอัน','#0369a1',124,-2),
  FLOOR('#0c4a6e',.05), DUST(7,812,'#fff',.45), vignette('u52')]+person('W',292,'#0ea5e9','#e8b88f','shock'))
open('/home/claude/work/s934.js','w').write(o)
