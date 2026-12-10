# แบบเล่าเรื่องภาพยนตร์ (EP.1 v5 — ตามตัวอย่าง Sigma Lens แต่เป็นลุค Vellum)
- ใช้ร่วมกับ ../helpers.js ../bg2.js และ public/mascot.js (copy มาไว้โฟลเดอร์เดียวกัน)
- story.js: SH = รายการช็อต {d, bg, blur(ชัดลึก), grade(night/warm/dusk/cool/morning/dark), ch:[[id,{x,y,s,pose,prop,expr,gaze}]], fg, fgBlur, ins(lt) ภาพแทรก, m น้องม้วน, caps:[[ข้อความ,เริ่ม,ยาว,คนพูด]], cards:[[html,เวลา,slide|up|pop|steps,style]], tr:'fade'}
- chars.js: human() วาดคน (ชุด student/robe/judge/suit/office/casual, ผม bob/short/side/bun/pony) ขยับปากตามซับ กะพริบตา · ช็อตใกล้ = s≈2.4 y≈2000
- เอกลักษณ์ Vellum: การ์ด "แฟ้มที่ N · FILE 0N" กระดาษครีมขอบทอง, ป้ายน้องม้วนมุมขวาบน, น้องม้วนโผล่เป็นตัวช่วย, ภาพแทรกสัญญาโดนไฮไลต์
- เสียงพากย์ (v8): ไฟล์ ElevenLabs ทีละบรรทัด → vo/*.wav + vo.js (ความยาว ช่วงพูด ระดับเสียง 12 ครั้ง/วิ) · caps = [{vo, who, parts, at}] → ช็อตยืดตามความยาวเสียง ซับแบ่งตามช่วงหยุดหายใจ ปากตัวละครขยับตามระดับเสียงจริง · การ์ดอ้างเวลาแบบ 'c1' / 'c0+2.5' · mix.py ลดเพลงลงตอนมีเสียงพูด

## ภาพคำศัพท์ที่วาดใหม่แทนภาพซ้ำ (11 ธ.ค. 2569)
`gloss-dedupe.html?<key>` วาด 8 ภาพ: lukkwam khamfong sanam neti aiyakan-chuay thanai-phaendin uthon jamloei
เรนเดอร์: คัดลอกไฟล์ .js ที่ html อ้างถึง (helpers.js bg2.js จาก clip-maker/, chars.js fx2.js mtalk.js จากโฟลเดอร์นี้, ep2fx–ep5fx จาก ep2–ep5/, mascot.js จาก public/) ไว้โฟลเดอร์เดียวกัน แล้ว screenshot 1280x720 ย่อเป็น 720x405 jpg q86 · ใช้ ?key ไม่ใช่ #key (hash ไม่รีโหลด)
กฎ: ทุกคำต้องมีภาพไม่ซ้ำกัน ห้ามใช้เฟรมเดียวกันกับหลายคำ
