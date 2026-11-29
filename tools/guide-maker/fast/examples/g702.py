import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('chnoodle','[ภาพประกอบนิทาน เช้าที่ร้านก๋วยจั๊บ โทนชมพูเหลือง] เด็ก 3 คน ป้ายไม่เกิน 15 ปี',
 [bg('u1','#fce7f3','#fef9c3','#9a8a8a',wall_tex=False), KIDS(214,112,3,'#db2777'), '<g transform="translate(132 104)"><circle r="16" fill="#fff" stroke="#db2777" stroke-width="3"/><text y="5" font-size="12" font-weight="900" text-anchor="middle" fill="#db2777">3</text></g>',
  FLOOR('#831843',.06), DUST(7,702,'#fff',.5), vignette('u1')]+person('W',318,'#db2777','#e8b896','hmm'))
o+=P('chcouple','[ภาพประกอบนิทาน บ่ายที่ร้าน โทนฟ้าเขียว] สามีภรรยาสองบัตร ลูกศรเลือกฝ่ายเดียว',
 [bg('u2','#e0f2fe','#dcfce7','#7a9a9a'), '<g transform="translate(236 98)"><rect x="-44" y="-18" width="36" height="24" rx="3" fill="#fff" stroke="#0284c7" stroke-width="2"/><text x="-26" y="-3" font-size="6.5" font-weight="900" text-anchor="middle" fill="#0284c7">สามี</text><rect x="8" y="-18" width="36" height="24" rx="3" fill="#fff" stroke="#0284c7" stroke-width="2"/><text x="26" y="-3" font-size="6.5" font-weight="900" text-anchor="middle" fill="#0284c7">ภรรยา</text><path d="M-26 8l26 16 26 -16" stroke="#16a34a" stroke-width="2.4" fill="none"/><circle cy="26" r="7" fill="#16a34a"/><text y="29" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">1</text></g>', SEAL(140,104,'ได้ฝ่ายเดียว','#0284c7',-8,64),
  FLOOR('#0c4a6e',.07), vignette('u2')]+person('M',60,'#0284c7','#d8a882','sleepy'))
o+=P('chfamily','[ภาพประกอบนิทาน เย็นที่บ้านพนักงาน โทนพีชม่วง] ลำดับผู้รับเงินแทน ลูกแมวน้ำ',
 [bg('u3','#ffedd5','#ede9fe','#a88a8a'), desk(240,134,100,'#7c3aed'), DOC(200,100,76,40,'ผู้รับแทน',[('1 คู่สมรส 2 ผู้อุปการะ','#6d28d9')],'#7c3aed'), SEALPUP(98,120,.85),
  FLOOR('#3b0764',.06), vignette('u3')]+person('W',292,'#7c3aed','#e8b896','star'))
open('/home/claude/work/s702.js','w').write(o)
