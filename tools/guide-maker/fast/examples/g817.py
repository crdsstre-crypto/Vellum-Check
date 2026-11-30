import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wrbook','[ภาพประกอบนิทาน เช้าที่ร้านอาหาร โทนครีมเขียว] สมุดข้อบังคับ 8 หมวด นาฬิกาตอกบัตร',
 [bg('za1x','#fef3c7','#dcfce7','#a8987a',wall_tex=False), DOC(214,104,84,48,'ข้อบังคับการทำงาน',[('เวลา วันหยุด การลา','#15803d'),('วินัยและโทษ','#b91c1c')],'#16a34a'), '<g transform="translate(128 104)"><rect x="-16" y="-24" width="32" height="44" rx="4" fill="#64748b"/><rect x="-11" y="-18" width="22" height="10" rx="2" fill="#bbf7d0"/><text y="-10" font-size="6.5" font-weight="900" text-anchor="middle" fill="#15803d">08:05</text><rect x="-8" y="0" width="16" height="14" rx="1" fill="#fff"/></g>',
  FLOOR('#14532d',.06), DUST(7,817,'#fff',.5), vignette('za1x')]+person('W',318,'#16a34a','#e8b896','star'))
o+=P('wrline','[ภาพประกอบนิทาน ค่ำที่บ้าน โทนเขียวม่วง] แชตกลุ่ม ระเบียบใหม่ หัก 200',
 [bg('za2x','#dcfce7','#ede9fe','#8a9a8a'), CHAT(198,62,[('l','ระเบียบใหม่ สาย 5 นาที'),('l','หักครั้งละ 200 เริ่มพรุ่งนี้'),('r','ขอสำเนาข้อบังคับครับ')],84,92,'#16a34a'), '<g transform="translate(128 106)"><circle r="16" fill="#fecaca" stroke="#dc2626" stroke-width="2.4"/><text y="5" font-size="11" font-weight="900" text-anchor="middle" fill="#dc2626">-200</text></g>',
  FLOOR('#3b0764',.07), vignette('za2x')]+person('M',60,'#7c3aed','#d8a882','sad'))
o+=P('wrcalm','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนฟ้าส้ม] เช็กลิสต์รับมือ แพะน้อย',
 [bg('za3x','#e0f2fe','#ffedd5','#7a8aa8'), desk(240,134,100,'#0369a1'), LETTER(204,98,'รับมือ',['แคปไลน์','ขอสำเนาข้อบังคับ','เก็บสลิปที่ถูกหัก'],'#0369a1',82,-2,1,11), GOAT(96,118,.7),
  FLOOR('#0c4a6e',.06), vignette('za3x')]+person('W',292,'#0284c7','#e8b896','relief'))
open('/home/claude/work/s817.js','w').write(o)
