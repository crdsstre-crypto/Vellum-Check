import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('emdebt','[ภาพประกอบนิทาน เช้าที่บ้านญาติ โทนชมพูทอง] แหวนหมั้น ใบยืมเงินอ้างชื่อ',
 [bg('zo1','#fce7f3','#fef3c7','#a88a8a',wall_tex=False), DOC(214,104,80,42,'ยืมเงิน 80,000',[('อ้างชื่อคู่หมั้น','#dc2626')],'#be185d'), '<g transform="translate(128 104)"><circle r="14" fill="none" stroke="#f59e0b" stroke-width="5"/><path d="M-6 -16l6 -10 6 10z" fill="#bae6fd" stroke="#0284c7"/><path d="M-18 18l36 -36" stroke="#dc2626" stroke-width="3"/></g>',
  FLOOR('#831843',.06), DUST(7,746,'#fff',.5), vignette('zo1')]+person('W',318,'#db2777','#e8b896','wink'))
o+=P('emclaim','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้ามิ้นต์] ใบเสร็จค่าเตรียมงาน รวมยอด',
 [bg('zo2','#e0f2fe','#ccfbf1','#7a9aa8'), LETTER(200,70,'ค่าเตรียมงาน',['สถานที่ 20,000','ชุด 15,000','การ์ด 4,000','รวม 45,000'],'#0f766e',96,2,1,11), '<g transform="translate(130 104)"><rect x="-24" y="-18" width="48" height="36" rx="4" fill="#fff" stroke="#0f766e" stroke-width="2.4"/><rect x="-24" y="-18" width="48" height="11" rx="4" fill="#0f766e"/><text y="-10" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">ม.1444</text><text y="6" font-size="8" font-weight="900" text-anchor="middle" fill="#0f766e">ค่าทดแทน</text></g>',
  FLOOR('#134e4a',.07), vignette('zo2')]+person('M',60,'#0f766e','#d8a882','laugh'))
o+=P('emproof','[ภาพประกอบนิทาน เย็นที่บ้าน โทนส้มม่วง] แฟ้มหลักฐาน ซองหนังสือบอกเลิก ฟลามิงโก',
 [bg('zo3','#ffedd5','#ede9fe','#a8988a'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 112)"><rect x="-34" y="-22" width="36" height="38" rx="3" fill="#c4b5fd" stroke="#6d28d9" stroke-width="2"/><rect x="-30" y="-16" width="28" height="8" fill="#fff"/><text x="-16" y="-10" font-size="5.5" font-weight="900" text-anchor="middle" fill="#6d28d9">หลักฐาน</text><rect x="6" y="-12" width="30" height="22" rx="2" fill="#fff" stroke="#ea580c" stroke-width="2"/><path d="M6 -12l15 12 15 -12" stroke="#ea580c" fill="none" stroke-width="2"/></g>', FLAMINGO(96,118,.72),
  FLOOR('#3b0764',.06), vignette('zo3')]+person('W',292,'#7c3aed','#e8b896','firm'))
open('/home/claude/work/s746.js','w').write(o)
