import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('w28elder','[ภาพประกอบนิทาน เช้าในห้องนอนผู้สูงอายุ เตียงผู้ป่วย กล่องยา แก้วน้ำว่าง ประตูเปิดค้าง โทนฟ้าอ่อนกับครีม แสงเช้า] เตียงผู้ป่วย กล่องยา แก้วน้ำว่าง ประตูเปิด ลูกกระต่าย หญิงอยากรู้ (น้องม้วนขวา)',
 [bg('y41','#e0f2fe','#fefce8','#a8a29e'), '<g transform="translate(222 100)"><rect width="70" height="18" rx="4" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/><rect y="-14" width="10" height="32" rx="2" fill="#0369a1"/><rect x="60" y="-6" width="10" height="24" rx="2" fill="#0369a1"/></g><g transform="translate(300 62)"><rect width="30" height="60" fill="#d6d3d1" stroke="#78716c"/><path d="M30 0l14 6v60l-14 -6z" fill="#a8a29e"/></g>', box(226,70,24,16,'#fecaca','#b91c1c'), RABBIT(214,150,.26),
  LETTER(122,132,'ผู้ดูแลเดินออกทิ้งผู้ป่วย',['ทอดทิ้งจนน่าเกิดอันตราย ≤ 3 ปี (ม.307)'],'#0369a1',140,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(7,876,'#fff',.45), vignette('y41')]+person('W',60,'#0ea5e9','#e8b88f','curious'))
o+=P('w28child','[ภาพประกอบนิทาน บ่ายในห้างสรรพสินค้า เด็กเล็กยืนข้างลูกโป่ง ป้ายจุดรับเด็กหลง ประกาศเสียงตามสาย โทนชมพูอ่อนกับเหลือง แสงห้าง] ลูกโป่ง ป้ายเด็กหลง ลำโพง รถเข็น ลูกเป็ด ชายครุ่นคิด (น้องม้วนซ้าย)',
 [bg('y42','#fce7f3','#fef9c3','#a8a29e'), '<g transform="translate(244 84)"><circle cx="10" cy="0" r="8" fill="#e8b88f"/><rect x="2" y="8" width="16" height="22" rx="6" fill="#f472b6"/><path d="M18 10l14 -26" stroke="#94a3b8"/><ellipse cx="34" cy="-30" rx="10" ry="12" fill="#fb7185"/></g>', SIGN(286,72,44,'จุดเด็กหลง','#be185d','#fff',7), DUCK(170,144,.28),
  LETTER(56,64,'พี่เลี้ยงทิ้งเด็กในห้าง',['เด็กไม่เกิน 9 ปี ≤ 3 ปี (ม.306)','เด็กป่วยพึ่งตนเองไม่ได้ → ม.307','ตกลงวิธีลาออกล่วงหน้า'],'#be185d',140,-2,1,12),
  FLOOR('#831843',.05), DUST(7,877,'#fff',.4), vignette('y42')]+person('M',318,'#ec4899','#d8a882','think',glasses=True))
o+=P('w28result','[ภาพประกอบนิทาน เย็นหน้าห้องฉุกเฉินโรงพยาบาล รถพยาบาล ป้ายฉุกเฉิน แฟ้มคดี โทนแดงอิฐกับเทาฟ้า แสงไฟฉุกเฉิน] รถพยาบาล ป้ายฉุกเฉิน แฟ้มคดี นาฬิกา ลูกนกฮูก หญิงจริงจัง (น้องม้วนกลาง)',
 [bg('y43','#fee2e2','#e2e8f0','#a8a29e'), '<g transform="translate(222 94)"><rect width="70" height="32" rx="6" fill="#fff" stroke="#b91c1c" stroke-width="2"/><rect x="28" y="8" width="14" height="4" fill="#dc2626"/><rect x="33" y="3" width="4" height="14" fill="#dc2626"/><circle cx="14" cy="34" r="6" fill="#1e293b"/><circle cx="56" cy="34" r="6" fill="#1e293b"/></g>', SIGN(296,68,40,'ฉุกเฉิน','#b91c1c','#fff',8), OWL(330,146,.26),
  STEPCARD(10,84,'1','ตาย/สาหัส','โทนหนักขึ้น (ม.308)','#b91c1c',ICON('shield','#b91c1c')), ARROW(70,102,'#b91c1c'),
  STEPCARD(80,84,'2','ค่าจ้างค้าง','ช่องทางแรงงาน','#0369a1',ICON('pen','#0369a1')),
  NOTEBAR(10,128,'ส่งมอบการดูแลก่อนออกจากงานเสมอ','#b91c1c',130,-2),
  FLOOR('#7f1d1d',.05), DUST(7,878,'#fff',.45), vignette('y43')]+person('W',292,'#ef4444','#e8b88f','firm'))
open('/home/claude/work/s956.js','w').write(o)
