import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('o27form','[ภาพประกอบนิทาน เช้าในฟาร์มไก่ โรงเรือนหลังคาสังกะสี ลูกไก่สีเหลือง สัญญาสองฉบับวางเทียบ โทนเหลืองนวลกับเขียวใบตอง แสงเช้า] โรงเรือนไก่ ลูกไก่ สัญญาสองฉบับ ถังอาหาร ลูกแพะ ชายหัวเราะ (น้องม้วนขวา)',
 [bg('x53','#fef9c3','#dcfce7','#a8a29e'), '<g transform="translate(270 70)"><path d="M0 20l30 -18l30 18z" fill="#94a3b8"/><rect x="4" y="20" width="52" height="32" fill="#fef3c7" stroke="#a16207"/>'+''.join(f'<circle cx="{14+i*12}" cy="44" r="4" fill="#facc15"/>' for i in range(4))+'</g>', doc(220,82,'แบบรัฐ','#15803d',-6,34,40), doc(240,92,'บริษัท','#b91c1c',6,34,40), GOAT(214,150,.24),
  LETTER(122,132,'มีแบบสัญญากลางไหม',['คณะกรรมการกำหนดรูปแบบ (ม.10)'],'#15803d',132,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,873,'#fff',.45), vignette('x53')]+person('M',60,'#22c55e','#d8a882','laugh',glasses=True))
o+=P('o27shame','[ภาพประกอบนิทาน บ่ายที่ศาลาหมู่บ้าน เกษตรกรหลายคนถือใบหักเงิน โทรโข่งประกาศ บอร์ดประกาศชื่อ โทนส้มอิฐกับฟ้าหม่น แสงบ่าย] โทรโข่ง บอร์ดประกาศ ใบหักเงิน ใบไม้ ลูกเป็ด หญิงกังวล (น้องม้วนซ้าย)',
 [bg('x54','#ffedd5','#e2e8f0','#a8a29e'), '<g transform="translate(222 64)"><rect width="70" height="50" rx="3" fill="#fff" stroke="#c2410c" stroke-width="2"/><text x="35" y="14" text-anchor="middle" font-size="7" fill="#c2410c" font-family="sans-serif" font-weight="900">ประกาศ</text><path d="M8 24h54M8 32h44M8 40h50" stroke="#fed7aa" stroke-width="3"/></g><g transform="translate(296 116)"><path d="M0 8h8l20 -10v28l-20 -10h-8z" fill="#fdba74" stroke="#c2410c" stroke-width="2"/></g>', DUCK(170,144,.28),
  LETTER(56,64,'บริษัทหักค่าไก่ตายเกินจริง',['เอาเปรียบ → ประกาศชื่อได้','ม.15','ประกาศโดยสุจริตไม่ต้องรับผิด'],'#c2410c',140,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,874,'#fff',.4), vignette('x54')]+person('W',318,'#f97316','#e8b88f','worried'))
o+=P('o27invite','[ภาพประกอบนิทาน เย็นในห้องประชุมกระทรวงเกษตร โต๊ะไกล่เกลี่ย บริษัทกับเกษตรกรนั่งตรงข้าม มือจับกัน แฟ้มทะเบียน โทนเขียวมิ้นต์กับม่วงอ่อน แสงโคม] โต๊ะประชุม มือจับกัน แฟ้มทะเบียน ป้ายกระทรวง ลูกนก หญิงหัวเราะ (น้องม้วนกลาง)',
 [bg('x55','#d1fae5','#ede9fe','#a8a29e'), '<g transform="translate(216 104)"><ellipse cx="50" cy="12" rx="52" ry="12" fill="#a7f3d0" stroke="#047857" stroke-width="2"/></g><g transform="translate(250 72)"><path d="M0 10h14l6 -6l6 6h14" stroke="#c2410c" stroke-width="5" fill="none" stroke-linecap="round"/></g>', doc(296,70,'ทะเบียน','#7c3aed',4,34,40), OWL(330,146,.26),
  STEPCARD(10,84,'1','เชิญมาชี้แจง','ส่งเอกสารได้ (ม.13)','#047857',ICON('mag','#047857')), ARROW(70,102,'#047857'),
  STEPCARD(80,84,'2','ทะเบียนบริษัท','ตรวจได้ (ม.44)','#7c3aed',ICON('pen','#7c3aed')),
  NOTEBAR(10,128,'ยื่นไกล่เกลี่ยก่อนฟ้อง (ม.32)','#047857',124,-2),
  FLOOR('#064e3b',.05), DUST(7,875,'#fff',.45), vignette('x55')]+person('W',292,'#10b981','#e8b88f','laugh'))
open('/home/claude/work/s955.js','w').write(o)
