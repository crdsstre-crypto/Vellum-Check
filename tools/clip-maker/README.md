# ทำคลิป Vellum คลิป (16:9 แบบการ์ตูน)
- `ep1c.html` = หน้าเวที (CSS + กระดาษ + ซับ) · `helpers.js` = ฟังก์ชันวาดฉาก (ถูกฝังใน ep1c.html ด้วย /*HELPERS*/) · `main.js` = ฉาก/บท/ท่าน้องม้วน (แก้ไฟล์นี้ทำตอนใหม่)
- น้องม้วนพูดได้: ปากขยับตามจำนวนตัวอักษรในซับ (12 ตัว/วิ) กะพริบตาเอง ไม่มีท่าขยับวนตลอดเวลา (ผู้ใช้เวียนหัว) — ขยับเฉพาะตอนมีเหตุ: hop / wave / เดิน (to:[x,y]) / หันซ้าย (f:1) / กล้องใกล้ (cam:'c')
- ของในฉากโผล่แบบ R(beat, delay, kind, html, style, untilBeat): pop write drop swing flip pin stamp gavel → มีเสียงประกอบอัตโนมัติ
- ใช้: copy ไฟล์ทั้งหมด + public/mascot.js ไปโฟลเดอร์งาน → `python3 shots.py` (ภาพท้ายฉาก) → `python3 sheet.py` → `python3 render.py` → `python3 music2.py` → concat parts + ใส่ music.wav
- ฟอนต์ไทยมีแค่ Loma · ไม่มีเสียงพากย์ (ไม่มี TTS ไทย)
