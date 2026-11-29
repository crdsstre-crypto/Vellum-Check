import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ccwatch','[ภาพประกอบนิทาน เช้าที่ร้านนาฬิกา โทนน้ำเงินทอง] ป้ายเลิกกิจการ วง 15 วัน นาฬิกาแขวน',
 [bg('j1','#dbeafe','#fef9c3','#7a8aa8',wall_tex=False), '<g transform="translate(150 96)"><circle r="20" fill="#fff" stroke="#1d4ed8" stroke-width="4"/><path d="M0 0v-12M0 0l9 5" stroke="#1d4ed8" stroke-width="3"/></g>', DOC(244,82,82,40,'แจ้งเลิกบริษัท',[('ผู้ชำระบัญชี+ผู้จัดการ','#1d4ed8')],'#2563eb'), DAYRING(290,126,'15','วัน',.5,'#1d4ed8',16),
  FLOOR('#1e3a8a',.06), DUST(7,691,'#fff',.5), vignette('j1')]+person('W',318,'#1d4ed8','#e8b896','wink'))
o+=P('ccmerge','[ภาพประกอบนิทาน บ่ายที่สำนักงาน โทนม่วงส้ม] สองบริษัทรวมเป็นหนึ่ง ลูกศรรวม',
 [bg('j2','#f3e8ff','#ffedd5','#9a7a8a'), '<g transform="translate(236 98)"><rect x="-56" y="-26" width="34" height="22" rx="3" fill="#ddd6fe" stroke="#7c3aed"/><text x="-39" y="-12" font-size="6.5" font-weight="900" text-anchor="middle" fill="#6d28d9">บริษัท A</text><rect x="-56" y="8" width="34" height="22" rx="3" fill="#ddd6fe" stroke="#7c3aed"/><text x="-39" y="22" font-size="6.5" font-weight="900" text-anchor="middle" fill="#6d28d9">บริษัท B</text><path d="M-20 -14q20 0 24 14M-20 18q20 0 24 -14" stroke="#7c3aed" stroke-width="2.4" fill="none"/><rect x="8" y="-14" width="44" height="28" rx="4" fill="#7c3aed"/><text x="30" y="4" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">บริษัทใหม่</text></g>',
  FLOOR('#3b0764',.07), vignette('j2')]+person('M',60,'#7c3aed','#d8a882','firm'))
o+=P('ccstock','[ภาพประกอบนิทาน เย็นที่ห้องสต็อก โทนเขียวเหลือง] ตู้นาฬิกา ป้ายราคาตลาดวันเลิก นกแก้ว',
 [bg('j3','#ecfccb','#fef9c3','#8a9a6a'), desk(240,134,100,'#4d7c0f'), '<g transform="translate(236 90)"><rect x="-36" y="-22" width="72" height="40" rx="3" fill="#fff" stroke="#4d7c0f" stroke-width="2"/>'+''.join(f'<circle cx="{-24+i*16}" cy="-4" r="6" fill="#fef9c3" stroke="#a16207" stroke-width="1.6"/>' for i in range(4))+'</g>', PRICETAG(296,116,'ตลาด','วันเลิก','#4d7c0f'), LIONCUB(96,122,.75),
  FLOOR('#365314',.06), vignette('j3')]+person('W',292,'#65a30d','#e8b896','hmm'))
open('/home/claude/work/s691.js','w').write(o)
