import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('fuimpostor','[ภาพประกอบนิทาน บ่ายที่ร้านขายของชำ โทนเหลืองฟ้า] มิเตอร์ไฟ โทรศัพท์ ลิงก์แอป',
 [bg('zd7','#fef9c3','#e0f2fe','#9a9a7a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-36" y="-26" width="34" height="44" rx="4" fill="#e2e8f0" stroke="#475569" stroke-width="2"/><circle cx="-19" cy="-10" r="9" fill="#fff" stroke="#475569"/><path d="M-19 -10l5 -4" stroke="#dc2626" stroke-width="2"/><text x="-19" y="12" font-size="5.5" font-weight="900" text-anchor="middle" fill="#475569">0 3 2 1 8</text><rect x="6" y="-26" width="30" height="50" rx="5" fill="#0f172a"/><rect x="9" y="-20" width="24" height="38" rx="2" fill="#fff"/><rect x="11" y="-16" width="20" height="8" rx="3" fill="#bbf7d0"/><text x="21" y="-10.5" font-size="4" font-weight="900" text-anchor="middle" fill="#15803d">คืนเงิน 2,000</text><rect x="11" y="-4" width="20" height="8" rx="3" fill="#fecaca"/><text x="21" y="1.5" font-size="4" font-weight="900" text-anchor="middle" fill="#b91c1c">กดลงแอป</text></g>', SEAL(128,104,'แสดงตนเป็นคนอื่น','#ca8a04',-8,68),
  FLOOR('#713f12',.06), DUST(7,790,'#fff',.5), vignette('zd7')]+person('W',318,'#ca8a04','#e8b896','shock'))
o+=P('fuphone','[ภาพประกอบนิทาน เย็นที่ร้าน โทนแดงม่วง] ไอคอนไวไฟถูกตัด ซิมถูกถอด ลำดับโทร',
 [bg('zd8','#fee2e2','#ede9fe','#a88a7a'), '<g transform="translate(236 104)"><path d="M-40 -10a24 24 0 0 1 34 0M-34 -4a15 15 0 0 1 22 0M-28 2a6 6 0 0 1 10 0" stroke="#64748b" stroke-width="3" fill="none"/><path d="M-42 -20l38 32" stroke="#dc2626" stroke-width="3"/>'+''.join(f'<rect x="4" y="{-22+i*12}" width="38" height="10" rx="3" fill="{c}"/><text x="23" y="{-15+i*12}" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">{i+1}. {t}</text>' for i,(c,t) in enumerate([('#dc2626','ตัดเน็ต'),('#0284c7','ธนาคาร'),('#7c3aed','ตำรวจ'),('#16a34a','ลบแอป')]))+'</g>', DAYRING(128,104,'ทันที','',.5,'#dc2626',10),
  FLOOR('#7f1d1d',.07), vignette('zd8')]+person('M',60,'#dc2626','#d8a882','smile'))
o+=P('fuguard','[ภาพประกอบนิทาน เช้าวันใหม่ โทนเขียวฟ้า] การ์ดสังเกตมิจฉาชีพ แรคคูน',
 [bg('zd9','#dcfce7','#e0f2fe','#8a9a8a'), desk(240,134,100,'#15803d'), LETTER(204,98,'สัญญาณหลอก',['คืนเงินไม่ได้ขอ','ให้แอดไลน์','ลิงก์ลงแอป','ขอรหัส/สแกนหน้า'],'#15803d',84,-2,1,11), RACCOON(96,122,.72),
  FLOOR('#14532d',.06), vignette('zd9')]+person('W',292,'#16a34a','#e8b896','cry'))
open('/home/claude/work/s790.js','w').write(o)
