import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('pcwomb','[ภาพประกอบนิทาน เช้าที่โรงพยาบาล โทนชมพูฟ้า] อัลตราซาวด์ ปฏิทิน 310 วัน',
 [bg('zg4','#fce7f3','#e0f2fe','#a88a9a',wall_tex=False), '<g transform="translate(214 104)"><rect x="-36" y="-28" width="44" height="40" rx="4" fill="#0f172a"/><path d="M-30 4q16 -36 32 0z" fill="#334155"/><path d="M-18 -6q4 -10 10 -4q4 6 -2 10q-8 2 -8 -6z" fill="#cbd5e1"/><text x="-14" y="22" font-size="5" font-weight="900" text-anchor="middle" fill="#be185d">5 เดือน</text></g>', DAYRING(252,108,'310','วัน',.5,'#be185d',16), '<g transform="translate(128 104)"><path d="M0 18c-14 -10 -20 -16 -20 -24c0 -6 6 -10 10 -10c4 0 8 3 10 6c2 -3 6 -6 10 -6c4 0 10 4 10 10c0 8 -6 14 -20 24z" fill="#f9a8d4"/></g>',
  FLOOR('#831843',.06), DUST(7,778,'#fff',.5), vignette('zg4')]+person('W',318,'#db2777','#e8b896','cry'))
o+=P('pcrelatives','[ภาพประกอบนิทาน บ่ายที่บ้านญาติ โทนเหลืองส้ม] โต๊ะแบ่งมรดก เก้าอี้ว่างสำหรับเด็ก',
 [bg('zg5','#fef9c3','#ffedd5','#a89a7a'), '<g transform="translate(236 106)"><rect x="-40" y="-6" width="80" height="10" rx="2" fill="#b45309"/><path d="M-34 4v18M34 4v18" stroke="#78350f" stroke-width="3"/>'+''.join(f'<rect x="{-30+i*22}" y="-22" width="16" height="16" rx="2" fill="{c}"/><text x="{-22+i*22}" y="-11" font-size="5" font-weight="900" text-anchor="middle" fill="#fff">{t}</text>' for i,(c,t) in enumerate([('#ea580c','แม่'),('#0284c7','คนโต'),('#f9a8d4','น้อง')]))+'<text x="22" y="16" font-size="5.5" font-weight="900" text-anchor="middle" fill="#be185d">รอคลอด</text></g>', SEAL(128,104,'อย่าเพิ่งแบ่ง','#ea580c',-8,56),
  FLOOR('#7c2d12',.07), vignette('zg5')]+person('M',60,'#ea580c','#d8a882','smile'))
o+=P('pcdocs','[ภาพประกอบนิทาน เย็นที่บ้าน โทนม่วงเขียว] สูติบัตร ใบมรณบัตร ลูกเป็ด',
 [bg('zg6','#ede9fe','#dcfce7','#8a7aa8'), desk(240,134,100,'#7c3aed'), LETTER(204,98,'เอกสาร',['ใบมรณบัตรพ่อ','สูติบัตรลูก','ทะเบียนสมรส','รายการทรัพย์'],'#7c3aed',80,-2,1,11), DUCKLING(96,124,.8),
  FLOOR('#3b0764',.06), vignette('zg6')]+person('W',292,'#7c3aed','#e8b896','wink'))
open('/home/claude/work/s778.js','w').write(o)
