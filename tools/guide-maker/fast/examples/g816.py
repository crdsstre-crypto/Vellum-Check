import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('hsdoor','[ภาพประกอบนิทาน บ่ายในห้องโรงแรมริมทะเล โทนฟ้าทราย] ป้ายหลังประตู ไม่รับผิดชอบทุกกรณี',
 [bg('zz1x','#e0f2fe','#fef3c7','#7a9aa8',wall_tex=False), '<g transform="translate(214 102)"><rect x="-30" y="-40" width="60" height="80" rx="2" fill="#d6a06a" stroke="#92400e" stroke-width="2"/><rect x="-22" y="-28" width="44" height="30" rx="2" fill="#fff" stroke="#b91c1c"/><text y="-17" font-size="5" font-weight="900" text-anchor="middle" fill="#b91c1c">ไม่รับผิดชอบ</text><text y="-9" font-size="5" font-weight="900" text-anchor="middle" fill="#b91c1c">ของหายทุกกรณี</text><path d="M-24 -34l48 40" stroke="#16a34a" stroke-width="2.4" opacity=".7"/><circle cx="22" cy="10" r="2.6" fill="#fde68a"/></g>', SEAL(128,104,'โมฆะ','#0369a1',-8,40),
  FLOOR('#78350f',.06), DUST(7,816,'#fff',.5), vignette('zz1x')]+person('W',318,'#0369a1','#e8b896','shock'))
o+=P('hscamera','[ภาพประกอบนิทาน ค่ำที่ล็อบบี้ โทนชมพูเหลือง] ตู้เซฟ กล้อง ป้ายเพดาน 5,000',
 [bg('zz2x','#fce7f3','#fef9c3','#a88a9a'), '<g transform="translate(236 104)"><rect x="-40" y="-22" width="36" height="40" rx="3" fill="#64748b"/><circle cx="-22" cy="-2" r="7" fill="#94a3b8" stroke="#334155" stroke-width="2"/><path d="M-22 -2l4 -3" stroke="#334155" stroke-width="2"/><g transform="translate(20 -2)"><rect x="-16" y="-10" width="32" height="22" rx="4" fill="#1f2937"/><circle r="7" fill="#475569" stroke="#cbd5e1" stroke-width="2"/><rect x="6" y="-14" width="8" height="5" rx="1" fill="#1f2937"/><path d="M-20 -16l40 32" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="4 3"/></g><text x="0" y="32" font-size="6.5" font-weight="900" text-anchor="middle" fill="#be185d">ไม่ฝาก จำกัด 5,000</text></g>', SEAL(128,104,'ฝากบอกราคา','#be185d',-8,54),
  FLOOR('#831843',.07), vignette('zz2x')]+person('M',60,'#db2777','#d8a882','wink'))
o+=P('hsreport','[ภาพประกอบนิทาน เย็นที่ระเบียง โทนเขียวฟ้า] เช็กลิสต์แจ้งของหาย ม้าน้ำ',
 [bg('zz3x','#dcfce7','#e0f2fe','#8a9a8a'), desk(240,134,100,'#0f766e'), LETTER(204,98,'ของหายในโรงแรม',['แจ้งทันที','ขอบันทึกเหตุ','ฟ้องใน 6 เดือน'],'#0f766e',86,-2,1,11), SEAHORSE(96,124,.9),
  FLOOR('#134e4a',.06), vignette('zz3x')]+person('W',292,'#0d9488','#e8b896','hmm'))
open('/home/claude/work/s816.js','w').write(o)
