import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('jdorder','[ภาพประกอบนิทาน โกดังร้านอุปกรณ์จัดงาน เต็นท์พับและโต๊ะซ้อน ใบสั่งซื้อมีสามลายเซ็น ธงราวงานแต่ง โทนชมพูงานแต่งกับขาวงาช้าง แสงเช้า] เต็นท์ โต๊ะ ใบสั่งซื้อ ธงราว แรคคูน หญิงยิ้ม (น้องม้วนขวา)',
 [bg('jd1','#fce7f3','#fffbeb','#a8a29e'), stringlights(56,'#f9a8d4',220,352,18), '<path d="M232 112l26 -36l26 36z" fill="#fff" stroke="#db2777" stroke-width="2"/><path d="M258 76v36" stroke="#db2777"/>', ''.join(f'<rect x="{292+i*4}" y="{92+i*8}" width="40" height="6" rx="2" fill="#d6b48a" stroke="#92400e"/>' for i in range(4)), '<g transform="translate(236 118) rotate(-4)"><rect width="44" height="22" fill="#fff" stroke="#db2777"/>'+''.join(f'<path d="M{5+i*13} 16c3 -4 6 2 9 -2" stroke="#2563eb" stroke-width="1.4" fill="none"/>' for i in range(3))+'</g>', RACCOON(346,142,.36),
  LETTER(122,64,'สามคนร่วมสั่ง',['สงสัย → ลูกหนี้ร่วม ม.297','แบ่งไม่ได้ → ลูกหนี้ร่วม ม.301','ทวงคนใดก็ได้ ม.291'],'#db2777',124,-2,1,12),
  FLOOR('#831843',.05), DUST(7,6021,'#fff',.4), vignette('jd1'), FG('r','#831843',.12)]+person('W',60,'#ec4899','#e8b88f','happy'))
o+=P('jdpay','[ภาพประกอบนิทาน เคาน์เตอร์ร้าน ตาชั่งเหรียญสามกอง กองหนึ่งยุบไป ใบลดหนี้ถูกตัดแค่หนึ่งในสาม เครื่องคิดเลข โทนเขียวทีลกับส้มอ่อน แสงสาย] กองเหรียญ ใบลดหนี้ เครื่องคิดเลข ชายคิด (น้องม้วนซ้าย)',
 [bg('jd2','#ccfbf1','#ffedd5','#a8a29e'), ''.join(f'<g transform="translate({240+i*28} {124})">'+''.join(f'<ellipse cy="{-j*5}" rx="10" ry="3.5" fill="#fbbf24" stroke="#a16207"/>' for j in range(0 if i==0 else 6))+'</g>' for i in range(3)), '<g transform="translate(240 66)"><rect width="66" height="30" fill="#fff" stroke="#0f766e" stroke-width="2"/><path d="M0 0h22v30h-22z" fill="#99f6e4"/><path d="M22 0v30M44 0v30" stroke="#0f766e" stroke-dasharray="3 2"/><text x="11" y="19" text-anchor="middle" font-size="7" fill="#0f766e" font-family="sans-serif" font-weight="900">ปลด</text></g>',
  LETTER(56,64,'จ่ายและยกหนี้',['คนหนึ่งจ่าย ทุกคนได้ประโยชน์','ยกหนี้ ลดแค่ส่วนคนนั้น','หักกลบแทนกันไม่ได้'],'#0f766e',146,-2,1,12),
  FLOOR('#134e4a',.05), DUST(6,6022,'#fff',.4), vignette('jd2')]+person('M',318,'#14b8a6','#d8a882','calm'))
o+=P('jdfree','[ภาพประกอบนิทาน เย็นโต๊ะทำงาน ซองจดหมายทวงสามซองแยกชื่อ นาฬิกาทรายสามอันคนละระดับ ปากกาเซ็น โทนม่วงอ่อนกับเหลือง แสงโคมไฟ] ซองสามซอง นาฬิกาทราย หญิงตั้งใจ (น้องม้วนกลาง)',
 [bg('jd3','#ede9fe','#fef9c3','#57534e'), ''.join(envelope(234+i*30,74+i*6,.6,'#fffaf0','#e6dccb',-6+i*6) for i in range(3)),
  STEPCARD(10,84,'1','ทวงคนเดียว','ผิดนัดแค่คนนั้น ม.295','#7c3aed',ICON('mail','#7c3aed')), ARROW(70,102,'#ede9fe'),
  STEPCARD(80,84,'2','ส่งทุกคน','อายุความแยกคน','#ca8a04',ICON('clock','#ca8a04')),
  NOTEBAR(10,128,'ใบสั่งซื้อเขียน รับผิดร่วมกัน','#7c3aed',140,-2),
  FLOOR('#000',.12), DUST(7,6023,'#ede9fe',.45), vignette('jd3')]+person('W',292,'#8b5cf6','#e8b88f','calm'))
open('/home/claude/work/s602.js','w').write(o)
