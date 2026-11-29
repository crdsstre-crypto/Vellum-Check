import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('mpsplit','[ภาพประกอบนิทาน เช้าที่ลานวัด โทนทองครีม] เส้นแบ่งเวลา ก่อนบวช กับ หลังบวช',
 [bg('zb4','#fef3c7','#fef9c3','#a8987a',wall_tex=False), '<g transform="translate(214 104)"><path d="M-44 6h88" stroke="#a16207" stroke-width="3"/><circle cx="0" cy="6" r="6" fill="#f97316"/><text y="-4" font-size="6" font-weight="900" text-anchor="middle" fill="#c2410c">วันบวช</text><rect x="-44" y="12" width="38" height="20" rx="3" fill="#dcfce7" stroke="#15803d"/><text x="-25" y="20" font-size="5" font-weight="900" text-anchor="middle" fill="#15803d">ก่อนบวช</text><text x="-25" y="28" font-size="5" font-weight="900" text-anchor="middle" fill="#15803d">→ ทายาท</text><rect x="6" y="12" width="38" height="20" rx="3" fill="#ffedd5" stroke="#c2410c"/><text x="25" y="20" font-size="5" font-weight="900" text-anchor="middle" fill="#c2410c">หลังบวช</text><text x="25" y="28" font-size="5" font-weight="900" text-anchor="middle" fill="#c2410c">→ วัด</text></g>', '<g transform="translate(128 102)"><path d="M-22 18h44l-4 -8h-36z" fill="#d6a06a"/><path d="M-16 10v-14h32v14" fill="#fde68a" stroke="#a16207"/><path d="M-22 -4l22 -18 22 18z" fill="#c2410c"/><path d="M0 -22v-8" stroke="#f59e0b" stroke-width="2"/></g>',
  FLOOR('#78350f',.06), DUST(7,773,'#fff',.5), vignette('zb4')]+person('W',318,'#a16207','#e8b896','cry'))
o+=P('mpheir','[ภาพประกอบนิทาน บ่ายในกุฏิ โทนฟ้าม่วง] บาตร พินัยกรรมของแม่ระบุพระลูกชาย',
 [bg('zb5','#e0f2fe','#ede9fe','#7a8aa8'), DOC(236,104,82,44,'พินัยกรรมแม่',[('ยกให้ พระลูกชาย','#4f46e5'),('รับได้ ✓','#15803d')],'#6366f1'), '<g transform="translate(128 108)"><ellipse rx="18" ry="14" fill="#1f2937"/><ellipse cy="-8" rx="18" ry="5" fill="#374151"/><path d="M-18 -8q18 -14 36 0" stroke="#f97316" stroke-width="3" fill="none"/><path d="M-22 14h44" stroke="#a16207" stroke-width="3"/></g>',
  FLOOR('#312e81',.07), vignette('zb5')]+person('M',60,'#4f46e5','#d8a882','star'))
o+=P('mpbook','[ภาพประกอบนิทาน เย็นที่บ้านญาติ โทนเขียวชมพู] สมุดบัญชีแยกสองช่วง ลูกสิงโต',
 [bg('zb6','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'แยกทรัพย์',['ที่ดิน 2550 → ทายาท','บ้าน 2552 → ทายาท','เงินถวาย → วัด'],'#15803d',82,-2,1,11), LIONCUB(96,122,.7),
  FLOOR('#14532d',.06), vignette('zb6')]+person('W',292,'#16a34a','#e8b896','laugh'))
open('/home/claude/work/s773.js','w').write(o)
