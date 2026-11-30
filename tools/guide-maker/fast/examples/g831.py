import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cnphone','[ภาพประกอบนิทาน ค่ำในครัวที่ต่อเติมค้าง โทนเทาส้ม] ข้อความเลิกสัญญาที่ส่งไปแล้ว',
 [bg('zo1x','#e2e8f0','#ffedd5','#7a8a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-26" y="-34" width="52" height="68" rx="7" fill="#0f172a"/><rect x="-22" y="-28" width="44" height="56" rx="3" fill="#f1f5f9"/><rect x="-14" y="-18" width="32" height="14" rx="6" fill="#dc2626"/><text x="2" y="-9" font-size="5.5" font-weight="900" text-anchor="middle" fill="#fff">เลิกสัญญา!</text><text x="14" y="2" font-size="4.5" text-anchor="end" fill="#64748b">ส่งแล้ว 23:48</text><path d="M-16 14h12M-16 20h20" stroke="#cbd5e1" stroke-width="2"/></g>', SEAL(128,104,'ถอนไม่ได้','#475569',-8,46),
  FLOOR('#1e293b',.07), DUST(7,831,'#fff',.5), vignette('zo1x')]+person('W',318,'#475569','#e8b896','sleepy'))
o+=P('cntalk','[ภาพประกอบนิทาน บ่ายหน้าบ้าน โทนเขียวเหลือง] บันทึกตกลงใหม่ งานที่เหลือ',
 [bg('zo2x','#dcfce7','#fef9c3','#8a9a7a'), DOC(236,104,84,46,'บันทึกตกลงใหม่',[('งานที่เหลือ+ราคา','#15803d'),('เสร็จ 20 ธ.ค.','#a16207')],'#16a34a'), '<g transform="translate(128 108)"><rect x="-22" y="-6" width="44" height="22" fill="#e7b98a" stroke="#92400e"/><path d="M-22 -6l22 -14 22 14" fill="#fca5a5" stroke="#b91c1c"/><rect x="-6" y="2" width="12" height="14" fill="#fff"/></g>',
  FLOOR('#14532d',.07), vignette('zo2x')]+person('M',60,'#16a34a','#d8a882','sad'))
o+=P('cnpause','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนฟ้าชมพู] เช็กลิสต์ก่อนบอกเลิก ลูกสิงโต',
 [bg('zo3x','#e0f2fe','#fce7f3','#7a8aa8'), desk(240,134,100,'#0369a1'), LETTER(204,98,'ก่อนบอกเลิก',['มีสิทธิเลิกไหม','บอกให้แก้แล้วหรือยัง','ใจเย็นค่อยส่ง'],'#0369a1',84,-2,1,11), LIONCUB(96,120,.7),
  FLOOR('#0c4a6e',.06), vignette('zo3x')]+person('W',292,'#0284c7','#e8b896','smile'))
open('/home/claude/work/s831.js','w').write(o)
