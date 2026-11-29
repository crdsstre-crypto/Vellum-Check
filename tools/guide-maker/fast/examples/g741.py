import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('dfsilk','[ภาพประกอบนิทาน เช้าที่ร้านตัดชุด โทนม่วงทอง] หุ่นชุดว่าง ป้ายผ้าหาย',
 [bg('jj1','#ede9fe','#fef3c7','#8a7aa8',wall_tex=False), '<g transform="translate(214 110)"><path d="M0 -30v6M-12 -24h24l6 20 -10 40h-16l-10 -40z" fill="#fff" stroke="#7c3aed" stroke-width="2" stroke-dasharray="4 3"/><path d="M0 36v8M-10 44h20" stroke="#78350f" stroke-width="3"/></g>', '<g transform="translate(126 104)"><rect x="-22" y="-14" width="44" height="28" rx="3" fill="#fde68a" stroke="#a16207"/><text y="-2" font-size="6.5" font-weight="900" text-anchor="middle" fill="#a16207">ผ้าไหม</text><text y="8" font-size="6.5" font-weight="900" text-anchor="middle" fill="#dc2626">หาย!</text></g>',
  FLOOR('#3b0764',.06), DUST(7,741,'#fff',.5), vignette('jj1')]+person('W',318,'#7c3aed','#e8b896','smile'))
o+=P('dfproof','[ภาพประกอบนิทาน บ่ายที่ร้าน โทนแดงครีม] ตาชั่งภาระพิสูจน์ ฝั่งช่างหนัก',
 [bg('jj2','#fee2e2','#fef3c7','#a88a7a'), '<g transform="translate(236 106)"><path d="M0 -28v44M-28 -18l28 -4 28 4" stroke="#b91c1c" stroke-width="3" fill="none"/><path d="M-28 -18l-10 18h20zM28 -14l-10 18h20z" fill="#fecaca" stroke="#b91c1c"/><text x="-28" y="12" font-size="6.5" font-weight="900" text-anchor="middle" fill="#7f1d1d">ช่าง</text><text x="28" y="16" font-size="6.5" font-weight="900" text-anchor="middle" fill="#7f1d1d">ลูกค้า</text></g>', SEAL(130,104,'ต้องพิสูจน์','#b91c1c',-8,60),
  FLOOR('#7f1d1d',.07), vignette('jj2')]+person('M',60,'#dc2626','#d8a882','cry'))
o+=P('dfreceipt','[ภาพประกอบนิทาน เย็นที่เคาน์เตอร์ โทนเขียวชมพู] ใบรับงานลงชื่อ ภาพถ่ายงาน อัลปากา',
 [bg('jj3','#dcfce7','#fce7f3','#8a9a8a'), desk(240,134,100,'#15803d'), DOC(204,104,76,40,'ใบรับงาน',[('ลงชื่อผู้รับ','#15803d')],'#16a34a'), ALPACA(96,122,.72),
  FLOOR('#14532d',.06), vignette('jj3')]+person('W',292,'#16a34a','#e8b896','star'))
open('/home/claude/work/s741.js','w').write(o)
