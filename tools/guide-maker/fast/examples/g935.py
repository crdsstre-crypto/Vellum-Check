import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o23mad','[ภาพประกอบนิทาน เช้าในห้องพักโรงพยาบาล ใบรับรองแพทย์ ตาชั่ง พินัยกรรมบนโต๊ะข้างเตียง โทนเขียวพาสเทลกับขาวนวล แสงเช้า] ใบแพทย์ ตาชั่ง พินัยกรรม แจกันดอกไม้ ลูกแกะ หญิงจดจ่อ (น้องม้วนขวา)',
 [bg('u53','#dcfce7','#fefce8','#a8a29e'), doc(222,76,'ใบแพทย์','#15803d',-4,42,50), JSCALE(300,84,0,'#15803d','',''), LAMB(330,146,.3),
  LETTER(122,130,'ทำตอนสติไม่ดี',['ไร้ความสามารถ → โมฆะ (ม.1704)'],'#15803d',130,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,813,'#fff',.45), vignette('u53')]+person('W',60,'#22c55e','#e8b88f','focus'))
o+=P('o23threat','[ภาพประกอบนิทาน บ่ายในบ้านทาวน์เฮาส์ ฟองแชทข่มขู่ กุญแจรถถูกยึด พินัยกรรมถูกยื่นให้เซ็น โทนแดงส้มกับเทาฟ้า แสงบ่ายหม่น] ฟองแชท กุญแจรถ ปากกา พินัยกรรม กบ ชายตกใจ (น้องม้วนซ้าย)',
 [bg('u54','#ffedd5','#e2e8f0','#a8a29e'), CHAT(214,64,[('l','ไม่เซ็น ไม่พาไปหาหมอ'),('l','ลูกชายยายตายแล้ว')],70,56,'#c2410c'), doc(296,110,'พินัยกรรม','#c2410c',6,40,40), FROG(170,146,.34),
  LETTER(56,64,'ถูกขู่ ถูกหลอก',['ข่มขู่ → ขอศาลเพิกถอน (ม.1708)','กลฉ้อฉลถึงขนาด (ม.1709)','รู้แล้วไม่ถอนใน 1 ปี → มีผล'],'#c2410c',140,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,814,'#fff',.4), vignette('u54')]+person('M',318,'#f97316','#d8a882','shock',glasses=True))
o+=P('o23cond','[ภาพประกอบนิทาน เย็นในห้องสมุดบ้าน หมวกรับปริญญา พินัยกรรมม้วน ลูกศรเงื่อนไข โทนน้ำเงินม่วงกับทอง แสงโคมอ่าน] หมวกรับปริญญา พินัยกรรม ลูกศร ชั้นหนังสือ ลูกนาก ชายครุ่นคิด (น้องม้วนกลาง)',
 [bg('u55','#e0e7ff','#fef3c7','#a8a29e'), SCROLL(222,70,'เงื่อนไข','#4338ca',60), '<g transform="translate(300 100)"><path d="M-18 0l18 -8l18 8l-18 8z" fill="#1e1b4b"/><rect x="-8" y="2" width="16" height="8" fill="#1e1b4b"/><path d="M14 2v12" stroke="#f59e0b" stroke-width="2"/></g>', OTTER(330,144,.3),
  STEPCARD(10,84,'1','ให้ขายต่อคนอื่น','เงื่อนไขไม่มีเลย','#4338ca',ICON('pen','#4338ca')), ARROW(70,102,'#4338ca'),
  STEPCARD(80,84,'2','เงื่อนไขสำเร็จ','ดูจังหวะ ม.1674','#ca8a04',ICON('clock','#ca8a04')),
  NOTEBAR(10,128,'ผู้รับไม่แน่นอน → ข้อนั้นโมฆะ (ม.1706)','#4338ca',136,-2),
  FLOOR('#312e81',.05), DUST(7,815,'#fff',.45), vignette('u55')]+person('M',292,'#6366f1','#c99a74','think'))
open('/home/claude/work/s935.js','w').write(o)
