# EP.2 เรียนนิติศาสตร์ 4 ปี เรียนอะไรบ้าง
- ใช้ไฟล์กลางจาก ../ (chars.js fx2.js mtalk.js mix.py render.py shots.py) + helpers.js bg2.js mascot.js เหมือน EP.1
- mkvo.py: แปลง mp3 จาก ElevenLabs (เรียงตามเวลาในชื่อไฟล์ = v1..v19) → vo/*.wav + vo.js (ตัดเงียบหัวท้าย ช่วงพูด ระดับเสียง 12 ครั้ง/วิ)
- ep2fx.js: ฉากใหม่ campusBg libBg lectureBg + chalk() เขียนชอล์กตามจังหวะเสียง, covers() หนังสือหล่นตามเสียง, milkInsert chatInsert codeInsert stamp()
- story2.js: ต่อยอด story.js EP.1 — ins(lt,s) เข้าถึงเวลาเสียงได้, steps(title,items,ts) กำหนดเวลาแต่ละข้อ, sfx อ้าง 'c1+0.5' ได้
- เรนเดอร์ขนาน 3 ชุด: python3 render.py 0,3,6,9,12 & … แล้ว mix.py → concat → ใส่เสียง
