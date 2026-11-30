import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('lrreceipt','[ภาพประกอบนิทาน เช้าที่แผงขายของ โทนเหลืองฟ้า] ใบเสร็จงวด 9 ใบเดียว ช่องงวด 4-5 ว่าง',
 [bg('zm1x','#fef9c3','#e0f2fe','#a8987a',wall_tex=False), '<g transform="translate(214 104)">'+''.join(f'<rect x="{-42+i*11}" y="{-20+(i%2)*4}" width="10" height="30" rx="1" fill="{"#fff" if i in (0,1,2,5,6,7,8) else "none"}" stroke="{"#a16207" if i in (0,1,2,5,6,7,8) else "#dc2626"}" stroke-dasharray="{"0" if i in (0,1,2,5,6,7,8) else "2 2"}"/><text x="{-37+i*11}" y="{18+(i%2)*4}" font-size="5" font-weight="900" text-anchor="middle" fill="#78350f">{i+1}</text>' for i in range(9))+'</g>', SEAL(128,104,'งวด 9 ออกแล้ว','#a16207',-8,58),
  FLOOR('#713f12',.06), DUST(7,803,'#fff',.5), vignette('zm1x')]+person('W',318,'#ca8a04','#e8b896','cry'))
o+=P('lrproof','[ภาพประกอบนิทาน บ่ายที่บ้านญาติ โทนชมพูเขียว] สัญญากู้ 120,000 ผ่อนเดือนละ 10,000',
 [bg('zm2x','#fce7f3','#dcfce7','#a88a9a'), DOC(236,104,84,44,'สัญญากู้ยืมเงิน',[('120,000 บาท','#be185d'),('ผ่อนเดือนละ 10,000','#15803d')],'#db2777'), FINESLIP(128,104,'ขอใบเสร็จ','#be185d'),
  FLOOR('#831843',.07), vignette('zm2x')]+person('M',60,'#db2777','#d8a882','shock'))
o+=P('lrreply','[ภาพประกอบนิทาน เย็นที่โต๊ะ โทนม่วงส้ม] หนังสือตอบเจ้าหนี้ หอยทาก',
 [bg('zm3x','#ede9fe','#ffedd5','#8a7aa8'), desk(240,134,100,'#7c3aed'), LETTER(204,98,'ตอบเจ้าหนี้',['งวด 4–5 จ่ายแล้ว','ใบเสร็จงวด 9','ต่อไปโอนเข้าบัญชี'],'#7c3aed',84,-2,1,11), SNAIL(96,124,.8),
  FLOOR('#3b0764',.06), vignette('zm3x')]+person('W',292,'#7c3aed','#e8b896','hmm'))
open('/home/claude/work/s803.js','w').write(o)
