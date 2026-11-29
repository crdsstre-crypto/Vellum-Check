import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('b26expense','[ภาพประกอบนิทาน เช้าในคอนโดเล็ก แล็ปท็อปเปิดเว็บยื่นภาษี สลิปเงินเดือน กรรไกรตัดครึ่ง ป้ายเพดาน 100,000 โทนฟ้าน้ำแข็งกับเหลือง แสงเช้า] แล็ปท็อป สลิป กรรไกร ป้ายเพดาน ลูกเม่น หญิงคิด (น้องม้วนขวา)',
 [bg('v59','#e0f2fe','#fef9c3','#a8a29e'), '<g transform="translate(222 84)"><rect width="56" height="36" rx="3" fill="#1e293b"/><rect x="4" y="4" width="48" height="26" fill="#bae6fd"/><rect x="-6" y="36" width="68" height="5" rx="2" fill="#475569"/></g>', SIGN(290,68,44,'≤ 100,000','#0369a1','#fff',7), HEDGEHOG(330,148,.3),
  LETTER(122,132,'หักค่าใช้จ่ายเงินเดือน',['เหมา 50% ไม่เกิน 1 แสน (ม.42 ทวิ)'],'#0369a1',134,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(7,849,'#fff',.45), vignette('v59')]+person('W',60,'#0ea5e9','#e8b88f','think'))
o+=P('b26allow','[ภาพประกอบนิทาน บ่ายห้องนั่งเล่นครอบครัว รูปครอบครัวพ่อแม่ลูกสองคน ป้ายตัวเลขลดหย่อนลอยเหนือแต่ละคน โทนชมพูพีชกับเขียวมิ้นต์ แสงบ่าย] กรอบรูปครอบครัว ป้าย 60,000 30,000 โซฟา ลูกกระรอก ชายตกใจ (น้องม้วนซ้าย)',
 [bg('v60','#ffe4e6','#d1fae5','#a8a29e'), ''.join(f'<g transform="translate({220+i*28} {92+(i//2)*6})"><circle cx="10" cy="0" r="{8 if i<2 else 6}" fill="#e8b88f"/><rect x="{2 if i<2 else 4}" y="8" width="{16 if i<2 else 12}" height="{20 if i<2 else 14}" rx="5" fill="{c}"/><text x="10" y="-12" text-anchor="middle" font-size="6" fill="#be123c" font-family="sans-serif" font-weight="900">{t}</text></g>' for i,(c,t) in enumerate([('#3b82f6','60k'),('#f43f5e','60k'),('#22c55e','30k'),('#eab308','60k')])), SQUIRREL(170,140,.3),
  LETTER(56,64,'ลดหย่อนครอบครัว',['ตัวเอง/คู่สมรส 60,000','ลูกคนละ 30,000 (ม.47)','คนที่ 2 เกิด ≥ 2561 +30,000'],'#be123c',136,-2,1,12),
  FLOOR('#881337',.05), DUST(7,850,'#fff',.4), vignette('v60')]+person('M',318,'#f43f5e','#d8a882','shock',glasses=True))
o+=P('b26rate','[ภาพประกอบนิทาน เย็นที่ธนาคาร สมุดเงินฝาก ป้ายดอกเบี้ย 15% แยก เครื่องคิดเลข ตารางอัตราภาษีขั้นบันได โทนเขียวมะนาวกับม่วงอ่อน แสงเย็น] สมุดเงินฝาก ป้าย 15% เครื่องคิดเลข ขั้นบันได ลูกแรคคูน หญิงอยากรู้ (น้องม้วนกลาง)',
 [bg('v61','#ecfccb','#ede9fe','#a8a29e'), '<g transform="translate(220 120)">'+''.join(f'<rect x="{i*16}" y="{-i*10}" width="16" height="{10+i*10}" fill="#a3e635" stroke="#4d7c0f"/>' for i in range(4))+'</g>', SIGN(292,72,34,'15%','#4d7c0f','#fff',10), RACCOON(330,146,.28),
  STEPCARD(10,84,'1','เงินได้สุทธิ','× อัตราท้ายหมวด','#4d7c0f',ICON('coin','#4d7c0f')), ARROW(70,102,'#4d7c0f'),
  STEPCARD(80,84,'2','ดอกเบี้ยเงินฝาก','เลือกแยก 15%','#7c3aed',ICON('pen','#7c3aed')),
  NOTEBAR(10,128,'เช็กอัตราล่าสุดกับกรมสรรพากรก่อนยื่น','#4d7c0f',138,-2),
  FLOOR('#365314',.05), DUST(7,851,'#fff',.45), vignette('v61')]+person('W',292,'#84cc16','#e8b88f','curious'))
open('/home/claude/work/s947.js','w').write(o)
