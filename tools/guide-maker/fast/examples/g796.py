import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('mmunload','[ภาพประกอบนิทาน เช้าหน้าบ้านใหม่ โทนฟ้าส้ม] รถขนของ ตู้กระจกแตก ทีวีจอร้าว',
 [bg('zj7','#e0f2fe','#ffedd5','#7a8aa8',wall_tex=False), '<g transform="translate(214 106)"><rect x="-44" y="-26" width="54" height="38" rx="3" fill="#f8fafc" stroke="#475569" stroke-width="2"/><rect x="10" y="-14" width="26" height="26" rx="3" fill="#0284c7"/><rect x="16" y="-10" width="14" height="10" rx="2" fill="#bae6fd"/><circle cx="-30" cy="14" r="6" fill="#1f2937"/><circle cx="22" cy="14" r="6" fill="#1f2937"/><text x="-17" y="-10" font-size="6" font-weight="900" text-anchor="middle" fill="#475569">ขนย้าย</text></g>', '<g transform="translate(128 104)"><rect x="-22" y="-18" width="30" height="34" rx="2" fill="#bae6fd" stroke="#475569" stroke-width="2"/><path d="M-18 -14l8 10 -4 6 10 8" stroke="#475569" stroke-width="1.4" fill="none"/><rect x="12" y="-10" width="24" height="16" rx="2" fill="#0f172a"/><path d="M14 -8l8 6 -2 4 12 2" stroke="#e2e8f0" stroke-width="1.2" fill="none"/></g>',
  FLOOR('#0c4a6e',.06), DUST(7,796,'#fff',.5), vignette('zj7')]+person('W',318,'#0284c7','#e8b896','shock'))
o+=P('mmslip','[ภาพประกอบนิทาน บ่ายที่โต๊ะ โทนเหลืองชมพู] ใบรับงานตัวเล็กไม่รับผิดชอบ แว่นขยาย',
 [bg('zj8','#fef9c3','#fce7f3','#9a9a7a'), '<g transform="translate(236 104)"><rect x="-34" y="-28" width="60" height="56" rx="2" fill="#fff" stroke="#a16207" stroke-width="2"/><text x="-4" y="-16" font-size="6" font-weight="900" text-anchor="middle" fill="#a16207">ใบรับงาน</text><path d="M-28 -8h48M-28 -2h44M-28 4h48" stroke="#fde68a" stroke-width="2.4"/><text x="-4" y="16" font-size="3.6" font-weight="900" text-anchor="middle" fill="#b91c1c">*ไม่รับผิดชอบความเสียหายทุกกรณี</text><g transform="translate(18 14)"><circle r="10" fill="#e0f2fe" stroke="#334155" stroke-width="2.4" opacity=".9"/><path d="M7 7l9 9" stroke="#334155" stroke-width="4" stroke-linecap="round"/></g></g>', SEAL(128,104,'โมฆะ','#be185d',-8,44),
  FLOOR('#713f12',.07), vignette('zj8')]+person('M',60,'#ca8a04','#d8a882','firm'))
o+=P('mmcheck','[ภาพประกอบนิทาน เย็นที่บ้านใหม่ โทนเขียวครีม] เช็กลิสต์รับของ อูฐแบกกล่อง',
 [bg('zj9','#dcfce7','#fef3c7','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'ตอนรับของ',['ตรวจทันที','ถ่ายรูป/วิดีโอ','เขียนทักท้วง','คนขับลงชื่อ'],'#15803d',80,-2,1,11), CAMEL(96,120,.8),
  FLOOR('#14532d',.06), vignette('zj9')]+person('W',292,'#16a34a','#e8b896','star'))
open('/home/claude/work/s796.js','w').write(o)
