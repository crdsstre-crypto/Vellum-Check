import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('b32health','[ภาพประกอบนิทาน เช้าหน้า รพ.สต. ป้ายกากบาทเขียว เข็มฉีดยา บัตรประชาชน กระเป๋ายา โทนเขียวมิ้นต์กับขาว แสงเช้า] รพ.สต. เข็มฉีดยา บัตรประชาชน ลูกแพะ ชายแว่นตื่นตัว (น้องม้วนขวา)',
 [bg('c44','#d1fae5','#f0fdfa','#94a3b8'), '<g transform="translate(240 56)"><rect width="76" height="54" rx="3" fill="#fff" stroke="#0f766e" stroke-width="2"/><path d="M-4 0l42 -16l42 16z" fill="#14b8a6"/><rect x="30" y="12" width="16" height="16" fill="#fff"/><path d="M38 14v12M32 20h12" stroke="#16a34a" stroke-width="4"/><rect x="28" y="34" width="20" height="20" fill="#99f6e4"/></g><g transform="translate(212 112) rotate(-30)"><rect width="22" height="6" rx="2" fill="#e0f2fe" stroke="#0369a1"/><path d="M22 3h8" stroke="#0369a1" stroke-width="1.4"/></g>', GOAT(334,148,.2),
  LETTER(122,132,'ไม่มีเงินค่ารักษา',['ผู้ยากไร้ไม่เสียค่าใช้จ่าย (ม.47)','โรคติดต่ออันตราย ฟรี'],'#0f766e',134,-2,1,12),
  FLOOR('#134e4a',.05), DUST(7,939,'#fff',.4), vignette('c44')]+person('M',60,'#14b8a6','#d8a882','alert',glasses=True))
o+=P('b32mother','[ภาพประกอบนิทาน บ่ายในบ้านไม้ เปลเด็ก สมุดฝากครรภ์สีชมพู ถุงของขวัญ ดอกไม้ โทนพีชกับลาเวนเดอร์ แสงบ่ายนุ่ม] เปลเด็ก สมุดฝากครรภ์ ถุงของขวัญ ลูกกระต่าย หญิงครุ่นคิด (น้องม้วนซ้าย)',
 [bg('c45','#ffedd5','#ede9fe','#a8a29e'), '<g transform="translate(244 92)"><path d="M0 0q34 30 68 0" fill="#fbcfe8" stroke="#be185d" stroke-width="2"/><path d="M4 4l-6 28M64 4l6 28" stroke="#9d174d" stroke-width="2.4"/><path d="M-10 32q44 10 88 0" fill="none" stroke="#9d174d" stroke-width="2.4"/></g>', doc(224,52,'สมุดฝากครรภ์','#db2777',-4,40,40), RABBIT(176,148,.22),
  LETTER(56,64,'ตั้งครรภ์ 7 เดือน ตกงาน',['สิทธิมารดาก่อนหลังคลอด (ม.48)','ดูประกันสังคม/สวัสดิการ','เตรียมสมุดฝากครรภ์'],'#be185d',138,-2,1,12),
  FLOOR('#831843',.05), DUST(7,940,'#fff',.4), vignette('c45')]+person('W',318,'#f472b6','#e8b88f','hmm'))
o+=P('b32elder','[ภาพประกอบนิทาน เย็นหน้าที่ทำการ อบต. ไม้เท้า แว่นตา สมุดบัญชี ปฏิทิน 60+ โทนส้มอิฐกับครีม แสงเย็น] อบต. ไม้เท้า สมุดบัญชี วงวัน 60+ ลูกเต่า หญิงโล่งใจ (น้องม้วนกลาง)',
 [bg('c46','#fde4cf','#fef9c3','#a8a29e'), '<g transform="translate(232 56)"><rect width="56" height="48" fill="#fff7ed" stroke="#c2410c" stroke-width="2"/><path d="M-4 0l32 -14l32 14z" fill="#ea580c"/><text x="28" y="26" text-anchor="middle" font-size="9" fill="#c2410c" font-family="sans-serif" font-weight="900">อบต.</text></g><path d="M300 92q0 -8 8 -8v52" stroke="#78350f" stroke-width="3" fill="none"/>', DAYRING(324,66,'60+','ปี',.6,'#c2410c',12), TURTLE(334,150,.2),
  STEPCARD(10,84,'1','อายุ 60+ รายได้ไม่พอ','ช่วยเหลือเหมาะสม (ม.48)','#c2410c',ICON('pen','#c2410c')), ARROW(70,102,'#c2410c'),
  STEPCARD(80,84,'2','ลงทะเบียน','อบต./เขต','#0f766e',ICON('shield','#0f766e')),
  NOTEBAR(10,128,'ใครอ้างช่วยลงทะเบียนแล้วขอเงิน = ระวัง','#c2410c',140,-2),
  FLOOR('#7c2d12',.05), DUST(7,941,'#fff',.45), vignette('c46')]+person('W',292,'#f97316','#e8b88f','relief'))
open('/home/claude/work/s977.js','w').write(o)
