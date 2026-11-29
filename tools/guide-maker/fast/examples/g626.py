import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('sdseed','[ภาพประกอบนิทาน ร้านขายปุ๋ยชนบท กระสอบปุ๋ยซ้อน ซองเมล็ดพันธุ์ข้าวโพดแขวน สมุดเชื่อหน้าแรก ไร่ข้าวโพดไกลๆ โทนเหลืองข้าวโพดกับเขียว แสงบ่ายชนบท] กระสอบ ซองเมล็ด สมุดเชื่อ ไร่ กระรอก หญิงยิ้ม (น้องม้วนขวา)',
 [bg('sd1','#fef9c3','#dcfce7','#a8a29e'), ''.join(f'<rect x="{232+(i%3)*22}" y="{108-(i//3)*16}" width="20" height="16" rx="3" fill="#fef3c7" stroke="#a16207"/>' for i in range(5)), ''.join(f'<g transform="translate({300+i*14} 60)"><path d="M0 0v34" stroke="#16a34a" stroke-width="3"/><ellipse cx="4" cy="16" rx="4" ry="9" fill="#facc15"/></g>' for i in range(3)), '<g transform="translate(296 104)"><rect width="34" height="26" fill="#fff" stroke="#a16207"/><text x="17" y="12" text-anchor="middle" font-size="6" fill="#a16207" font-family="sans-serif" font-weight="900">สมุดเชื่อ</text></g>', SQUIRREL(348,142,.34),
  LETTER(122,64,'ร้านปุ๋ยได้ก่อน',['บุริมสิทธิ ได้ก่อนเจ้าหนี้อื่น ม.251','ค่าเมล็ด/ปุ๋ย เหนือผลผลิต ม.271','เฉพาะผลผลิตภายใน 1 ปี'],'#a16207',124,-2,1,12),
  FLOOR('#713f12',.05), DUST(7,6261,'#fff',.4), vignette('sd1'), FG('r','#713f12',.12)]+person('W',60,'#eab308','#e8b88f','happy'))
o+=P('sdwage','[ภาพประกอบนิทาน ลานตากข้าวโพด คนงานเก็บเกี่ยวสวมหมวกงอบ ตะกร้าฝักข้าวโพด ป้ายค่าแรงค้าง ตาชั่งลำดับสิทธิ โทนส้มทองกับน้ำเงิน แสงเย็น] คนงาน ตะกร้า ตาชั่ง ชายกังวล (น้องม้วนซ้าย)',
 [bg('sd2','#ffedd5','#dbeafe','#a8a29e'), '<g transform="translate(240 102)"><path d="M0 0h36l-4 22h-28z" fill="#d6b48a" stroke="#92400e"/>'+''.join(f'<ellipse cx="{8+i*10}" cy="-3" rx="4" ry="8" fill="#facc15"/>' for i in range(3))+'</g>', '<g transform="translate(250 64)"><path d="M-14 8l14 -10l14 10z" fill="#d6b48a"/></g>', JSCALE(306,64,-6,'#1d4ed8','',''),
  LETTER(56,64,'ค่าแรงก็ได้ก่อน',['เกษตร ย้อน 1 ปี อุตสาหกรรม 3 ด.','เงินลูกจ้าง = บุริมสิทธิสามัญ','พิเศษอยู่ก่อนสามัญ ม.277'],'#1d4ed8',146,-2,1,12),
  FLOOR('#1e3a8a',.05), DUST(6,6262,'#fff',.4), vignette('sd2')]+person('M',318,'#3b82f6','#d8a882','worried'))
o+=P('sdorder','[ภาพประกอบนิทาน ลานอู่ซ่อม รถไถสีแดงจอดล็อกโซ่ ป้ายยึดหน่วง ใบเสร็จค่าเช่าจากรถ เครื่องคิดเลขหักดอกเบี้ยก่อน โทนแดงรถไถกับเขียวทุ่ง แสงกลางวัน] รถไถ โซ่ ใบเสร็จ หญิงคิด (น้องม้วนกลาง)',
 [bg('sd3','#fee2e2','#dcfce7','#57534e'), '<g transform="translate(240 84)"><rect width="44" height="24" rx="4" fill="#dc2626"/><rect x="26" y="-16" width="16" height="18" fill="#b91c1c"/><circle cx="10" cy="30" r="10" fill="#1e293b"/><circle cx="38" cy="30" r="7" fill="#1e293b"/></g>', '<path d="M236 120l60 -6" stroke="#64748b" stroke-width="3" stroke-dasharray="5 3"/>', '<g transform="translate(300 76) rotate(5)"><rect width="34" height="42" fill="#fff" stroke="#15803d"/><text x="17" y="12" text-anchor="middle" font-size="6" fill="#15803d" font-family="sans-serif" font-weight="900">ค่าเช่า</text><path d="M6 20h22M6 28h16" stroke="#cbd5e1"/></g>',
  STEPCARD(10,84,'1','ยึดหน่วงรถไว้','จนได้ชำระครบ ม.244','#b91c1c',ICON('shield','#b91c1c')), ARROW(70,102,'#fee2e2'),
  STEPCARD(80,84,'2','ดอกผลที่ได้','หักดอกเบี้ยก่อน ม.245','#15803d',ICON('coin','#15803d')),
  NOTEBAR(10,128,'เอาไปใช้หาประโยชน์ ถามทนายก่อน','#b91c1c',156,-2),
  FLOOR('#000',.12), DUST(7,6263,'#fee2e2',.45), vignette('sd3')]+person('W',292,'#f43f5e','#e8b88f','calm'))
open('/home/claude/work/s626.js','w').write(o)
