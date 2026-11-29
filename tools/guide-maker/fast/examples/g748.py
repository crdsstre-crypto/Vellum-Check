import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('owhospital','[ภาพประกอบนิทาน เช้าที่ห้องฉุกเฉิน โทนฟ้าขาว] เตียงผู้ป่วย กราฟชีพจร พยานสองคน',
 [bg('zq1','#e0f2fe','#f1f5f9','#7a8a9a',wall_tex=False), '<g transform="translate(220 112)"><rect x="-40" y="-6" width="80" height="16" rx="3" fill="#fff" stroke="#64748b" stroke-width="2"/><rect x="-40" y="-14" width="18" height="10" rx="3" fill="#e2e8f0"/><path d="M-36 10v14M36 10v14" stroke="#64748b" stroke-width="3"/><rect x="10" y="-44" width="34" height="24" rx="3" fill="#0f172a"/><path d="M13 -32h6l3 -6 4 12 3 -6h12" stroke="#4ade80" stroke-width="1.6" fill="none"/></g>', '<g transform="translate(128 106)">'+''.join(f'<circle cx="{-10+i*20}" cy="-12" r="6" fill="#e8b896"/><path d="M{-18+i*20} 12q0 -18 8 -18t8 18z" fill="{c}"/>' for i,c in enumerate(['#0284c7','#16a34a']))+'<text y="24" font-size="6.5" font-weight="900" text-anchor="middle" fill="#334155">พยาน 2 คน</text></g>',
  FLOOR('#0c4a6e',.06), DUST(7,748,'#fff',.5), vignette('zq1')]+person('W',318,'#0284c7','#e8b896','think'))
o+=P('owdistrict','[ภาพประกอบนิทาน บ่ายที่ว่าการอำเภอ โทนเหลืองเขียว] ป้ายอำเภอ บันทึกพยาน',
 [bg('zq2','#fef9c3','#dcfce7','#9a9a7a'), DOC(236,104,82,44,'บันทึกพยาน',[('วัน เวลา สถานที่','#15803d'),('ข้อความที่สั่ง','#a16207')],'#16a34a'), '<g transform="translate(128 102)"><rect x="-26" y="-22" width="52" height="16" rx="3" fill="#15803d"/><text y="-11" font-size="8" font-weight="900" text-anchor="middle" fill="#fff">อำเภอ</text><path d="M-20 -6v30M20 -6v30" stroke="#78350f" stroke-width="4"/></g>',
  FLOOR('#14532d',.07), vignette('zq2')]+person('M',60,'#16a34a','#d8a882','smile'))
o+=P('owrecover','[ภาพประกอบนิทาน เย็นที่บ้าน โทนพีชม่วง] พินัยกรรมเขียนใหม่ วง 1 เดือน ลูกแกะ',
 [bg('zq3','#ffedd5','#ede9fe','#a8988a'), desk(240,134,100,'#c2410c'), DOC(198,104,64,40,'พินัยกรรม',[('ฉบับเขียน','#c2410c')],'#ea580c'), DAYRING(262,104,'1','เดือน',.5,'#c2410c',16), LAMB(96,122,.75),
  FLOOR('#7c2d12',.06), vignette('zq3')]+person('W',292,'#ea580c','#e8b896','relief'))
open('/home/claude/work/s748.js','w').write(o)
