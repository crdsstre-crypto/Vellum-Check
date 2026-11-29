import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('vfdesign','[ภาพประกอบนิทาน เช้าที่ร้านเฟอร์นิเจอร์ โทนฟ้าครีม] โน้ตบุ๊กวิดีโอคอลนักออกแบบ ลูกโลก',
 [bg('h1','#e0f2fe','#fef3c7','#7a9aa8',wall_tex=False), '<g transform="translate(236 104)"><rect x="-36" y="-26" width="72" height="44" rx="3" fill="#1e293b"/><rect x="-32" y="-22" width="64" height="36" fill="#bae6fd"/><circle cy="-6" r="7" fill="#fde68a"/><path d="M-10 10a10 7 0 0 1 20 0" fill="#fde68a"/><path d="M-44 18h88l-6 6h-76z" fill="#94a3b8"/></g>', GLOBEPIN(146,98,'#0284c7'),
  FLOOR('#0c4a6e',.06), DUST(7,664,'#fff',.5), vignette('h1')]+person('W',318,'#0284c7','#e8b896','sleepy'))
o+=P('vfcraft','[ภาพประกอบนิทาน บ่ายในโรงงานไม้ โทนน้ำตาลส้ม] กระเป๋าเดินทางช่างต่างชาติ แบบนำส่งภาษี',
 [bg('h2','#ffedd5','#fef3c7','#9a8a6a'), SUITCASE(146,112,.9,'#16a34a'), DOC(244,80,82,42,'แบบนำส่ง VAT',[('ผู้จ่ายนำส่ง','#c2410c')],'#ea580c'),
  '<g transform="translate(276 128)"><rect x="-22" y="-4" width="44" height="8" rx="2" fill="#a16207"/><rect x="-14" y="-10" width="28" height="6" fill="#d6a76a"/></g>', FLOOR('#7c2d12',.07), vignette('h2')]+person('M',60,'#c2410c','#d8a882','hmm'))
o+=P('vfdesk','[ภาพประกอบนิทาน เย็นที่โต๊ะบัญชี โทนม่วงเขียว] ใบเสร็จต่างประเทศ หลักฐานโอนเงิน หนูน้อย',
 [bg('h3','#f3e8ff','#dcfce7','#8a7aa8'), desk(240,134,100,'#7e22ce'), DOC(222,84,70,36,'Invoice',[('USD','#7e22ce')],'#a855f7'), DOC(282,92,56,30,'สลิปโอน',[],'#16a34a'), HEDGEHOG(96,124,.72),
  CHIP(160,84,'ยื่นแบบเหมือนผู้จด','#7e22ce'), FLOOR('#3b0764',.06), vignette('h3')]+person('W',292,'#9333ea','#e8b896','relief'))
open('/home/claude/work/s664.js','w').write(o)
