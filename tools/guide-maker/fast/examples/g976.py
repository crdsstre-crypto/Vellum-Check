import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('w32confess','[ภาพประกอบนิทาน ห้องเก็บของหลังร้านสะดวกซื้อ ประตูล็อก กระดาษคำสารภาพ ปากกา ลิ้นชักเงินเปิด โทนฟ้าเทาอมม่วง แสงนีออน] ประตูล็อก กระดาษสารภาพ ลิ้นชักเงิน ลูกนกฮูก ชายแว่นสงบ (น้องม้วนขวา)',
 [bg('c41','#e0e7ff','#f1f5f9','#94a3b8'), '<g transform="translate(286 56)"><rect width="38" height="66" rx="3" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/><circle cx="30" cy="36" r="3" fill="#475569"/><rect x="24" y="44" width="12" height="10" rx="2" fill="#f59e0b"/></g><g transform="translate(220 112)"><rect width="52" height="14" rx="2" fill="#94a3b8"/><rect x="6" y="3" width="40" height="6" fill="#e2e8f0"/></g>', doc(232,62,'คำสารภาพ','#4338ca',-5,40,44), OWL(332,146,.22),
  LETTER(122,132,'บังคับให้เซ็นสารภาพ',['ห้ามบังคับให้การเป็นผลร้าย (ม.29)','ไม่มีกฎหมาย ไม่มีความผิด'],'#4338ca',134,-2,1,12),
  FLOOR('#312e81',.05), DUST(7,936,'#fff',.4), vignette('c41')]+person('M',60,'#6366f1','#d8a882','calm',glasses=True))
o+=P('w32label','[ภาพประกอบนิทาน บ่ายหน้าบอร์ดพนักงาน รูปติดบอร์ดมีคำว่าขโมย ถูกขีดฆ่า ตาชั่งยุติธรรม โทนชมพูอ่อนกับเทา แสงบ่าย] บอร์ดประกาศ รูปถูกขีดฆ่า ตาชั่ง ลูกเม่น หญิงมุ่งมั่น (น้องม้วนซ้าย)',
 [bg('c42','#fce7f3','#f1f5f9','#a8a29e'), '<g transform="translate(222 58)"><rect width="74" height="54" rx="3" fill="#fde68a" stroke="#92400e" stroke-width="2"/><rect x="10" y="8" width="24" height="28" fill="#fff" stroke="#94a3b8"/><text x="22" y="46" text-anchor="middle" font-size="7" fill="#be123c" font-family="sans-serif" font-weight="900">ขโมย?</text><path d="M6 6l32 36M38 6l-32 36" stroke="#be123c" stroke-width="2.4"/></g>', JSCALE(318,104,6,'#be185d'), HEDGEHOG(176,148,.22),
  LETTER(56,64,'ประจานก่อนศาลตัดสิน',['สันนิษฐานว่าบริสุทธิ์ (ม.29)','ก่อนคำพิพากษาถึงที่สุด','ห้ามปฏิบัติเหมือนคนผิด'],'#be185d',138,-2,1,12),
  FLOOR('#831843',.05), DUST(7,937,'#fff',.4), vignette('c42')]+person('W',318,'#ec4899','#e8b88f','firm'))
o+=P('w32bail','[ภาพประกอบนิทาน เย็นหน้าศาล บันไดหิน แฟ้มคำร้องขอประกัน ตาชั่ง กุญแจมือเปิด โทนเหลืองทองกับฟ้าอ่อน แสงเย็น] ศาล แฟ้มคำร้อง กุญแจมือเปิด ลูกแพนด้า หญิงมีหวัง (น้องม้วนกลาง)',
 [bg('c43','#fef9c3','#dbeafe','#a8a29e'), COURTHOUSE(262,60,.5,'#a16207'), '<g transform="translate(300 120)"><circle cx="0" cy="0" r="7" fill="none" stroke="#64748b" stroke-width="2.4"/><path d="M7 0h6" stroke="#64748b" stroke-width="2.4"/><circle cx="20" cy="2" r="7" fill="none" stroke="#64748b" stroke-width="2.4" stroke-dasharray="30 14"/></g>', PANDA(334,148,.2),
  STEPCARD(10,84,'1','ไม่ต้องให้การผลร้าย','ขอทนายก่อน (ม.29)','#a16207',ICON('pen','#a16207')), ARROW(70,102,'#a16207'),
  STEPCARD(80,84,'2','ขอประกัน','ต้องได้พิจารณา (ม.29)','#2563eb',ICON('shield','#2563eb')),
  NOTEBAR(10,128,'คุมขังเท่าที่จำเป็น · หลักประกันห้ามเกินควร','#a16207',140,-2),
  FLOOR('#713f12',.05), DUST(7,938,'#fff',.45), vignette('c43')]+person('W',292,'#eab308','#e8b88f','hopeful'))
open('/home/claude/work/s976.js','w').write(o)
