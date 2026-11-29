import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('f28lure','[ภาพประกอบนิทาน คืนหน้าคาเฟ่ รถเก๋งจอดรอ หน้าจอแอปหาคู่ แผนที่เปลี่ยนจุดนัดไปคอนโด โทนม่วงนีออนกับฟ้า แสงไฟถนน] รถเก๋ง แอปหาคู่ แผนที่ หมุดสีแดง ลูกจิ้งจอก หญิงจริงจัง (น้องม้วนขวา)',
 [bg('y50','#2e1065','#dbeafe','#57534e'), '<g transform="translate(272 100)"><rect y="10" width="62" height="20" rx="6" fill="#64748b"/><path d="M10 10l8 -12h24l8 12z" fill="#94a3b8"/><circle cx="14" cy="32" r="6" fill="#0f172a"/><circle cx="48" cy="32" r="6" fill="#0f172a"/></g><g transform="translate(226 62)"><rect width="38" height="62" rx="6" fill="#0f172a" stroke="#a78bfa" stroke-width="2"/><rect x="4" y="8" width="30" height="40" fill="#ede9fe"/><path d="M10 20h18M10 30l10 6l8 -10" stroke="#7c3aed" stroke-width="2" fill="none"/><circle cx="28" cy="26" r="4" fill="#dc2626"/></g>', FOX(320,72,.24),
  LETTER(122,108,'ถูกหลอกพาไปที่อื่น',['พาไปเพื่ออนาจาร 1–10 ปี (ม.284)','ซ่อนเร้นโทษเท่ากัน'],'#7c3aed',128,-2,1,12),
  FLOOR('#000',.14), DUST(7,885,'#ddd6fe',.35), vignette('y50')]+person('W',60,'#8b5cf6','#e8b88f','firm'))
o+=P('f28agency','[ภาพประกอบนิทาน บ่ายในห้องเช่า จอมือถือเพจรับสมัครงานรายได้สูง กราฟแบ่งเงิน แม่กุญแจ โล่ โทนแดงกุหลาบกับครีม แสงบ่าย] เพจรับสมัคร กราฟแบ่งเงิน แม่กุญแจ โล่ ลูกเม่น ชายดีใจ (น้องม้วนซ้าย)',
 [bg('y51','#ffe4e6','#fefce8','#a8a29e'), CHAT(214,62,[('l','งานรายได้สูง'),('l','หักส่วนแบ่ง 50%')],64,52,'#be123c'), '<g transform="translate(292 112)"><circle r="14" fill="#fda4af"/><path d="M0 0v-14a14 14 0 0 1 14 14z" fill="#be123c"/></g>', HEDGEHOG(170,146,.28),
  LETTER(56,64,'เพจเอเจนซี่หักส่วนแบ่ง',['รับประโยชน์/จัดหา ≤ 20 ปี','หลอกรับเข้าทำงานก็ผิด','อำพรางรายได้ (ม.286)'],'#be123c',138,-2,1,12),
  FLOOR('#881337',.05), DUST(7,886,'#fff',.4), vignette('y51')]+person('M',318,'#f43f5e','#d8a882','joy',glasses=True))
o+=P('f28safe','[ภาพประกอบนิทาน เย็นคาเฟ่ริมถนนคนพลุกพล่าน สองคนนั่งโต๊ะนอกร้าน มือถือแชร์ตำแหน่ง ป้าย 191 โทนเขียวมิ้นต์กับส้มอ่อน แสงเย็น] โต๊ะคาเฟ่ มือถือแชร์ตำแหน่ง ป้าย 191 ร่มกันแดด ลูกโคอาล่า หญิงสงบ (น้องม้วนกลาง)',
 [bg('y52','#d1fae5','#ffedd5','#a8a29e'), '<g transform="translate(226 74)"><path d="M0 20a26 20 0 0 1 52 0z" fill="#fb923c"/><rect x="24" y="20" width="4" height="40" fill="#78350f"/><rect x="6" y="50" width="40" height="6" rx="2" fill="#a16207"/></g><g transform="translate(290 90)"><rect width="26" height="42" rx="5" fill="#1e293b"/><rect x="3" y="6" width="20" height="26" fill="#bbf7d0"/><circle cx="13" cy="18" r="4" fill="#dc2626"/></g>', KOALA(330,92,.24),
  STEPCARD(10,84,'1','นัดเจอ','ที่สาธารณะ ไปเองกลับเอง','#047857',ICON('shield','#047857')), ARROW(70,102,'#047857'),
  STEPCARD(80,84,'2','ถูกพาไป','โทร 191 ทันที','#b91c1c',ICON('clock','#b91c1c')),
  NOTEBAR(10,128,'ม.284 ยอมความได้ อย่ารอแจ้งความ','#047857',132,-2),
  FLOOR('#064e3b',.05), DUST(7,887,'#fff',.45), vignette('y52')]+person('W',292,'#10b981','#e8b88f','calm'))
open('/home/claude/work/s959.js','w').write(o)
