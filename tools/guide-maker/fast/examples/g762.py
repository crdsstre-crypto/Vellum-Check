import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sffund','[ภาพประกอบนิทาน เช้าที่สำนักงานประกันสังคม โทนฟ้าเขียว] โหลกองทุนใหญ่ ป้ายไม่ส่งคลัง',
 [bg('zk4','#e0f2fe','#dcfce7','#7a9a9a',wall_tex=False), '<g transform="translate(214 104)"><path d="M-24 -26h48v8q8 4 8 16v26q0 8 -8 8h-48q-8 0 -8 -8v-26q0 -12 8 -16z" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.4"/><rect x="-26" y="-32" width="52" height="8" rx="3" fill="#1d4ed8"/>'+''.join(f'<circle cx="{-16+(i%4)*10}" cy="{18-(i//4)*9}" r="4.5" fill="#facc15" stroke="#a16207"/>' for i in range(10))+'<text y="-8" font-size="6.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">กองทุนประกันสังคม</text></g>', SEAL(128,104,'ไม่ส่งคลัง','#16a34a',-8,52),
  FLOOR('#0c4a6e',.06), DUST(7,762,'#fff',.5), vignette('zk4')]+person('W',318,'#0284c7','#e8b896','cry'))
o+=P('sfthree','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเหลืองส้ม] ลูกศรเงินสามสายจากรัฐ นายจ้าง ลูกจ้าง',
 [bg('zk5','#fef9c3','#ffedd5','#a89a7a'), '<g transform="translate(236 104)">'+''.join(f'<rect x="{-40+i*28}" y="-30" width="24" height="16" rx="3" fill="{c}"/><text x="{-28+i*28}" y="-19" font-size="5.5" font-weight="900" text-anchor="middle" fill="#fff">{t}</text><path d="M{-28+i*28} -14q{14-i*14} 14 {28-i*28-0} 30" stroke="{c}" stroke-width="2.4" fill="none"/>' for i,(c,t) in enumerate([('#1d4ed8','รัฐ'),('#ea580c','นายจ้าง'),('#16a34a','เรา')]))+'<circle cy="22" r="10" fill="#facc15" stroke="#a16207" stroke-width="2"/><text y="25" font-size="7" font-weight="900" text-anchor="middle" fill="#a16207">฿</text></g>', DAYRING(128,104,'3','ฝ่าย',.5,'#ea580c',16),
  FLOOR('#7c2d12',.07), vignette('zk5')]+person('M',60,'#ea580c','#d8a882','smile'))
o+=P('sfspend','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงชมพู] กราฟวงกลม 90/10 ลูกหมู',
 [bg('zk6','#ede9fe','#fce7f3','#8a7aa8'), desk(240,134,100,'#7c3aed'), '<g transform="translate(206 110)"><circle r="20" fill="#c4b5fd"/><path d="M0 0v-20a20 20 0 0 1 11.8 3.8z" fill="#db2777"/><text x="-4" y="6" font-size="7" font-weight="900" text-anchor="middle" fill="#3b0764">90%</text><text x="20" y="-18" font-size="6" font-weight="900" fill="#db2777">≤10%</text><text y="30" font-size="5.5" font-weight="900" text-anchor="middle" fill="#3b0764">ประโยชน์ทดแทน / ค่าบริหาร</text></g>', PIGLET(96,122,.75),
  FLOOR('#3b0764',.06), vignette('zk6')]+person('W',292,'#7c3aed','#e8b896','firm'))
open('/home/claude/work/s762.js','w').write(o)
