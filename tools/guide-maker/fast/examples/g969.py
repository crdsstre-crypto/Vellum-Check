import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('f30chat','[ภาพประกอบนิทาน คืนที่ด่านริมถนน กรวยจราจร ไฟฉาย มือถือหน้าจอล็อก ฟองแชทมีแม่กุญแจ โทนน้ำเงินเข้มกับส้ม แสงไฟฉาย] กรวยจราจร ไฟฉาย มือถือล็อก ฟองแชท ลูกหมู หญิงหัวเราะ (น้องม้วนขวา)',
 [bg('a50','#172554','#ffedd5','#57534e'), '<g transform="translate(300 110)"><path d="M10 0l12 30h-24z" fill="#f97316"/><rect x="2" y="12" width="16" height="4" fill="#fff"/></g><g transform="translate(234 62)"><rect width="38" height="64" rx="6" fill="#0f172a" stroke="#64748b" stroke-width="2"/><rect x="4" y="8" width="30" height="40" fill="#1e3a8a"/><rect x="12" y="22" width="14" height="12" rx="2" fill="#fde68a"/><path d="M15 22v-4a4 4 0 0 1 8 0v4" stroke="#fde68a" stroke-width="2" fill="none"/></g>', PIGLET(214,150,.26),
  LETTER(122,108,'ขอให้ปลดล็อกดูแชท',['ต้องมีหมาย/เหตุตามกฎหมาย','ม.36'],'#ea580c',128,-2,1,12),
  FLOOR('#000',.14), DUST(7,915,'#fed7aa',.35), vignette('a50')]+person('W',60,'#f97316','#e8b88f','laugh'))
o+=P('f30body','[ภาพประกอบนิทาน บ่ายที่จุดตรวจ กระเป๋าเป้วางบนโต๊ะ ป้ายค้นตัว โล่สิทธิ ใบบันทึก โทนเทาฟ้ากับชมพู แสงบ่าย] กระเป๋า ป้ายค้นตัว โล่ ใบบันทึก ลูกแพะ ชายอยากรู้ (น้องม้วนซ้าย)',
 [bg('a51','#e2e8f0','#fce7f3','#a8a29e'), '<g transform="translate(222 100)"><rect width="74" height="18" rx="3" fill="#64748b"/><rect x="20" y="-24" width="30" height="28" rx="8" fill="#a78bfa"/></g><g transform="translate(296 66)"><path d="M18 0l18 7v14c0 12 -9 20 -18 23c-9 -3 -18 -11 -18 -23v-14z" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/></g>', GOAT(170,148,.22),
  LETTER(56,64,'ขอค้นกระเป๋า/ตัว',['ค้นตัวต้องมีเหตุตามกฎหมาย','จับ/ขังต้องมีหมายหรือเหตุ','ทรมานห้ามเด็ดขาด (ม.28)'],'#475569',138,-2,1,12),
  FLOOR('#334155',.08), DUST(7,916,'#fff',.4), vignette('a51')]+person('M',318,'#64748b','#d8a882','curious',glasses=True))
o+=P('f30data','[ภาพประกอบนิทาน เย็นที่โต๊ะทำงาน อีเมลแจ้งสมัครบริการที่ไม่ได้สมัคร บัตรประชาชนถูกเบลอ โล่ข้อมูล โทนเขียวมิ้นต์กับม่วง แสงเย็น] อีเมลแจ้งเตือน บัตรเบลอ โล่ข้อมูล แม่กุญแจ ลูกแมว หญิงจดจ่อ (น้องม้วนกลาง)',
 [bg('a52','#d1fae5','#ede9fe','#a8a29e'), '<g transform="translate(222 70)"><rect width="56" height="38" rx="3" fill="#fff" stroke="#047857" stroke-width="2"/><path d="M0 0l28 20l28 -20" stroke="#047857" fill="none" stroke-width="2"/><circle cx="50" cy="4" r="6" fill="#dc2626"/></g><g transform="translate(286 104)"><rect width="38" height="24" rx="3" fill="#cbd5e1"/><rect x="4" y="4" width="10" height="14" fill="#94a3b8"/></g>', KITTEN(330,148,.26),
  STEPCARD(10,84,'1','ใช้ข้อมูลส่วนบุคคล','ต้องมีกฎหมาย (ม.32)','#047857',ICON('shield','#047857')), ARROW(70,102,'#047857'),
  STEPCARD(80,84,'2','ถูกสวมรอย','แจ้งผู้ให้บริการ+ความ','#7c3aed',ICON('mag','#7c3aed')),
  NOTEBAR(10,128,'อ้างเป็นตำรวจทางวิดีโอคอล → วางสาย','#047857',134,-2),
  FLOOR('#064e3b',.05), DUST(7,917,'#fff',.45), vignette('a52')]+person('W',292,'#10b981','#e8b88f','focus'))
open('/home/claude/work/s969.js','w').write(o)
