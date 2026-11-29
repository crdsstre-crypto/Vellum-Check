import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wsfloor','[ภาพประกอบนิทาน เช้าในร้านอาหารตามสั่ง โทนเหลืองส้ม] สลิปเงินเดือน 12 งวด เครื่องคิดเลข',
 [bg('r1','#fef9c3','#ffedd5','#9a8a6a',wall_tex=False), ''.join(f'<rect x="{196+(i%6)*14}" y="{72+(i//6)*20}" width="12" height="16" rx="1.5" fill="#fff" stroke="#ca8a04"/>' for i in range(12)), '<g transform="translate(148 104)"><rect x="-16" y="-22" width="32" height="44" rx="4" fill="#334155"/><rect x="-12" y="-18" width="24" height="10" fill="#bbf7d0"/>'+''.join(f'<rect x="{-12+(i%3)*9}" y="{-4+(i//3)*8}" width="6" height="6" rx="1" fill="#e2e8f0"/>' for i in range(9))+'</g>',
  FLOOR('#713f12',.06), DUST(7,674,'#fff',.5), vignette('r1')]+person('W',318,'#ca8a04','#e8b896','sad'))
o+=P('wscert','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนฟ้าม่วง] หนังสือ 50 ทวิ ปฏิทิน 15 ก.พ.',
 [bg('r2','#e0e7ff','#e0f2fe','#7a7aa8'), TAXCERT(240,96,'#4338ca','50 ทวิ','เงินเดือน'), CALGRID(140,90,'กุมภาพันธ์',{15:'#dc2626'},None,'#4338ca',62),
  FLOOR('#312e81',.07), vignette('r2')]+person('M',60,'#4f46e5','#d8a882','shock'))
o+=P('wsconsult','[ภาพประกอบนิทาน เย็นที่ร้าน โทนเขียวพีช] วิดีโอคอลเชฟต่างชาติ ป้าย 15% ม้าลาย',
 [bg('r3','#dcfce7','#ffedd5','#8a9a7a'), desk(240,134,100,'#15803d'), '<g transform="translate(248 92)"><rect x="-28" y="-20" width="56" height="36" rx="3" fill="#1e293b"/><rect x="-24" y="-16" width="48" height="28" fill="#bbf7d0"/><circle cy="-4" r="6" fill="#fde68a"/><rect x="-6" y="-14" width="12" height="5" fill="#fff"/></g>', '<g transform="translate(296 118)"><circle r="12" fill="#fff" stroke="#15803d" stroke-width="2.4"/><text y="4" font-size="9" font-weight="900" text-anchor="middle" fill="#15803d">15%</text></g>', DUCKLING(96,124,.72),
  FLOOR('#14532d',.06), vignette('r3')]+person('W',292,'#16a34a','#e8b896','think'))
open('/home/claude/work/s674.js','w').write(o)
