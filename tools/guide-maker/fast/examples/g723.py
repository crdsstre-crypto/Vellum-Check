import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('iccomp','[ภาพประกอบนิทาน เช้าที่โต๊ะผู้รับประโยชน์ โทนฟ้าชมพู] แฟ้มกรมธรรม์ ซองร้องเรียนถึงนายทะเบียน',
 [bg('pp1','#e0f2fe','#fce7f3','#7a8aa8',wall_tex=False), DOC(214,108,80,40,'ข้อร้องเรียน',[('ถึงนายทะเบียน','#0369a1')],'#0284c7'), '<g transform="translate(128 104)"><rect x="-16" y="-20" width="32" height="40" rx="2" fill="#fff" stroke="#be185d" stroke-width="2"/><text y="-6" font-size="6" font-weight="900" text-anchor="middle" fill="#be185d">กรมธรรม์</text><text y="6" font-size="7" font-weight="900" text-anchor="middle" fill="#be185d">500K</text></g>',
  FLOOR('#0c4a6e',.06), DUST(7,723,'#fff',.5), vignette('pp1')]+person('W',318,'#0284c7','#e8b896','wink'))
o+=P('ichours','[ภาพประกอบนิทาน บ่ายหน้าบริษัทประกัน โทนเขียวครีม] ป้ายเวลาเปิดทำการ ใบรับเรื่องประทับตรา',
 [bg('pp2','#dcfce7','#fef3c7','#8a9a7a'), '<g transform="translate(236 96)"><rect x="-34" y="-26" width="68" height="48" rx="4" fill="#fff" stroke="#15803d" stroke-width="2"/><text y="-12" font-size="7" font-weight="900" text-anchor="middle" fill="#15803d">เวลาทำการ</text><text y="2" font-size="7" font-weight="900" text-anchor="middle" fill="#334155">จ.–ศ.</text><text y="14" font-size="7" font-weight="900" text-anchor="middle" fill="#334155">08:30–16:30</text></g>', SEAL(136,104,'รับเรื่องแล้ว','#15803d',-8,62),
  FLOOR('#14532d',.07), vignette('pp2')]+person('M',60,'#16a34a','#d8a882','shock'))
o+=P('icfin','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนม่วงเหลือง] กราฟฐานะการเงินบริษัท แว่นขยาย แรคคูน',
 [bg('pp3','#ede9fe','#fef9c3','#8a7aa8'), desk(240,134,100,'#6d28d9'), '<g transform="translate(206 112)"><rect x="-34" y="-22" width="68" height="40" rx="3" fill="#fff" stroke="#6d28d9" stroke-width="2"/><path d="M-26 10l12 -8 10 4 12 -12 14 4" stroke="#6d28d9" stroke-width="2.4" fill="none"/><circle cx="20" cy="-8" r="7" fill="none" stroke="#a16207" stroke-width="2.4"/><path d="M25 -3l6 6" stroke="#a16207" stroke-width="3"/></g>', RACCOON(96,122,.75),
  FLOOR('#3b0764',.06), vignette('pp3')]+person('W',292,'#7c3aed','#e8b896','sleepy'))
open('/home/claude/work/s723.js','w').write(o)
