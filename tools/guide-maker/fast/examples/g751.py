import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('cccourt','[ภาพประกอบนิทาน เช้าในห้องพิจารณา โทนครีมน้ำตาล] คอกพยาน บับเบิลคำเบิกความ',
 [bg('zt1','#fef3c7','#f5f5f4','#a8987a',wall_tex=False), '<g transform="translate(232 116)"><rect x="-26" y="-6" width="52" height="30" rx="3" fill="#b45309" stroke="#78350f" stroke-width="2"/><circle cy="-16" r="8" fill="#d8a882"/><path d="M-10 -4q0 -8 10 -8t10 8z" fill="#475569"/><path d="M-70 -30h44v20h-4v6l-6 -6h-34z" fill="#fff" stroke="#78350f"/><text x="-48" y="-17" font-size="6" font-weight="900" text-anchor="middle" fill="#78350f">ร้านเลื่อนเอง</text></g>', '<g transform="translate(116 106)"><rect x="-16" y="-24" width="32" height="46" rx="4" fill="#0f172a"/><rect x="-12" y="-18" width="24" height="34" rx="2" fill="#f1f5f9"/><rect x="-10" y="-12" width="20" height="9" rx="3" fill="#bbf7d0"/><text y="-6" font-size="4.5" font-weight="900" text-anchor="middle" fill="#15803d">ช่างไม่พอ ขอเลื่อน</text></g>',
  FLOOR('#78350f',.06), DUST(7,751,'#fff',.5), vignette('zt1')]+person('W',318,'#a16207','#e8b896','smile'))
o+=P('ccprep','[ภาพประกอบนิทาน บ่ายที่สำนักงานทนาย โทนฟ้าม่วง] แชตพิมพ์ออก รายการคำถามค้าน',
 [bg('zt2','#e0f2fe','#ede9fe','#7a8aa8'), LETTER(196,70,'คำถามค้าน',['1. 3 ก.ย. ส่งข้อความ?','2. ใครพิมพ์?','3. ช่างไม่พอจริง?'],'#4f46e5',100,2,1,12), '<g transform="translate(128 104)"><rect x="-20" y="-20" width="40" height="40" rx="2" fill="#fff" stroke="#4f46e5" stroke-width="2"/><rect x="-16" y="-14" width="22" height="7" rx="3" fill="#c7d2fe"/><rect x="-6" y="-3" width="22" height="7" rx="3" fill="#bbf7d0"/><rect x="-16" y="8" width="18" height="7" rx="3" fill="#c7d2fe"/></g>',
  FLOOR('#312e81',.07), vignette('zt2')]+person('M',60,'#4f46e5','#d8a882','firm'))
o+=P('ccwin','[ภาพประกอบนิทาน เย็นที่ร้านเบเกอรี่ โทนชมพูเขียว] ร้านตกแต่งเสร็จ ตาชั่ง กิ้งก่าเปลี่ยนสี',
 [bg('zt3','#fce7f3','#dcfce7','#a88a9a'), desk(240,134,100,'#be185d'), '<g transform="translate(206 110)"><path d="M0 -26v38M-26 -16l26 -4 26 4" stroke="#be185d" stroke-width="3" fill="none"/><path d="M-26 -16l-10 18h20zM26 -12l-10 18h20z" fill="#fbcfe8" stroke="#be185d"/><text x="-26" y="12" font-size="6" font-weight="900" text-anchor="middle" fill="#831843">คำเบิก</text><text x="26" y="16" font-size="6" font-weight="900" text-anchor="middle" fill="#15803d">แชต</text></g>', CHAMELEON(96,118,.85),
  FLOOR('#831843',.06), vignette('zt3')]+person('W',292,'#db2777','#e8b896','shock'))
open('/home/claude/work/s751.js','w').write(o)
