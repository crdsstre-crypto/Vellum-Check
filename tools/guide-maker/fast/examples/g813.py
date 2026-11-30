import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sdroom','[ภาพประกอบนิทาน บ่ายในห้องปิด โทนเทาม่วง] เงาสามคน ปากกาบนหนังสือรับสภาพหนี้',
 [bg('zw1x','#e2e8f0','#ede9fe','#7a7a8a',wall_tex=False), '<g transform="translate(214 104)">'+''.join(f'<g transform="translate({-30+i*22} 0)"><circle cy="-22" r="8" fill="#64748b" opacity=".55"/><path d="M-12 14q0 -26 12 -26t12 26z" fill="#64748b" opacity=".55"/></g>' for i in range(3))+'<rect x="-26" y="14" width="52" height="16" rx="2" fill="#fff" stroke="#7c3aed"/><text y="24" font-size="5.5" font-weight="900" text-anchor="middle" fill="#7c3aed">รับสภาพหนี้ 80,000</text></g>', SEAL(128,104,'ถูกข่มขู่','#7c3aed',-8,46),
  FLOOR('#1e293b',.07), DUST(7,813,'#fff',.4), vignette('zw1x')]+person('W',318,'#7c3aed','#e8b896','laugh'))
o+=P('sdletter','[ภาพประกอบนิทาน เย็นที่สำนักงานทนาย โทนฟ้าเขียว] หนังสือบอกล้าง',
 [bg('zw2x','#e0f2fe','#dcfce7','#7a8aa8'), DOC(236,104,84,44,'หนังสือบอกล้าง',[('ลงนามเพราะถูกขู่','#b91c1c'),('ขอบอกล้าง','#15803d')],'#0369a1'), GAVEL(128,110,.85),
  FLOOR('#0c4a6e',.07), vignette('zw2x')]+person('M',60,'#0369a1','#d8a882','hmm'))
o+=P('sdsafe','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเหลืองชมพู] เช็กลิสต์ป้องกัน โคอาล่า',
 [bg('zw3x','#fef9c3','#fce7f3','#a8987a'), desk(240,134,100,'#a16207'), LETTER(204,98,'คุยเรื่องเงิน',['ที่สาธารณะ','ไม่เซ็นทันที','มีคนไปด้วย'],'#a16207',84,-2,1,11), KOALA(96,122,.72),
  FLOOR('#713f12',.06), vignette('zw3x')]+person('W',292,'#ca8a04','#e8b896','relief'))
open('/home/claude/work/s813.js','w').write(o)
