import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('f21dam','[ภาพประกอบนิทาน กลางดึกในหมู่บ้าน จอมือถือโพสต์เขื่อนจะแตก คนขนของขึ้นรถ โทนน้ำเงินคืนกับเหลืองไฟฉาย แสงไฟฉาย] จอโพสต์ เขื่อนไกลๆ กระเป๋า ไฟฉาย นก หญิงกังวล (น้องม้วนขวา)',
 [bg('f11','#1e3a8a','#fef3c7','#57534e'), CHAT(220,66,[('l','เขื่อนจะแตกคืนนี้!'),('l','รีบหนี!!')],62,60,'#b91c1c'), '<g transform="translate(296 116)"><rect width="34" height="24" rx="4" fill="#f97316"/><path d="M10 0v-6h14v6" stroke="#9a3412" stroke-width="2" fill="none"/></g>', bird(214,140,'#94a3b8',True),
  LETTER(122,104,'แกล้งปล่อยข่าวเขื่อนแตก',['ตื่นตกใจ → ≤ 1 เดือน (ม.384)'],'#b91c1c',126,-2,1,12),
  FLOOR('#000',.14), DUST(7,770,'#fde68a',.45), vignette('f11')]+person('W',60,'#f59e0b','#e8b88f','worried'))
o+=P('f21mob','[ภาพประกอบนิทาน คืนหน้าร้านอาหาร กลุ่มคนยืนล้อม เงาไม้ในมือ แผนที่นัดรวมในมือถือ โทนแดงอิฐกับม่วงหม่น แสงไฟร้าน] หน้าร้าน กลุ่มเงาคน ไม้ แผนที่นัด แรคคูน ชายหนักแน่น (น้องม้วนซ้าย)',
 [bg('f12','#fee2e2','#ede9fe','#78716c'), awning(200,350,58,'#b91c1c','#fff'), ''.join(f'<g transform="translate({214+i*16} {110+(i%2)*6})"><circle cx="6" cy="0" r="6" fill="#475569"/><rect x="0" y="6" width="12" height="18" rx="5" fill="#475569"/></g>' for i in range(6)), '<path d="M300 104l12 30" stroke="#78350f" stroke-width="3"/>', RACCOON(170,140,.35),
  LETTER(56,64,'นัดรวม 30 คนไปล้อมร้าน',['มั่วสุม ≥ 10 คน → ≤ 6 เดือน','มีอาวุธ ทุกคน ≤ 2 ปี / หัวหน้า ≤ 5 ปี'],'#b91c1c',148,-2,1,12),
  FLOOR('#3b0764',.1), DUST(7,771,'#fecaca',.4), vignette('f12')]+person('M',318,'#7c3aed','#d8a882','firm'))
o+=P('f21disperse','[ภาพประกอบนิทาน ดึกที่ถนนหน้าร้าน ตำรวจถือโทรโข่งสั่งให้เลิก ไฟไซเรนกระพริบ แว่นขยาย โทนฟ้าตำรวจกับแดงไซเรน แสงไฟไซเรน] โทรโข่ง ไฟไซเรน กรวยจราจร แว่นขยาย จิ้งจอก หญิงอยากรู้ (น้องม้วนกลาง)',
 [bg('f13','#dbeafe','#fecaca','#78716c'), '<g transform="translate(232 76)"><path d="M0 14h10l26 -14v40l-26 -14h-10z" fill="#e0f2fe" stroke="#1d4ed8" stroke-width="2"/></g><g transform="translate(300 74)"><rect width="22" height="12" rx="6" fill="#dc2626"/><rect x="-2" y="12" width="26" height="6" fill="#475569"/></g><path d="M296 146l8 -24l8 24z" fill="#f97316"/>', FOX(330,140,.35),
  STEPCARD(10,84,'1','เจ้าพนักงานสั่งเลิก','ผู้มั่วสุมไม่เลิก','#1d4ed8',ICON('clock','#1d4ed8')), ARROW(70,102,'#1d4ed8'),
  STEPCARD(80,84,'2','โทษ','≤ 3 ปี / 6 หมื่น (ม.216)','#dc2626',ICON('shield','#dc2626')),
  NOTEBAR(10,128,'ถูกสั่งให้ออก → ออกทันที ไม่ไลฟ์ยุยง','#1d4ed8',140,-2),
  FLOOR('#1e3a8a',.08), DUST(7,772,'#fff',.4), vignette('f13')]+person('W',292,'#38bdf8','#e8b88f','curious'))
open('/home/claude/work/s924.js','w').write(o)
