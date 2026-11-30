import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sgboard','[ภาพประกอบนิทาน เช้าที่โรงงาน โทนฟ้าเหลือง] บอร์ดประกาศวันหยุดประจำปี 13 วัน',
 [bg('zl1x','#e0f2fe','#fef9c3','#7a8aa8',wall_tex=False), DOC(214,104,84,46,'ประกาศวันหยุด 2569',[('13 วัน รวมวันแรงงาน','#0369a1'),('13–15 เม.ย. สงกรานต์','#c2410c')],'#0284c7'), '<g transform="translate(128 108)"><path d="M-14 -14q14 -18 28 0v16q-14 10 -28 0z" fill="#38bdf8" opacity=".85"/><path d="M-6 -24q6 -8 12 0" stroke="#0ea5e9" stroke-width="2" fill="none"/>'+''.join(f'<circle cx="{-10+i*10}" cy="{-30-i%2*6}" r="2.4" fill="#7dd3fc"/>' for i in range(3))+'</g>',
  FLOOR('#0c4a6e',.06), DUST(7,802,'#fff',.5), vignette('zl1x')]+person('W',318,'#0284c7','#e8b896','hmm'))
o+=P('sgsunday','[ภาพประกอบนิทาน บ่ายที่บ้าน โทนส้มชมพู] ปฏิทิน 13 เม.ย. ตรงวันอาทิตย์ ลูกศรไปวันชดเชย',
 [bg('zl2x','#ffedd5','#fce7f3','#a8887a'), CALGRID(236,92,'เมษายน',{13:'#dc2626',16:'#16a34a'},None,'#c2410c',74), SEAL(128,104,'หยุดชดเชย','#c2410c',-8,52),
  FLOOR('#7c2d12',.07), vignette('zl2x')]+person('M',60,'#ea580c','#d8a882','firm'))
o+=P('sgcheck','[ภาพประกอบนิทาน เย็นที่ห้อง โทนเขียวม่วง] เช็กลิสต์หลักฐาน นกทูแคน',
 [bg('zl3x','#dcfce7','#ede9fe','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'หลักฐาน',['ประกาศวันหยุด','ตารางกะ','สลิป เม.ย.','บันทึกเวลา'],'#15803d',84,-2,1,11), TOUCAN(96,118,.8),
  FLOOR('#14532d',.06), vignette('zl3x')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s802.js','w').write(o)
