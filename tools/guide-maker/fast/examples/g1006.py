import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
T='font-family="sans-serif" font-weight="900"'
o+=P('w38order','[ภาพประกอบนิทาน เช้าในสำนักงานบริษัทประกัน ประกาศคำสั่งควบคุมติดผนัง แฟ้มเคลมค้างกองบนโต๊ะ ปากกาค้าง โทนน้ำเงินอมเทากับเหลือง แสงเช้า] ประกาศควบคุม แฟ้มเคลม ปากกา ลูกเต่า ชายแว่นขยิบตา (น้องม้วนขวา)',
 [bg('i41','#e0e7ff','#fef9c3','#94a3b8'), '<g transform="translate(244 52)"><rect width="60" height="34" rx="2" fill="#fff" stroke="#b91c1c" stroke-width="2"/><text x="30" y="13" text-anchor="middle" font-size="6.5" fill="#b91c1c" '+T+'>คำสั่งควบคุมบริษัท</text><text x="30" y="25" text-anchor="middle" font-size="5.5" fill="#334155" '+T+'>นายทะเบียน</text></g><g transform="translate(232 104)">'+''.join(f'<rect x="{i*2}" y="{-i*6}" width="40" height="6" fill="{c}" stroke="#334155" stroke-width=".8"/>' for i,c in enumerate(['#bfdbfe','#fde68a','#bbf7d0','#fecaca']))+'</g>', TURTLE(334,152,.18),
  LETTER(122,132,'หัวหน้าเก่าสั่งอนุมัติต่อ',['ห้ามดำเนินกิจการเว้นได้รับมอบหมาย (ม.58)','ขอหนังสือมอบหมาย'],'#3730a3',134,-2,1,12),
  FLOOR('#312e81',.05), DUST(7,1026,'#fff',.4), vignette('i41')]+person('M',60,'#6366f1','#d8a882','joy',glasses=True))
o+=P('w38hand','[ภาพประกอบนิทาน บ่ายโต๊ะส่งมอบ กล่องเอกสาร ดวงตราบริษัท ใบส่งมอบมีช่องเซ็น ประตูทางออกมีป้ายห้ามนำเอกสารออก โทนเขียวอ่อนกับชมพู แสงบ่าย] กล่องเอกสาร ดวงตรา ใบส่งมอบ ป้ายห้ามนำออก ลูกหอยทาก หญิงยิ้ม (น้องม้วนซ้าย)',
 [bg('i42','#dcfce7','#fce7f3','#a8a29e'), '<g transform="translate(228 104)"><rect width="36" height="28" fill="#d6a76c" stroke="#92400e" stroke-width="2"/><path d="M0 8h36" stroke="#92400e"/></g><g transform="translate(272 108)"><rect x="4" width="12" height="14" fill="#7c2d12"/><rect y="14" width="20" height="6" rx="1" fill="#991b1b"/></g>', doc(300,96,'ใบส่งมอบ','#15803d',6,30,34), SNAIL(194,152,.2),
  LETTER(56,64,'ให้เอาแฟ้มกลับบ้าน',['ปกป้องทรัพย์สินบริษัท (ม.59)','ส่งมอบเอกสาร/ดวงตราทันที','ทำใบส่งมอบมีผู้รับเซ็น'],'#15803d',138,-2,1,12),
  FLOOR('#14532d',.05), DUST(7,1027,'#fff',.4), vignette('i42')]+person('W',318,'#22c55e','#e8b88f','joy'))
o+=P('w38statement','[ภาพประกอบนิทาน เย็นห้องประชุมเล็ก โต๊ะให้ถ้อยคำ เครื่องบันทึกเสียง หนังสือเรียก แฟ้มที่นำมา โทนส้มพีชกับฟ้าอ่อน แสงเย็น] โต๊ะ เครื่องบันทึก หนังสือเรียก แฟ้ม ลูกบีเวอร์ หญิงโล่งใจ (น้องม้วนกลาง)',
 [bg('i43','#ffedd5','#e0f2fe','#a8a29e'), '<g transform="translate(232 108)"><rect width="80" height="8" fill="#92400e"/><path d="M8 8v18M72 8v18" stroke="#78350f" stroke-width="3"/><rect x="30" y="-12" width="22" height="12" rx="2" fill="#334155"/><circle cx="36" cy="-6" r="3" fill="#dc2626"/></g>', doc(256,72,'หนังสือเรียก','#c2410c',-4,38,30), BEAVER(342,152,.18),
  STEPCARD(10,84,'1','ได้หนังสือเรียก','ไปให้ถ้อยคำ (ม.60)','#c2410c',ICON('mail','#c2410c')), ARROW(70,102,'#c2410c'),
  STEPCARD(80,84,'2','นำเอกสาร','ตอบตามจริง','#0369a1',ICON('pen','#0369a1')),
  NOTEBAR(10,128,'ค่าจ้าง/เลิกจ้างยังใช้กฎหมายแรงงานประกอบ','#c2410c',140,-2),
  FLOOR('#7c2d12',.05), DUST(7,1028,'#fff',.45), vignette('i43')]+person('W',292,'#f97316','#e8b88f','relief'))
open('/home/claude/work/s1006.js','w').write(o)
