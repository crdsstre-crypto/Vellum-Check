import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('taad','[ภาพประกอบนิทาน ค่ำที่หอพัก โทนม่วงเหลือง] โพสต์รับแอดมินทดลองงานฟรี แชตลูกค้าเต็มจอ',
 [bg('zj1x','#ede9fe','#fef9c3','#8a7aa8',wall_tex=False), '<g transform="translate(214 104)"><rect x="-44" y="-30" width="50" height="60" rx="4" fill="#fff" stroke="#7c3aed" stroke-width="2"/><rect x="-44" y="-30" width="50" height="12" fill="#7c3aed"/><text x="-19" y="-21.5" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">รับแอดมิน!</text><text x="-19" y="-6" font-size="5" font-weight="900" text-anchor="middle" fill="#7c3aed">ทดลองฟรี 2 สัปดาห์</text><text x="-19" y="6" font-size="5.5" font-weight="900" text-anchor="middle" fill="#15803d">ผ่านได้ 12,000</text>'+''.join(f'<rect x="14" y="{-26+i*12}" width="30" height="9" rx="4" fill="{["#e0f2fe","#fce7f3"][i%2]}"/>' for i in range(5))+'</g>', SEAL(128,104,'ทำงานฟรี?','#7c3aed',-8,48),
  FLOOR('#3b0764',.07), DUST(7,840,'#fff',.5), vignette('zj1x')]+person('W',318,'#7c3aed','#e8b896','laugh'))
o+=P('tagroup','[ภาพประกอบนิทาน บ่ายที่ห้องสมุด โทนฟ้าเขียว] ตารางผู้เสียหาย 30 คน',
 [bg('zk2x','#e0f2fe','#dcfce7','#7a8aa8'), '<g transform="translate(236 104)">'+''.join(f'<circle cx="{-36+(i%6)*14}" cy="{-20+(i//6)*14}" r="5" fill="{["#f472b6","#60a5fa","#facc15","#a78bfa","#34d399","#fb923c"][i%6]}"/>' for i in range(18))+'<text y="30" font-size="6.5" font-weight="900" text-anchor="middle" fill="#0369a1">ผู้เสียหาย 30+ คน</text></g>', FINESLIP(128,104,'รวมหลักฐาน','#0369a1'),
  FLOOR('#0c4a6e',.07), vignette('zk2x')]+person('M',60,'#0284c7','#d8a882','shock'))
o+=P('tacheck','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนส้มชมพู] เช็กลิสต์สมัครงานออนไลน์ เมียร์แคต',
 [bg('zl3x','#ffedd5','#fce7f3','#a8988a'), desk(240,134,100,'#c2410c'), LETTER(204,98,'สมัครงานออนไลน์',['ทดลองงานมีค่าจ้าง','บริษัทตรวจได้','มีสัญญาจ้าง','ไม่ให้บัญชีเรา'],'#c2410c',86,-2,1,11), MEERKAT(96,118,.75),
  FLOOR('#7c2d12',.06), vignette('zl3x')]+person('W',292,'#ea580c','#e8b896','firm'))
open('/home/claude/work/s840.js','w').write(o)
