import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wcform','[ภาพประกอบนิทาน ห้องพักพนักงานร้านอาหาร กล่องหย่อนบัตรเลือกตั้ง บอร์ดรายชื่อผู้สมัครห้าคน นับคนห้าสิบสองคนบนกระดานไวท์บอร์ด โทนส้มอบอุ่นกับเขียวมินต์ แสงบ่าย] หีบบัตร บอร์ด ไวท์บอร์ด ลูกเป็ด หญิงสงสัย (น้องม้วนขวา)',
 [bg('wc1','#ffedd5','#d1fae5','#a8a29e'), '<g transform="translate(240 96)"><rect width="40" height="34" fill="#fff" stroke="#ea580c" stroke-width="2"/><rect x="12" y="-2" width="16" height="4" fill="#ea580c"/><rect x="14" y="-12" width="12" height="14" fill="#fef3c7" stroke="#a16207" transform="rotate(-8 20 -5)"/></g>', PINBOARD(288,60,56,44,[('ผู้สมัคร 5','#fff'),('เลือกตั้ง','#bbf7d0')],'#a16207'), SIGN(232,62,46,'52 คน','#0f766e','#fff',9,-3), DUCKLING(348,142,.36),
  LETTER(122,64,'ครบ 50 คน',['ต้องมีคณะกรรมการสวัสดิการ ม.96','ผู้แทนลูกจ้าง ≥ 5 คน','มาจากการเลือกตั้ง'],'#ea580c',124,-2,1,12),
  FLOOR('#7c2d12',.05), DUST(7,6221,'#fff',.4), vignette('wc1'), FG('r','#7c2d12',.12)]+person('W',60,'#fb923c','#e8b88f','worried'))
o+=P('wcmeet','[ภาพประกอบนิทาน ห้องประชุมเล็ก โต๊ะกลมกรรมการห้าคน ปฏิทินวงทุกสามเดือน รายงานการประชุม แก้วกาแฟ โทนฟ้าครามกับเหลือง แสงหน้าต่าง] โต๊ะกลม ปฏิทิน รายงาน ชายยิ้ม (น้องม้วนซ้าย)',
 [bg('wc2','#dbeafe','#fef9c3','#a8a29e'), '<ellipse cx="276" cy="116" rx="48" ry="12" fill="#92400e"/>', ''.join(f'<circle cx="{240+i*18}" cy="98" r="6" fill="{c}"/>' for i,c in enumerate(['#fca5a5','#93c5fd','#86efac','#fde68a','#c4b5fd'])), CALGRID(240,58,'ทุก 3 เดือน',{1:'#1d4ed8',13:'#1d4ed8',25:'#1d4ed8'},None,'#1d4ed8',60),
  LETTER(56,64,'กรรมการสวัสดิการทำอะไร',['หารือ เสนอแนะ ตรวจตรา ม.97','ประชุม ≥ ทุก 3 เดือน ม.98','สวัสดิการบังคับตามกฎกระทรวง'],'#1d4ed8',146,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(6,6222,'#fff',.4), vignette('wc2')]+person('M',318,'#3b82f6','#d8a882','happy'))
o+=P('wcfine','[ภาพประกอบนิทาน โต๊ะเจ้าของร้าน ใบแจ้งปรับห้าหมื่น ปฏิทินไม่มีวงประชุม ฝุ่นจับแฟ้มกรรมการ โทนแดงอิฐกับเทา แสงเย็น] ใบปรับ ปฏิทินว่าง แฟ้มฝุ่น หญิงตกใจ (น้องม้วนกลาง)',
 [bg('wc3','#fee2e2','#e5e7eb','#57534e'), '<g transform="translate(240 70) rotate(-4)"><rect width="44" height="54" fill="#fff" stroke="#b91c1c" stroke-width="2"/><text x="22" y="16" text-anchor="middle" font-size="7" fill="#b91c1c" font-family="sans-serif" font-weight="900">ใบปรับ</text><text x="22" y="36" text-anchor="middle" font-size="9" fill="#b91c1c" font-family="sans-serif" font-weight="900">50,000</text></g>', '<g transform="translate(296 96)"><rect width="36" height="30" fill="#a8a29e"/>'+''.join(f'<circle cx="{6+i*8}" cy="{6+(i%2)*6}" r="1.5" fill="#e7e5e4"/>' for i in range(4))+'</g>',
  STEPCARD(10,84,'1','ไม่ตั้งกรรมการ','ปรับ ≤ 5 หมื่น ม.152','#b91c1c',ICON('coin','#b91c1c')), ARROW(70,102,'#fee2e2'),
  STEPCARD(80,84,'2','ไม่ประชุม','คุก ≤ 1 ด. ม.153','#57534e',ICON('clock','#57534e')),
  NOTEBAR(10,128,'เก็บรายงานการประชุมทุกครั้ง','#b91c1c',140,-2),
  FLOOR('#000',.12), DUST(7,6223,'#fee2e2',.45), vignette('wc3')]+person('W',292,'#ef4444','#e8b88f','worried'))
open('/home/claude/work/s622.js','w').write(o)
