import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('w25board','[ภาพประกอบนิทาน เช้าในห้องประชุมกระทรวง โต๊ะยาวสามสีแบ่งฝ่าย รัฐ นายจ้าง ลูกจ้าง กองเหรียญ กราฟค่าแรง โทนฟ้าครามกับเหลืองทอง แสงเช้า] โต๊ะสามฝ่าย ป้าย 4-5-5 กองเหรียญ กราฟ ลูกม้าลาย ชายตื่นตัว (น้องม้วนขวา)',
 [bg('v41','#dbeafe','#fef3c7','#a8a29e'), ''.join(f'<g transform="translate({214+i*40} 84)"><rect width="34" height="14" rx="3" fill="{c}"/><text x="17" y="10" text-anchor="middle" font-size="7" fill="#fff" font-family="sans-serif" font-weight="900">{t}</text></g>' for i,(c,t) in enumerate([('#64748b','รัฐ 4'),('#f59e0b','นจ. 5'),('#16a34a','ลจ. 5')])), coins(240,128,4), BEAVER(330,146,.3),
  LETTER(122,128,'ค่าแรงขั้นต่ำใครกำหนด',['คณะกรรมการค่าจ้างสามฝ่าย (ม.78)'],'#1d4ed8',132,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,831,'#fff',.45), vignette('v41')]+person('M',60,'#3b82f6','#d8a882','alert',glasses=True))
o+=P('w25vote','[ภาพประกอบนิทาน บ่ายห้องประชุม กระดานนับคะแนน 2 ใน 3 มือยกโหวต ตาชั่ง โทนเขียวมิ้นต์กับส้มอ่อน แสงบ่าย] กระดานคะแนน มือโหวต ตาชั่ง นาฬิกา ลูกเพนกวิน หญิงสงบ (น้องม้วนซ้าย)',
 [bg('v42','#d1fae5','#ffedd5','#a8a29e'), '<g transform="translate(222 70)"><rect width="70" height="44" rx="4" fill="#fff" stroke="#047857" stroke-width="2"/><text x="35" y="28" text-anchor="middle" font-size="16" fill="#047857" font-family="sans-serif" font-weight="900">2/3</text></g>', JSCALE(300,108,0,'#047857','',''), PENGUIN(170,142,.32),
  LETTER(56,64,'โหวตกี่เสียงถึงผ่าน',['ค่าแรง: มา ≥ 2/3 มติ ≥ 2/3','ฝ่ายละ ≥ 2 คน (ม.82)','ไม่ครบ → นัดใหม่ใน 15 วัน'],'#047857',134,-2,1,12),
  FLOOR('#064e3b',.05), DUST(7,832,'#fff',.4), vignette('v42')]+person('W',318,'#10b981','#e8b88f','calm'))
o+=P('w25welfare','[ภาพประกอบนิทาน เย็นในโรงงานเชื่อมเหล็ก ช่างเชื่อมกับใบรับรองฝีมือ หน้ากากเชื่อม กราฟค่าจ้างพุ่ง โทนส้มประกายไฟกับน้ำเงินเข้ม แสงประกายไฟ] ใบรับรองฝีมือ หน้ากากเชื่อม กราฟ ประกายไฟ ลูกจิ้งจอก ชายตกใจ (น้องม้วนกลาง)',
 [bg('v43','#ffedd5','#e0e7ff','#a8a29e'), doc(222,76,'ใบรับรองฝีมือ','#c2410c',-4,50,46), '<g transform="translate(296 96)"><path d="M0 30l12 -14l10 6l16 -22" stroke="#c2410c" stroke-width="3" fill="none"/><path d="M34 0l6 0l0 6" stroke="#c2410c" stroke-width="3" fill="none"/></g>', FOX(330,146,.3),
  STEPCARD(10,84,'1','ค่าจ้างตามฝีมือ','คณะกรรมการกำหนด','#c2410c',ICON('coin','#c2410c')), ARROW(70,102,'#c2410c'),
  STEPCARD(80,84,'2','สวัสดิการ','กรรมการสามฝ่าย (ม.92)','#4338ca',ICON('shield','#4338ca')),
  NOTEBAR(10,128,'ดูประกาศอัตราของสาขาอาชีพตัวเอง','#c2410c',134,-2),
  FLOOR('#7c2d12',.05), DUST(7,833,'#fde68a',.45), vignette('v43')]+person('M',292,'#f97316','#c99a74','shock'))
open('/home/claude/work/s941.js','w').write(o)
