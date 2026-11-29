import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cnfinance','[ภาพประกอบนิทาน เช้าที่ไฟแนนซ์ โทนฟ้าเหลือง] สัญญาเช่าซื้อชื่อเรา จดหมายทวงค่างวด',
 [bg('zg7','#e0f2fe','#fef9c3','#7a8aa8',wall_tex=False), DOC(214,104,84,44,'สัญญาเช่าซื้อ',[('ผู้เช่าซื้อ: เรา','#0369a1'),('ค้าง 3 งวด','#dc2626')],'#0284c7'), '<g transform="translate(128 108)"><rect x="-26" y="-6" width="52" height="16" rx="6" fill="#64748b"/><path d="M-16 -6l6 -10h20l6 10" fill="#94a3b8"/><circle cx="-14" cy="12" r="5" fill="#1f2937"/><circle cx="14" cy="12" r="5" fill="#1f2937"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,793,'#fff',.5), vignette('zg7')]+person('W',318,'#0284c7','#e8b896','sad'))
o+=P('cnclaim','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนชมพูม่วง] แชตตกลงให้แฟนผ่อน สลิปค่างวด',
 [bg('zg8','#fce7f3','#ede9fe','#a88a9a'), CHAT(198,62,[('l','รถชื่อเธอ ฉันผ่อนเอง'),('r','โอเค ทุกวันที่ 5 นะ'),('l','ได้ 9,800/เดือน')],84,92,'#831843'), SEAL(128,104,'หลักฐานตกลง','#be185d',-8,58),
  FLOOR('#831843',.07), vignette('zg8')]+person('M',60,'#db2777','#d8a882','cry'))
o+=P('cnnow','[ภาพประกอบนิทาน เย็นที่บ้าน โทนเขียวเหลือง] ลำดับสิ่งที่ต้องทำ จิ้งจอก',
 [bg('zg9','#dcfce7','#fef9c3','#8a9a7a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ทำตอนนี้',['โทรไฟแนนซ์','ขอปรับงวด','ตามรถคืน','แจ้งความถ้าซ่อน'],'#15803d',82,-2,1,11), FOX(96,122,.72),
  FLOOR('#14532d',.06), vignette('zg9')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s793.js','w').write(o)
