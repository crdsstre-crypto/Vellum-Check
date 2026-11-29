import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('opcourt','[ภาพประกอบนิทาน เช้าที่ศาลแพ่ง โทนฟ้าเหลือง] ลูกโลก ใบแจ้งหนี้ค้างจ่าย',
 [bg('zj1','#e0f2fe','#fef9c3','#7a8aa8',wall_tex=False), DOC(214,104,82,44,'Invoice #0412',[('THB 90,000','#dc2626'),('ค้าง 60 วัน','#a16207')],'#0284c7'), '<g transform="translate(128 104)"><circle r="18" fill="#bae6fd" stroke="#0369a1" stroke-width="2.4"/><path d="M-18 0h36M0 -18q-10 18 0 36M0 -18q10 18 0 36" stroke="#0369a1" stroke-width="1.6" fill="none"/><path d="M-10 -8q4 -4 8 0q-2 6 -8 4zM4 4q6 -2 8 4q-6 4 -8 -4z" fill="#22c55e"/><path d="M-6 22h12l2 6h-16z" fill="#78350f"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,761,'#fff',.5), vignette('zj1')]+person('W',318,'#0284c7','#e8b896','wink'))
o+=P('opmail','[ภาพประกอบนิทาน บ่ายที่ไปรษณีย์ โทนชมพูม่วง] ซองหมายเรียกบินข้ามทะเลไปตึกต่างประเทศ',
 [bg('zj2','#fce7f3','#ede9fe','#a88a9a'), '<g transform="translate(236 104)"><path d="M-44 18q22 -8 44 0t44 0" stroke="#38bdf8" stroke-width="3" fill="none"/><rect x="18" y="-26" width="22" height="42" fill="#c7d2fe" stroke="#4f46e5" stroke-width="2"/>'+''.join(f'<rect x="{22+(i%2)*9}" y="{-22+(i//2)*9}" width="5" height="5" fill="#fff"/>' for i in range(8))+'<g transform="translate(-20 -12) rotate(-12)"><rect x="-14" y="-9" width="28" height="18" rx="2" fill="#fff" stroke="#be185d" stroke-width="2"/><path d="M-14 -9l14 10 14 -10" stroke="#be185d" fill="none" stroke-width="2"/></g><path d="M-6 -16q10 -6 20 0" stroke="#be185d" stroke-width="1.6" fill="none" stroke-dasharray="3 2"/></g>', SEAL(128,104,'ส่งต่างประเทศ','#be185d',-8,60),
  FLOOR('#831843',.07), vignette('zj2')]+person('M',60,'#db2777','#d8a882','laugh'))
o+=P('opprep','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนเขียวครีม] แฟ้มสัญญา อีเมลรับงาน งบค่าแปล นกพัฟฟิน',
 [bg('zj3','#dcfce7','#fef3c7','#8a9a7a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ก่อนฟ้อง',['ที่อยู่บริษัท','อีเมลรับงาน','ใบแจ้งหนี้','ค่าแปล'],'#15803d',80,-2,1,11), PUFFIN(96,118,.85),
  FLOOR('#14532d',.06), vignette('zj3')]+person('W',292,'#16a34a','#e8b896','smile'))
open('/home/claude/work/s761.js','w').write(o)
