# ทำคลิป Vellum คลิป (16:9)
1. `mkdir /home/claude/clipN && cp tools/clip-maker/* public/mascot.js public/mascot.css /home/claude/clipN/`
2. คัดลอก `ep1.html` เป็นตอนใหม่ แก้อาร์เรย์ `S` (ฉาก = ภาพ + beats คำพูด) · ความยาวแต่ละ beat คำนวณจากจำนวนตัวอักษร (ใส่ `d:` เองได้)
3. `python3 shots.py` ดูภาพท้ายแต่ละฉาก → `python3 render.py` (ไฟล์ละฉากใน parts/) → `python3 music.py` (ดนตรีสังเคราะห์ + เสียงป๊อป) → concat + ใส่เสียง (ดูคำสั่งใน PROJECT_NOTES)
4. ฟอนต์ไทยในเครื่องนี้มีแค่ Loma (โหลดฟอนต์เว็บไม่ได้) · ไม่มีเสียงพากย์ (ไม่มี TTS ไทย) ใช้กรอบคำพูดเป็นซับแทน
