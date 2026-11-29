import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('bbbike','[ภาพประกอบนิทาน เช้าที่ร้านอะไหล่จักรยาน โทนเหลืองน้ำเงิน] สองซองสิทธิ ประกันสังคม+ค่าชดเชย',
 [bg('w1','#fef9c3','#dbeafe','#9a9a8a',wall_tex=False), '<g transform="translate(214 108)"><rect x="-40" y="-18" width="36" height="28" rx="3" fill="#bfdbfe" stroke="#1d4ed8"/><text x="-22" y="0" font-size="6.5" font-weight="900" text-anchor="middle" fill="#1d4ed8">ประกันสังคม</text><text y="0" font-size="12" font-weight="900" text-anchor="middle" fill="#334155">+</text><rect x="4" y="-18" width="36" height="28" rx="3" fill="#fde68a" stroke="#a16207"/><text x="22" y="0" font-size="6.5" font-weight="900" text-anchor="middle" fill="#a16207">ค่าชดเชย</text></g>', '<g transform="translate(126 110)"><circle cx="-10" r="9" fill="none" stroke="#334155" stroke-width="2.4"/><circle cx="12" r="9" fill="none" stroke="#334155" stroke-width="2.4"/><path d="M-10 0l8 -12h10l4 12M-2 -12l2 -4" stroke="#1d4ed8" stroke-width="2.4" fill="none"/></g>',
  FLOOR('#1e3a8a',.06), DUST(7,704,'#fff',.5), vignette('w1')]+person('W',318,'#1d4ed8','#e8b896','shock'))
o+=P('bbflood','[ภาพประกอบนิทาน บ่ายหน้าร้านน้ำท่วม โทนฟ้าเทา] ระดับน้ำ ปฏิทินเลื่อน',
 [bg('w2','#e0f2fe','#e2e8f0','#7a8a9a'), '<rect x="0" y="118" width="380" height="40" fill="#60a5fa" opacity=".35"/><path d="M0 118q20 -6 40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0" stroke="#3b82f6" stroke-width="2" fill="none"/>', DOC(236,82,82,40,'ประกาศขยายเวลา',[('รัฐมนตรี + ครม.','#1d4ed8')],'#2563eb'),
  FLOOR('#1e3a8a',.07), vignette('w2')]+person('M',60,'#2563eb','#d8a882','wink'))
o+=P('bbcheck','[ภาพประกอบนิทาน เย็นที่โต๊ะบัญชี โทนเขียวส้ม] เช็กลิสต์เลิกจ้าง 4 ข้อ ลูกแมวน้ำ',
 [bg('w3','#dcfce7','#ffedd5','#8a9a7a'), desk(240,134,100,'#15803d'), '<g transform="translate(206 110)"><rect x="-36" y="-24" width="72" height="48" rx="3" fill="#fff" stroke="#15803d" stroke-width="2"/>'+''.join(f'<rect x="-30" y="{-18+i*11}" width="7" height="7" rx="1.5" fill="#bbf7d0" stroke="#15803d"/><path d="M-29 {-14+i*11}l2 2 4 -5" stroke="#15803d" stroke-width="1.6" fill="none"/><rect x="-18" y="{-16+i*11}" width="{44-i*6}" height="4" rx="2" fill="#86efac"/>' for i in range(4))+'</g>', BEAVER(98,122,.75),
  FLOOR('#14532d',.06), vignette('w3')]+person('W',292,'#16a34a','#e8b896','smile'))
open('/home/claude/work/s704.js','w').write(o)
