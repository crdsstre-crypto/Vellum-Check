import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cpcopies','[ภาพประกอบนิทาน ร้านเครื่องสำอาง โต๊ะหลังร้านเครื่องถ่ายเอกสาร กองสำเนาสามกองติดชื่อโจทก์หนึ่งสองสาม คลิปหนีบกระดาษ โทนชมพูบลัชกับเทาเงิน แสงไฟร้าน] เครื่องถ่ายเอกสาร สำเนาสามกอง ฮิปโป ชายนับ (น้องม้วนขวา)',
 [bg('cp1','#fce7f3','#e5e7eb','#a8a29e'), '<g transform="translate(232 70)"><rect width="50" height="34" rx="4" fill="#94a3b8"/><rect x="6" y="-6" width="38" height="8" fill="#cbd5e1"/><rect x="10" y="34" width="30" height="6" fill="#fff"/></g>', ''.join(f'<g transform="translate({290+i*18} {96-i*4})">'+''.join(f'<rect x="{j}" y="{-j*2}" width="16" height="22" fill="#fff" stroke="#db2777"/>' for j in range(3))+f'<text x="9" y="14" font-size="7" fill="#db2777" font-family="sans-serif" font-weight="900">{i+1}</text></g>' for i in range(3)), HIPPO(348,142,.32),
  LETTER(122,64,'ยื่นเอกสารศาล',['ชื่อศาล เลขคดี ชื่อผู้รับ ม.67','คำให้การ ต้นฉบับ + สำเนา','หลายคน ส่งทุกคน ม.82'],'#be185d',124,-2,1,12),
  FLOOR('#831843',.05), DUST(7,6101,'#fff',.4), vignette('cp1'), FG('r','#831843',.12)]+person('M',60,'#ec4899','#d8a882','calm'))
o+=P('cplawyer','[ภาพประกอบนิทาน สำนักงานทนายฝ่ายตรงข้าม ป้ายชื่อทนาย ซองเอกสารส่งถึงมือ ใบรับมีลายเซ็นวันที่ โทนน้ำเงินกับครีม แสงสำนักงาน] ป้ายทนาย ซอง ใบรับ หญิงส่งเอกสาร (น้องม้วนซ้าย)',
 [bg('cp2','#dbeafe','#fffbeb','#a8a29e'), SIGN(236,60,72,'สำนักงานทนาย','#1e3a8a','#fff',7,0), envelope(240,90,.9,'#fffaf0','#e6dccb',-4,'#1e3a8a'), '<g transform="translate(296 92) rotate(4)"><rect width="38" height="40" fill="#fff" stroke="#1e3a8a" stroke-width="2"/><text x="19" y="12" text-anchor="middle" font-size="6.5" fill="#1e3a8a" font-family="sans-serif" font-weight="900">ใบรับ</text><path d="M6 28c3 -4 6 2 9 -2" stroke="#2563eb" stroke-width="1.4" fill="none"/><text x="26" y="32" font-size="5" fill="#64748b">12/3</text></g>',
  LETTER(56,64,'ส่งให้ใคร ยังไง',['ส่งให้ทนายเขา ถือว่าชอบ ม.75','พยานเอกสาร ส่งเองแล้วยื่นใบรับ','ศาลส่ง มีรายงานการส่ง'],'#1e3a8a',146,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(6,6102,'#fff',.4), vignette('cp2')]+person('W',318,'#3b82f6','#e8b88f','calm'))
o+=P('cpdeadline','[ภาพประกอบนิทาน เคาน์เตอร์รับเอกสารศาลเวลาสี่โมงเย็น นาฬิกาแขวนเข็มใกล้หมดเวลา ตราประทับรับวันที่ ถาดเอกสารรอส่งต่อ โทนส้มยามเย็นกับน้ำตาล แสงเย็น] นาฬิกา ตรารับ ถาด ชายโล่งใจ (น้องม้วนกลาง)',
 [bg('cp3','#ffedd5','#d6d3d1','#57534e'), wallclock(250,70,14), SEAL(300,74,'รับแล้ว','#b91c1c',-10,46), '<g transform="translate(236 108)"><path d="M0 0h60l-4 20h-52z" fill="#a8a29e" stroke="#57534e"/>'+''.join(f'<rect x="{6+i*14}" y="-8" width="12" height="10" fill="#fff" stroke="#57534e"/>' for i in range(3))+'</g>',
  STEPCARD(10,84,'1','มอบเจ้าหน้าที่ทัน','= ทันเวลา ม.83','#c2410c',ICON('clock','#c2410c')), ARROW(70,102,'#ffedd5'),
  STEPCARD(80,84,'2','ต้องแจ้งล่วงหน้า','ยื่นเร็วกว่าวันสุดท้าย','#57534e',ICON('mail','#57534e')),
  NOTEBAR(10,128,'ขอตรารับบนสำเนาเก็บไว้','#c2410c',140,-2),
  FLOOR('#000',.12), DUST(7,6103,'#ffedd5',.45), vignette('cp3')]+person('M',292,'#f97316','#d8a882','happy'))
open('/home/claude/work/s610.js','w').write(o)
