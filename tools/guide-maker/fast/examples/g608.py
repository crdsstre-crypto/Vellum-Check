import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('awhear','[ภาพประกอบนิทาน ห้องไต่สวนอนุญาโตตุลาการ โต๊ะยาวสามที่นั่ง ที่นั่งหนึ่งว่างเปล่ามีฝุ่น เอกสารแบบงานไม้กาง ผู้เชี่ยวชาญถือตลับเมตร โทนฟ้าครามกับส้ม แสงบ่าย] โต๊ะยาว เก้าอี้ว่าง แบบงาน ตลับเมตร นาก ชายฟัง (น้องม้วนขวา)',
 [bg('aw1','#e0f2fe','#ffedd5','#a8a29e'), '<rect x="230" y="96" width="110" height="10" rx="3" fill="#7c4a1e"/>', ''.join(f'<g transform="translate({240+i*34} 70)"><rect width="22" height="26" rx="3" fill="{"#cbd5e1" if i==2 else "#0369a1"}" stroke="#0c4a6e"/></g>' for i in range(3)), '<g transform="translate(246 108)"><rect width="50" height="30" fill="#fff" stroke="#0369a1"/><path d="M6 24l12 -14l10 8l14 -12" stroke="#0369a1" fill="none"/></g>', OTTER(346,142,.34),
  LETTER(122,64,'อนุญาโตฯ พิจารณา',['ต้องฟังทุกฝ่าย ม.216','ขอศาลออกหมายเรียกได้','หลายคน เสียงข้างมาก ม.217'],'#0369a1',124,-2,1,12),
  FLOOR('#0c4a6e',.05), DUST(7,6081,'#fff',.4), vignette('aw1'), FG('r','#0c4a6e',.12)]+person('M',60,'#0ea5e9','#d8a882','calm'))
o+=P('awvote','[ภาพประกอบนิทาน ศาลรับคำชี้ขาด ซองคำชี้ขาดผูกริบบิ้นยื่นขึ้นบัลลังก์ ค้อนศาล ปากกาแดงแก้ตัวเลข โทนทองอร่ามกับกรมท่า แสงพิธี] ซองคำชี้ขาด ค้อน ปากกาแดง หญิงโล่งใจ (น้องม้วนซ้าย)',
 [bg('aw2','#fef3c7','#1e3a8a','#a8a29e'), '<g transform="translate(236 70)"><rect width="56" height="40" fill="#fffaf0" stroke="#a16207" stroke-width="2"/><path d="M0 18h56" stroke="#dc2626" stroke-width="4"/><text x="28" y="34" text-anchor="middle" font-size="7" fill="#a16207" font-family="sans-serif" font-weight="900">คำชี้ขาด</text></g>', '<g transform="translate(316 84) rotate(-30)"><rect x="-4" width="8" height="36" fill="#78350f"/><rect x="-13" y="-10" width="26" height="12" rx="3" fill="#92400e"/></g>', '<path d="M244 124l40 -6" stroke="#dc2626" stroke-width="3"/>',
  LETTER(56,64,'ศาลกับคำชี้ขาด',['ศาลพิพากษาตาม ม.218','ขัดกฎหมาย → ปฏิเสธ','อนุญาโตฯ เพิกเฉย → ข้อตกลงจบ'],'#a16207',146,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(6,6082,'#fff',.4), vignette('aw2')]+person('W',318,'#eab308','#e8b88f','happy'))
o+=P('awappeal','[ภาพประกอบนิทาน ประตูศาลอุทธรณ์ปิดเกือบสนิท ช่องแสงลอดสามช่องเขียนสามเหตุ แว่นขยายส่องใบเสร็จปลอม โทนเทาหินกับแดง แสงลอดประตู] ประตูหนัก สามช่องแสง แว่นขยาย ชายผิดหวัง (น้องม้วนกลาง)',
 [bg('aw3','#e7e5e4','#fecaca','#57534e'), '<g transform="translate(244 58)"><rect width="70" height="80" fill="#57534e"/><rect x="34" width="4" height="80" fill="#fde68a"/>'+''.join(f'<rect x="8" y="{12+i*22}" width="22" height="6" fill="#fde68a"/>' for i in range(3))+'</g>',
  STEPCARD(10,84,'1','อุทธรณ์ได้ 3 เหตุ','ไม่สุจริต/ฉ้อฉล','#b91c1c',ICON('mag','#b91c1c')), ARROW(70,102,'#e7e5e4'),
  STEPCARD(80,84,'2','อื่นๆ','อุทธรณ์ไม่ได้ ม.222','#57534e',ICON('shield','#57534e')),
  NOTEBAR(10,128,'ขัดความสงบ/ไม่ตรงคำชี้ขาด','#b91c1c',140,-2),
  FLOOR('#000',.12), DUST(7,6083,'#e7e5e4',.45), vignette('aw3')]+person('M',292,'#ef4444','#d8a882','worried'))
open('/home/claude/work/s608.js','w').write(o)
