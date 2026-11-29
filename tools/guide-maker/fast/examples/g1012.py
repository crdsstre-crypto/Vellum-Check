import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
T='font-family="sans-serif" font-weight="900"'
o+=P('b39fix','[ภาพประกอบนิทาน เช้าหน้าตึกบริษัทประกัน ประกาศคำสั่งนายทะเบียนให้แก้ไขฐานะ กราฟทุนเติมขึ้น โล่ โทนฟ้าครามกับส้มพีช แสงเช้า] ตึก ประกาศคำสั่ง กราฟทุน โล่ ลูกแรคคูน ชายแว่นง่วง (น้องม้วนขวา)',
 [bg('j44','#dbeafe','#ffedd5','#94a3b8'), '<g transform="translate(232 54)"><rect width="56" height="70" fill="#e2e8f0" stroke="#1d4ed8" stroke-width="2"/>'+''.join(f'<rect x="{6+(i%3)*16}" y="{8+(i//3)*14}" width="10" height="9" fill="#eff6ff"/>' for i in range(12))+'</g><g transform="translate(298 76)"><rect width="40" height="28" rx="2" fill="#fff" stroke="#c2410c" stroke-width="2"/><text x="20" y="11" text-anchor="middle" font-size="5.5" fill="#c2410c" '+T+'>สั่งแก้ไขฐานะ</text><text x="20" y="22" text-anchor="middle" font-size="5.5" fill="#1d4ed8" '+T+'>+เพิ่มทุน</text></g>', RACCOON(214,152,.18),
  LETTER(122,132,'นายทะเบียนสั่งแก้ไข',['ฐานะเสี่ยง → สั่งแก้/เพิ่มทุน (ม.53)','ไม่ทำ → คำสั่ง = มติผู้ถือหุ้น'],'#1d4ed8',134,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,1044,'#fff',.4), vignette('j44')]+person('M',60,'#3b82f6','#d8a882','calm',glasses=True))
o+=P('b39remove','[ภาพประกอบนิทาน บ่ายห้องผู้บริหาร เก้าอี้ผู้บริหารว่าง ป้ายชื่อถูกถอด ปฏิทินวง 1 เดือน ป้ายชื่อใหม่ โทนม่วงพาสเทลกับเขียวอ่อน แสงบ่าย] เก้าอี้ว่าง ป้ายชื่อ ปฏิทิน ลูกแพะ หญิงขยิบตา (น้องม้วนซ้าย)',
 [bg('j45','#ede9fe','#dcfce7','#a8a29e'), '<g transform="translate(236 92)"><rect x="6" width="34" height="30" rx="4" fill="#7c3aed"/><rect y="28" width="46" height="10" rx="3" fill="#6d28d9"/><path d="M8 38v12M38 38v12" stroke="#4c1d95" stroke-width="3"/></g><g transform="translate(290 100)"><rect width="32" height="10" rx="2" fill="#fff" stroke="#94a3b8" stroke-dasharray="3 2"/><path d="M2 -6l28 22" stroke="#dc2626" stroke-width="2"/></g>', DAYRING(318,72,'1','เดือน',.3,'#6d28d9',11), GOAT(194,152,.17),
  LETTER(56,64,'ผู้บริหารถูกถอดถอน',['สั่งถอดถอนผู้เป็นต้นเหตุ (ม.54)','ตั้งคนใหม่ใน 1 เดือน','ไม่ทำ → นายทะเบียนตั้งเอง ≤ 3 ปี'],'#6d28d9',138,-2,1,12),
  FLOOR('#4c1d95',.05), DUST(7,1045,'#fff',.4), vignette('j45')]+person('W',318,'#8b5cf6','#e8b88f','joy'))
o+=P('b39meaning','[ภาพประกอบนิทาน เย็นในบ้าน ผู้ถือกรมธรรม์อ่านประกาศทางการบนแท็บเล็ต แฟ้มกรมธรรม์ ร่ม เงินออมในกระปุก โทนเหลืองนวลกับฟ้าอ่อน แสงเย็น] แท็บเล็ต แฟ้ม ร่ม กระปุก ลูกเป็ดน้อย หญิงยิ้มมั่นใจ (น้องม้วนกลาง)',
 [bg('j46','#fef9c3','#e0f2fe','#a8a29e'), '<g transform="translate(232 86)"><rect width="48" height="36" rx="4" fill="#0f172a"/><rect x="3" y="3" width="42" height="30" fill="#f8fafc"/><text x="24" y="16" text-anchor="middle" font-size="5.5" fill="#a16207" '+T+'>ประกาศทางการ</text><path d="M8 22h32M8 27h24" stroke="#cbd5e1" stroke-width="2"/></g>', PIGGY(306,116,.4), DUCKLING(342,154,.22),
  STEPCARD(10,84,'1','ติดตามประกาศ','ไม่ใช่ข่าวลือ','#a16207',ICON('mag','#a16207')), ARROW(70,102,'#a16207'),
  STEPCARD(80,84,'2','เก็บเอกสาร','อย่าหยุดส่งเบี้ยเอง','#0369a1',ICON('shield','#0369a1')),
  NOTEBAR(10,128,'คำสั่งแก้ไข/ถอดถอน มุ่งกันความเสียหายผู้เอาประกัน','#a16207',140,-2),
  FLOOR('#713f12',.05), DUST(7,1046,'#fff',.45), vignette('j46')]+person('W',292,'#eab308','#e8b88f','joy'))
open('/home/claude/work/s1012.js','w').write(o)
