import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('n28alarm','[ภาพประกอบนิทาน เช้าทางเดินอพาร์ตเมนต์ สัญญาณเตือนไฟไหม้ติดเทปเสีย ถังดับเพลิงหมดอายุ ไฟฉุกเฉินดับ โทนแดงเตือนกับเทาอ่อน แสงเช้าหม่น] กระดิ่งเตือนไฟ ถังดับเพลิง ไฟฉุกเฉิน ป้ายทางหนีไฟ ลูกแรคคูน ชายครุ่นคิด (น้องม้วนขวา)',
 [bg('y47','#fee2e2','#f1f5f9','#a8a29e'), '<g transform="translate(232 70)"><circle r="12" fill="#dc2626"/><circle r="5" fill="#fca5a5"/><path d="M-14 -14l28 28" stroke="#475569" stroke-width="3"/></g><g transform="translate(276 92)"><rect width="16" height="34" rx="6" fill="#dc2626"/><rect x="4" y="-6" width="8" height="8" fill="#1e293b"/></g><g transform="translate(300 70)"><rect width="30" height="16" rx="2" fill="#16a34a"/><text x="15" y="11" text-anchor="middle" font-size="6" fill="#fff" font-family="sans-serif" font-weight="900">EXIT</text></g>', RACCOON(214,148,.26),
  LETTER(122,132,'ระบบไฟไหม้เสีย สั่งแล้วไม่ทำ',['ปรับ ≤ 3 หมื่น + วันละ ≤ 5 พัน'],'#b91c1c',138,-2,1,12),
  FLOOR('#7f1d1d',.05), DUST(7,882,'#fff',.45), vignette('y47')]+person('M',60,'#ef4444','#d8a882','hmm',glasses=True))
o+=P('n28zone','[ภาพประกอบนิทาน บ่ายย่านตึกแถวหลังไฟไหม้ ผนังไหม้เกรียม แผนผังปรับปรุงเขต ปฏิทิน 2 ปี โทนส้มเถ้ากับฟ้าหม่น แสงบ่าย] ตึกไหม้ แผนผัง ปฏิทิน 2 ปี ป้ายประกาศ ลูกแพะ หญิงสงบ (น้องม้วนซ้าย)',
 [bg('y48','#ffedd5','#e2e8f0','#78716c'), '<g transform="translate(222 70)"><rect width="40" height="56" fill="#78716c"/><path d="M4 0q8 -12 16 0q8 -10 16 0" fill="#44403c"/>'+''.join(f'<rect x="{6+(i%2)*18}" y="{10+(i//2)*14}" width="10" height="8" fill="#1c1917"/>' for i in range(6))+'</g>', doc(270,74,'แผนผัง','#c2410c',4,36,40), DAYRING(316,118,'2','ปี',.45,'#c2410c',14), GOAT(170,148,.24),
  LETTER(56,64,'ย่านไฟไหม้ถูกปรับปรุง',['เริ่มใน 2 ปี ไม่งั้นยกเลิก','เวนคืน → จ่ายค่าทดแทนก่อน','ราคาประเมินทุนทรัพย์ (ม.60 ทวิ)'],'#c2410c',140,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,883,'#fff',.4), vignette('y48')]+person('W',318,'#f97316','#e8b88f','calm'))
o+=P('n28fee','[ภาพประกอบนิทาน เย็นที่ห้องโยธาเทศบาล แบบแปลนบ้านกางบนโต๊ะ ใบเสร็จค่าตรวจแบบ ป้าย 10% หมวกนิรภัย โทนน้ำเงินครามกับเหลือง แสงโคม] แบบแปลน ใบเสร็จ ป้าย 10% หมวกนิรภัย ลูกบีเวอร์ หญิงหัวเราะ (น้องม้วนกลาง)',
 [bg('y49','#dbeafe','#fef9c3','#a8a29e'), '<g transform="translate(220 96)"><rect width="74" height="34" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/><path d="M8 26v-16h20v16M36 26v-12h28v12" stroke="#1d4ed8" fill="none"/></g><g transform="translate(300 72)"><path d="M-14 12a14 12 0 0 1 28 0z" fill="#facc15"/><rect x="-16" y="12" width="32" height="4" rx="2" fill="#ca8a04"/></g>', BEAVER(330,148,.24),
  STEPCARD(10,84,'1','ค่าตรวจแบบ','หัก ≤ 10% (ม.64 ทวิ)','#1d4ed8',ICON('coin','#1d4ed8')), ARROW(70,102,'#1d4ed8'),
  STEPCARD(80,84,'2','เงินนอกใบเสร็จ','อย่าจ่าย','#b91c1c',ICON('shield','#b91c1c')),
  NOTEBAR(10,128,'ขอใบเสร็จค่าธรรมเนียมทุกครั้ง','#1d4ed8',126,-2),
  FLOOR('#1e3a8a',.05), DUST(7,884,'#fff',.45), vignette('y49')]+person('W',292,'#3b82f6','#e8b88f','laugh'))
open('/home/claude/work/s958.js','w').write(o)
