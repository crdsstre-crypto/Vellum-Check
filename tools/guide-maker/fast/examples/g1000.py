import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
T='font-family="sans-serif" font-weight="900"'
o+=P('o36nonlife','[ภาพประกอบนิทาน เช้าโชว์รูมรถ ตัวแทนประกันชีวิตยื่นใบเสนอประกันรถ ป้ายประกันชีวิต รถเก๋งสีฟ้า ปฏิทิน โทนฟ้าครามกับชมพู แสงเช้า] รถเก๋ง ใบเสนอ ป้ายประกันชีวิต ลูกหมู ชายแว่นยิ้ม (น้องม้วนขวา)',
 [bg('g53','#dbeafe','#fce7f3','#94a3b8'), '<g transform="translate(222 98)"><path d="M6 16l10 -14h40l12 14h8v14h-78v-14z" fill="#60a5fa" stroke="#1d4ed8" stroke-width="2"/><circle cx="18" cy="30" r="7" fill="#334155"/><circle cx="62" cy="30" r="7" fill="#334155"/></g><g transform="translate(296 58)"><rect width="40" height="34" rx="2" fill="#fff" stroke="#be185d" stroke-width="2"/><text x="20" y="11" text-anchor="middle" font-size="5.5" fill="#be185d" '+T+'>ประกันชีวิต</text><text x="20" y="22" text-anchor="middle" font-size="5.5" fill="#1d4ed8" '+T+'>+ประกันรถ?</text><path d="M4 28h32" stroke="#dc2626" stroke-width="2"/></g>', PIGLET(214,152,.2),
  LETTER(122,132,'ประกันชีวิตขายประกันรถ',['ห้ามทำประกันวินาศภัย (ม.33)','ตรวจชื่อผู้รับประกัน'],'#1d4ed8',134,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,1008,'#fff',.4), vignette('g53')]+person('M',60,'#3b82f6','#d8a882','joy',glasses=True))
o+=P('o36cash','[ภาพประกอบนิทาน บ่ายร้านกาแฟ ตัวแทนนับธนบัตรเบี้ยประกัน ถุงของแถมโบว์ ใบเสร็จเขียนมือ โทนเหลืองนวลกับเขียวอ่อน แสงบ่าย] ธนบัตร ถุงของแถม ใบเสร็จเขียนมือ ลูกนาก หญิงง่วง (น้องม้วนซ้าย)',
 [bg('g54','#fef9c3','#dcfce7','#a8a29e'), '<g transform="translate(228 104)">'+''.join(f'<rect x="{i*4}" y="{-i*3}" width="34" height="16" rx="2" fill="#86efac" stroke="#15803d"/>' for i in range(3))+'</g><g transform="translate(280 94)"><path d="M0 10h30l-4 30h-22z" fill="#f9a8d4" stroke="#be185d" stroke-width="2"/><path d="M8 10q7 -14 14 0" stroke="#be185d" stroke-width="2" fill="none"/></g>', doc(320,98,'ใบรับเขียนมือ','#a16207',8,26,30), OTTER(192,152,.2),
  LETTER(56,64,'รับเงินสด แจกของแถม',['เงินสดเก็บที่สำนักงาน (ม.33)','ห้ามจ่ายตัวแทนเกินปกติ','จ่ายเข้าบัญชีบริษัท+ใบเสร็จ'],'#a16207',138,-2,1,12),
  FLOOR('#713f12',.05), DUST(7,1009,'#fff',.4), vignette('g54')]+person('W',318,'#eab308','#e8b88f','calm'))
o+=P('o36records','[ภาพประกอบนิทาน เย็นห้องเก็บเอกสารบริษัทประกัน ชั้นแฟ้มเรียงปี วงวัน 10 ปี โล่ ตู้เซฟ โทนเขียวทะเลกับม่วงอ่อน แสงเย็น] ชั้นแฟ้ม วงวัน 10 ปี โล่ ตู้เซฟ ลูกโคอาลา หญิงขยิบตา (น้องม้วนกลาง)',
 [bg('g55','#ccfbf1','#ede9fe','#a8a29e'), '<g transform="translate(228 84)"><rect width="62" height="50" fill="#e2e8f0" stroke="#0f766e" stroke-width="2"/>'+''.join(f'<rect x="{4+(i%6)*10}" y="{4+(i//6)*24}" width="8" height="20" fill="{c}"/>' for i,c in enumerate(['#5eead4','#a78bfa','#fde68a','#5eead4','#fca5a5','#a78bfa']*2))+'</g>', DAYRING(316,98,'10','ปี',.8,'#0f766e',12), KOALA(214,152,.18),
  STEPCARD(10,84,'1','อ้างข้อมูลหาย','ต้องเก็บ ≥ 10 ปี (ม.41)','#0f766e',ICON('clock','#0f766e')), ARROW(70,102,'#0f766e'),
  STEPCARD(80,84,'2','ทำหนังสือขอ','ไม่ได้ → ร้อง คปภ.','#7c3aed',ICON('pen','#7c3aed')),
  NOTEBAR(10,128,'นับจากลงรายการสุดท้าย/พ้นความรับผิด แล้วแต่ยาวกว่า','#0f766e',140,-2),
  FLOOR('#134e4a',.05), DUST(7,1010,'#fff',.45), vignette('g55')]+person('W',292,'#14b8a6','#e8b88f','joy'))
open('/home/claude/work/s1000.js','w').write(o)
