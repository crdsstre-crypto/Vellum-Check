import sys; sys.path.insert(0,"/home/claude/tools"); sys.path.insert(0,"/home/claude/work")
from pk import *; from fgk import *; from gx import *
o=""
o+=P('wfphoto','[ภาพประกอบนิทาน เช้าที่ร้านเบเกอรี่ โทนชมพูครีม] กล้องถ่ายภาพ เค้ก ใบแจ้งหนี้ฟรีแลนซ์',
 [bg('p1','#fce7f3','#fef9c3','#9a7a8a',wall_tex=False), '<g transform="translate(150 100)"><rect x="-20" y="-12" width="40" height="26" rx="4" fill="#334155"/><circle r="8" fill="#94a3b8" stroke="#1e293b" stroke-width="2"/><rect x="-10" y="-18" width="12" height="6" rx="1" fill="#334155"/></g>', DOC(240,82,84,40,'ใบแจ้งหนี้',[('ถ่ายภาพ 12,000','#be185d')],'#db2777'),
  FLOOR('#831843',.06), DUST(7,672,'#fff',.5), vignette('p1')]+person('W',318,'#db2777','#e8b896','think'))
o+=P('wfdesk','[ภาพประกอบนิทาน บ่ายที่โต๊ะบัญชี โทนเขียวเหลือง] วง 7 วัน แบบนำส่ง รายตัว',
 [bg('p2','#ecfccb','#fef9c3','#8a9a6a'), DAYRING(150,96,'7','วัน',.25,'#4d7c0f',20), DOC(244,80,84,42,'แบบนำส่งภาษี',[('รายตัวผู้มีเงินได้','#4d7c0f')],'#65a30d'),
  FLOOR('#365314',.07), vignette('p2')]+person('M',60,'#65a30d','#d8a882','relief'))
o+=P('wfcert','[ภาพประกอบนิทาน เย็นที่เคาน์เตอร์ โทนฟ้ามิ้นต์] หนังสือรับรอง 2 ฉบับ ม้าลาย',
 [bg('p3','#ccfbf1','#e0f2fe','#6a9a9a'), desk(240,134,100,'#0f766e'), TAXCERT(250,92,'#0f766e','หนังสือรับรอง','2 ฉบับ'), ZEBRA(96,122,.75),
  CHIP(170,84,'ออกทันทีที่หัก','#0f766e'), FLOOR('#134e4a',.06), vignette('p3')]+person('W',292,'#0d9488','#e8b896','firm'))
open('/home/claude/work/s672.js','w').write(o)
