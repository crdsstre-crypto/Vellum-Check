import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('ecflyer','[ภาพประกอบนิทาน เช้าที่โรงงานอาหารแช่แข็ง โทนฟ้าแดง] ใบปลิวหัวจดหมายชื่อสภา มีกากบาท',
 [bg('tt1','#e0f2fe','#fee2e2','#7a8aa8',wall_tex=False), '<g transform="translate(214 110)"><rect x="-30" y="-28" width="60" height="52" rx="2" fill="#fff" stroke="#0369a1" stroke-width="2"/><rect x="-30" y="-28" width="60" height="12" fill="#0369a1"/><text y="-19" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">สภาองค์การลูกจ้าง?</text>'+''.join(f'<rect x="-24" y="{-10+i*8}" width="{48-i*6}" height="3" fill="#bae6fd"/>' for i in range(4))+'<path d="M-30 -28l60 52M30 -28l-60 52" stroke="#dc2626" stroke-width="3" opacity=".8"/></g>', SEAL(128,104,'ต้องจดก่อน','#dc2626',-8,60),
  FLOOR('#0c4a6e',.06), DUST(7,727,'#fff',.5), vignette('tt1')]+person('W',318,'#0284c7','#e8b896','wink'))
o+=P('ecstate','[ภาพประกอบนิทาน บ่ายที่ห้องประชุม โทนเหลืองเขียว] วงสหพันธ์รัฐวิสาหกิจเชื่อมเข้าสภา',
 [bg('tt2','#fef9c3','#dcfce7','#9a9a8a'), '<g transform="translate(236 102)"><circle r="14" fill="#15803d"/><text y="3" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fff">สภาฯ</text><circle cx="-36" cy="-14" r="11" fill="#bbf7d0" stroke="#15803d"/><text x="-36" y="-12" font-size="5.5" font-weight="900" text-anchor="middle" fill="#15803d">สหภาพ</text><circle cx="36" cy="-14" r="11" fill="#fde68a" stroke="#a16207"/><text x="36" y="-12" font-size="5.5" font-weight="900" text-anchor="middle" fill="#a16207">รสก.</text><path d="M-26 -8l14 6M26 -8l-14 6" stroke="#334155" stroke-width="2"/></g>',
  FLOOR('#14532d',.07), vignette('tt2')]+person('M',60,'#16a34a','#d8a882','firm'))
o+=P('ecfix','[ภาพประกอบนิทาน เย็นที่โต๊ะเลขากลุ่ม โทนม่วงพีช] ป้ายชื่อเครือข่ายใหม่ เช็กลิสต์ ลูกเสือ',
 [bg('tt3','#ede9fe','#ffedd5','#8a7aa8'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 112)"><rect x="-36" y="-14" width="72" height="22" rx="4" fill="#fff" stroke="#7c3aed" stroke-width="2"/><text y="1" font-size="6.5" font-weight="900" text-anchor="middle" fill="#7c3aed">เครือข่ายพนักงาน</text></g>', TIGERCUB(96,120,.9),
  FLOOR('#3b0764',.06), vignette('tt3')]+person('W',292,'#7c3aed','#e8b896','laugh'))
open('/home/claude/work/s727.js','w').write(o)
