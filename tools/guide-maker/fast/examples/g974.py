import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
def doc(x,y,t,c,r=-4,w=46,h=56): return f"<g transform=\"translate({x} {y}) rotate({r})\"><rect width=\"{w}\" height=\"{h}\" rx=\"2\" fill=\"#fff\" stroke=\"{c}\" stroke-width=\"2\"/><text x=\"{w/2}\" y=\"14\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text>"+"".join(f"<rect x=\"7\" y=\"{22+i*7}\" width=\"{w-14}\" height=\"3\" fill=\"#e2e8f0\"/>" for i in range(4))+"</g>"
def seal(x,y,c,t): return f"<g transform=\"translate({x} {y})\"><rect x=\"-6\" y=\"-26\" width=\"12\" height=\"18\" rx=\"4\" fill=\"#78350f\"/><rect x=\"-14\" y=\"-8\" width=\"28\" height=\"8\" rx=\"2\" fill=\"{c}\"/><circle cy=\"14\" r=\"11\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/><text y=\"17\" text-anchor=\"middle\" font-size=\"7\" fill=\"{c}\" font-family=\"sans-serif\" font-weight=\"900\">{t}</text></g>"
o+=P('f31link','[ภาพประกอบนิทาน คืนในบ้าน มือถือแม่เปิดลิงก์แจกเงินเยียวยา โดเมนสะกดผิด ฟอร์มขอเลขบัตร โทนกรมท่ากับเหลือง แสงจอ] มือถือ ลิงก์ปลอม ฟอร์ม เครื่องหมายเตือน ลูกหมู ชายภูมิใจ (น้องม้วนขวา)',
 [bg('b50','#1e1b4b','#fef9c3','#57534e'), '<g transform="translate(234 60)"><rect width="46" height="78" rx="7" fill="#0f172a" stroke="#64748b" stroke-width="2"/><rect x="4" y="8" width="38" height="54" fill="#fef9c3"/><text x="23" y="20" text-anchor="middle" font-size="5" fill="#854d0e" font-family="sans-serif" font-weight="900">gov-th.xyz</text><rect x="8" y="26" width="30" height="6" fill="#e5e7eb"/><rect x="8" y="36" width="30" height="6" fill="#e5e7eb"/><text x="23" y="56" text-anchor="middle" font-size="9" fill="#dc2626" font-family="sans-serif" font-weight="900">!</text></g>', PIGLET(320,148,.28),
  LETTER(122,108,'ลิงก์แจกเงินเยียวยา',['ตรวจช่องทางทางการ (ม.59)','ไม่กรอกบัตร/บัญชี/OTP'],'#ca8a04',128,-2,1,12),
  FLOOR('#000',.14), DUST(7,930,'#fef08a',.35), vignette('b50')]+person('M',60,'#eab308','#d8a882','proud'))
o+=P('f31ask','[ภาพประกอบนิทาน บ่ายที่เคาน์เตอร์ศูนย์ราชการ ใบคำขอข้อมูล ฟองแชทถามตอบ บัตรคิว เลขรับเรื่อง โทนฟ้าครามกับชมพู แสงบ่าย] เคาน์เตอร์ ใบคำขอ ฟองแชท บัตรคิว ลูกแกะ หญิงมีหวัง (น้องม้วนซ้าย)',
 [bg('b51','#dbeafe','#fce7f3','#a8a29e'), '<g transform="translate(220 104)"><rect width="74" height="24" rx="3" fill="#1d4ed8"/></g>', doc(232,70,'ขอข้อมูล','#1d4ed8',-4,36,36), CHAT(276,66,[('l','เลขรับเรื่อง 123')],50,24,'#be185d'), LAMB(170,146,.22),
  LETTER(56,64,'ขอข้อมูล/ร้องทุกข์รัฐ',['เข้าถึงข้อมูลรัฐ (ม.41)','ร้องทุกข์ ได้แจ้งผลโดยเร็ว','ฟ้องหน่วยงานรัฐได้'],'#1d4ed8',134,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(7,931,'#fff',.4), vignette('b51')]+person('W',318,'#3b82f6','#e8b88f','hopeful'))
o+=P('f31share','[ภาพประกอบนิทาน เย็นในกลุ่มแชทครอบครัว ภาพหน้าจอเตือนลิงก์ปลอม โล่ เครื่องหมายถูก โทนเขียวมิ้นต์กับส้ม แสงเย็น] กลุ่มแชท ภาพหน้าจอ โล่ เครื่องหมายถูก ลูกแมว หญิงยิ้ม (น้องม้วนกลาง)',
 [bg('b52','#d1fae5','#ffedd5','#a8a29e'), CHAT(224,62,[('l','ลิงก์นี้ปลอมนะ'),('l','ดูเพจทางการ')],64,48,'#047857'), '<g transform="translate(296 104)"><path d="M14 0l14 6v11c0 9 -7 15 -14 18c-7 -3 -14 -9 -14 -18v-11z" fill="#34d399" stroke="#047857" stroke-width="2"/><path d="M8 16l4 4l8 -8" stroke="#fff" stroke-width="2.4" fill="none"/></g>', KITTEN(330,148,.24),
  STEPCARD(10,84,'1','แชร์เตือน','ภาพหน้าจอ ข้อเท็จจริง','#047857',ICON('shield','#047857')), ARROW(70,102,'#047857'),
  STEPCARD(80,84,'2','กล่าวหาคน','เสรีภาพมีขอบเขต','#c2410c',ICON('mag','#c2410c')),
  NOTEBAR(10,128,'ไม่แชร์ลิงก์ที่กดได้ (ม.34)','#047857',124,-2),
  FLOOR('#064e3b',.05), DUST(7,932,'#fff',.45), vignette('b52')]+person('W',292,'#10b981','#e8b88f','smile'))
open('/home/claude/work/s974.js','w').write(o)
