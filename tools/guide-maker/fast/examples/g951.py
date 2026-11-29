import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('w27travel','[ภาพประกอบนิทาน เช้าที่ปั๊มน้ำมันต่างจังหวัด รถตู้บริษัท กล่องเครื่องมือช่าง ใบเสร็จค่าน้ำมันค่าที่พัก โทนเหลืองมัสตาร์ดกับฟ้า แสงเช้า] รถตู้ กล่องเครื่องมือ ใบเสร็จ หัวจ่ายน้ำมัน ลูกวัว ชายโล่งใจ (น้องม้วนขวา)',
 [bg('x41','#fef3c7','#dbeafe','#a8a29e'), '<g transform="translate(270 76)"><rect width="66" height="36" rx="8" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/><rect x="40" y="6" width="20" height="12" rx="2" fill="#bae6fd"/><circle cx="14" cy="38" r="7" fill="#1e293b"/><circle cx="52" cy="38" r="7" fill="#1e293b"/></g><g transform="translate(222 96)"><path d="M0 0h26v40l-4 -3l-4 3l-4 -3l-4 3l-4 -3l-6 3z" fill="#fff" stroke="#ca8a04" stroke-width="2"/></g>', CALF(214,150,.26),
  LETTER(122,132,'เบี้ยเลี้ยงไปต่างจังหวัด',['ใช้เพื่องานจริง → ยกเว้น (ม.42(1))'],'#ca8a04',134,-2,1,12),
  FLOOR('#713f12',.05), DUST(7,861,'#fff',.45), vignette('x41')]+person('M',60,'#eab308','#d8a882','relief',glasses=True))
o+=P('w27sso','[ภาพประกอบนิทาน บ่ายที่สำนักงานประกันสังคม บัตรผู้ประกันตน ร่มคุ้มครอง ซองเงินทดแทน โทนเขียวมิ้นต์กับครีม แสงบ่าย] บัตรประกันสังคม ร่ม ซองเงิน คิวบัตร ลูกเพนกวิน หญิงมีหวัง (น้องม้วนซ้าย)',
 [bg('x42','#d1fae5','#fefce8','#a8a29e'), '<g transform="translate(260 66)"><path d="M-30 20a30 20 0 0 1 60 0z" fill="#34d399"/><path d="M0 20v30a5 5 0 0 1 -10 0" stroke="#047857" stroke-width="2.4" fill="none"/></g>', '<g transform="translate(222 106)"><rect width="44" height="28" rx="4" fill="#fff" stroke="#047857" stroke-width="2"/><circle cx="12" cy="14" r="6" fill="#a7f3d0"/><path d="M22 10h16M22 18h12" stroke="#a7f3d0" stroke-width="3"/></g>', PENGUIN(170,142,.3),
  LETTER(56,64,'เงินจากประกันสังคม',['ประโยชน์ทดแทน → ยกเว้น','ม.42(25)','ค่าชดเชยนายจ้างคนละเรื่อง'],'#047857',134,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,862,'#fff',.4), vignette('x42')]+person('W',318,'#10b981','#e8b88f','hopeful'))
o+=P('w27injury','[ภาพประกอบนิทาน เย็นในห้องพักฟื้น แขนใส่เฝือก กรมธรรม์ประกันอุบัติเหตุ ซองค่าสินไหม โทนชมพูพีชกับฟ้าน้ำทะเล แสงเย็น] เฝือก กรมธรรม์ ซองเงิน แจกันดอกไม้ ลูกแกะ ชายหัวเราะ (น้องม้วนกลาง)',
 [bg('x43','#ffe4e6','#cffafe','#a8a29e'), doc(222,76,'กรมธรรม์','#0e7490',-4,40,46), '<g transform="translate(286 104)"><rect width="36" height="22" rx="2" fill="#fde68a" stroke="#a16207" stroke-width="2"/><text x="18" y="15" text-anchor="middle" font-size="10" fill="#a16207" font-family="sans-serif" font-weight="900">฿</text></g>', LAMB(330,148,.28),
  STEPCARD(10,84,'1','ค่าสินไหม/ประกันภัย','ยกเว้น (42(13))','#0e7490',ICON('shield','#0e7490')), ARROW(70,102,'#0e7490'),
  STEPCARD(80,84,'2','บำเหน็จตกทอด','ยกเว้น (42(12))','#be123c',ICON('coin','#be123c')),
  NOTEBAR(10,128,'เก็บใบเสร็จ รายงานเดินทาง ไว้ตอบสรรพากร','#0e7490',140,-2),
  FLOOR('#164e63',.05), DUST(7,863,'#fff',.45), vignette('x43')]+person('M',292,'#06b6d4','#c99a74','laugh'))
open('/home/claude/work/s951.js','w').write(o)
