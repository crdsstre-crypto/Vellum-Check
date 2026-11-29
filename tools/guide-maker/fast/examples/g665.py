import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vicustoms','[ภาพประกอบนิทาน เช้าที่ท่าเรือ โทนฟ้าน้ำทะเล] ตู้คอนเทนเนอร์ ด่านศุลกากร',
 [bg('i1','#cffafe','#e0f2fe','#6a9aa8',wall_tex=False), CONTAINER(236,104,'#0e7490','IMPORT'), DOC(142,88,70,36,'ใบขนสินค้า',[('VAT+อากร','#0e7490')],'#0891b2'),
  WINDLINES(120,130,'#67e8f9'), FLOOR('#164e63',.06), DUST(7,665,'#fff',.5), vignette('i1')]+person('W',318,'#0891b2','#e8b896','wink'))
o+=P('vibonded','[ภาพประกอบนิทาน บ่ายหน้าคลังทัณฑ์บน โทนส้มเทา] ประตูคลัง ลังโคมไฟออกจากคลัง',
 [bg('i2','#ffedd5','#e2e8f0','#9a8a7a'), '<g transform="translate(240 104)"><rect x="-44" y="-36" width="88" height="62" fill="#94a3b8" stroke="#475569" stroke-width="2"/><path d="M-50 -36l50 -16 50 16z" fill="#64748b"/><rect x="-20" y="-6" width="40" height="32" fill="#334155"/><text y="-18" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">คลังทัณฑ์บน</text></g>',
  ''.join(f'<g transform="translate({132+i*22} {120-i*6})"><rect x="-10" y="-9" width="20" height="18" rx="2" fill="#d6a76a" stroke="#92400e"/><circle cy="-2" r="4" fill="#fde047"/></g>' for i in range(2)), FLOOR('#7c2d12',.07), vignette('i2')]+person('M',60,'#ea580c','#d8a882','shock'))
o+=P('viresale','[ภาพประกอบนิทาน เย็นที่ร้านของแต่งบ้าน โทนเหลืองชมพู] โคมไฟแขวน ใบโอนสินค้า หนูน้อย',
 [bg('i3','#fef9c3','#fce7f3','#9a8a7a'), desk(240,134,100,'#be185d'), ''.join(f'<g transform="translate({214+i*30} 70)"><path d="M0 -20v12" stroke="#475569"/><path d="M-10 4q10 -18 20 0z" fill="{["#f9a8d4","#fde68a","#a5f3fc"][i]}" stroke="#be185d"/><circle cy="7" r="3" fill="#fef08a"/></g>' for i in range(3)), DOC(250,104,74,30,'โอนกรรมสิทธิ์',[],'#db2777'), RACCOON(96,124,.72),
  CHIP(160,84,'ผู้รับโอนเสีย','#be185d'), FLOOR('#831843',.06), vignette('i3')]+person('W',292,'#db2777','#e8b896','smile'))
open('/home/claude/work/s665.js','w').write(o)
