import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('chshop','[ภาพประกอบนิทาน เช้าที่ร้านเครื่องเขียน โทนเหลืองฟ้า] แบบครึ่งปี ปฏิทินสิงหาคม',
 [bg('g1','#fef9c3','#e0f2fe','#9a8a7a',wall_tex=False), CALGRID(150,88,'สิงหาคม',{31:'#dc2626'},None,'#ca8a04',62), DOC(244,82,82,40,'แบบครึ่งปี',[('กึ่งหนึ่งของประมาณการ','#a16207')],'#ca8a04'),
  FLOOR('#713f12',.06), DUST(7,688,'#fff',.5), vignette('g1')]+person('W',318,'#ca8a04','#e8b896','smile'))
o+=P('chestimate','[ภาพประกอบนิทาน บ่ายที่ห้องบัญชี โทนแดงชมพู] แท่งกำไรจริงสูงกว่าประมาณการ ป้าย +20%',
 [bg('g2','#fee2e2','#fce7f3','#a87a7a'), '<g transform="translate(236 116)"><rect x="-30" y="-24" width="20" height="24" fill="#fda4af"/><text x="-20" y="10" font-size="6.5" font-weight="900" text-anchor="middle" fill="#9f1239">ประมาณ</text><rect x="10" y="-52" width="20" height="52" fill="#e11d48"/><text x="20" y="10" font-size="6.5" font-weight="900" text-anchor="middle" fill="#9f1239">จริง</text><path d="M-34 -32h68" stroke="#7f1d1d" stroke-dasharray="3 2"/></g>', FINESLIP(146,96,'+20%','#be123c'),
  FLOOR('#881337',.07), vignette('g2')]+person('M',60,'#e11d48','#d8a882','cry'))
o+=P('chaudit','[ภาพประกอบนิทาน เย็นที่โต๊ะผู้สอบบัญชี โทนเขียวมิ้นต์] งบดุลรับรอง วง 150 วัน นกแก้ว',
 [bg('g3','#ccfbf1','#dcfce7','#6a9a8a'), desk(240,134,100,'#0f766e'), BALSHEET(240,90,'#0f766e','งบดุล'), DAYRING(298,118,'150','วัน',.4,'#0f766e',16), OTTER(96,124,.72),
  FLOOR('#134e4a',.06), vignette('g3')]+person('W',292,'#0d9488','#e8b896','shock'))
open('/home/claude/work/s688.js','w').write(o)
