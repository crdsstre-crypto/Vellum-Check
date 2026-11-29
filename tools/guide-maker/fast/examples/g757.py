import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lccentral','[ภาพประกอบนิทาน เช้าหน้าป้ายศาล โทนฟ้าเขียว] แผนที่ 6 จังหวัดเขตศาลแรงงานกลาง',
 [bg('zf1','#e0f2fe','#dcfce7','#7a9a9a',wall_tex=False), '<g transform="translate(214 104)"><path d="M-30 -28q16 -6 26 4q8 10 2 22q-4 10 6 18q-10 12 -22 4q-14 -8 -14 -24q0 -16 2 -24z" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><circle cx="-12" cy="-6" r="6" fill="#0284c7"/><text x="-12" y="-4" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">กลาง</text><circle cx="4" cy="16" r="4" fill="#f59e0b"/><text x="26" y="-20" font-size="5.5" font-weight="900" fill="#0369a1">6 จังหวัด</text></g>', LETTER(98,70,'ศาลแรงงานกลาง',['กรุงเทพฯ','สมุทรปราการ','สมุทรสาคร','นครปฐม','นนทบุรี','ปทุมธานี'],'#0284c7',62,-2,1,9),
  FLOOR('#0c4a6e',.06), DUST(7,757,'#fff',.5), vignette('zf1')]+person('W',318,'#0284c7','#e8b896','star'))
o+=P('lchome','[ภาพประกอบนิทาน บ่ายที่บ้านต่างจังหวัด โทนเหลืองส้ม] คำขอฟ้องศาลใกล้บ้าน ลูกศรจากโรงงานถึงบ้าน',
 [bg('zf2','#fef9c3','#ffedd5','#a89a7a'), DOC(236,104,82,44,'คำขอยื่นฟ้อง',[('ภูมิลำเนาโจทก์','#a16207'),('พยานอยู่ที่นี่','#15803d')],'#ca8a04'), '<g transform="translate(126 104)"><rect x="-26" y="-6" width="16" height="16" fill="#94a3b8"/><path d="M-26 -6l8 -8 8 8" fill="#64748b"/><path d="M-8 2q14 -14 26 0" stroke="#ea580c" stroke-width="2.4" fill="none" stroke-dasharray="4 3"/><path d="M16 -2l4 4 -5 2" fill="#ea580c"/><path d="M14 4l8 -8 8 8v10h-16z" fill="#fde68a" stroke="#a16207"/></g>',
  FLOOR('#7c2d12',.07), vignette('zf2')]+person('M',60,'#ea580c','#d8a882','firm'))
o+=P('lcfile','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนม่วงชมพู] เช็กลิสต์ก่อนยื่น ม้าลาย',
 [bg('zf3','#ede9fe','#fce7f3','#8a7aa8'), desk(240,134,100,'#7c3aed'), LETTER(204,98,'ก่อนไปศาล',['ที่อยู่โรงงานจริง','เขตศาล','ภูมิลำเนา'],'#7c3aed',82,-2,1,11), ZEBRA(96,120,.72),
  FLOOR('#3b0764',.06), vignette('zf3')]+person('W',292,'#7c3aed','#e8b896','wink'))
open('/home/claude/work/s757.js','w').write(o)
