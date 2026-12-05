# ดูภาพคู่มือในเครื่อง (ใช้ตรวจก่อน commit)

1. เปิดเซิร์ฟเวอร์ทดสอบ:
   `ROOT=$(pwd) ADMIN=1 PORT=3410 nohup node tools/guide-maker/preview/mini2.mjs >/tmp/mini.log 2>&1 &`
2. ทำตาราง JSON ของฉากที่จะดู: `[[0,"slug",ลำดับฉากในไฟล์,"ชื่อฉาก",""], ...]`
3. `python3 tools/guide-maker/preview/grid.py list.json 0 20 out.png` (ตาราง 2 คอลัมน์)
4. `python3 tools/guide-maker/preview/zoom.py out.png slug1 slug2` (ภาพใหญ่ 2 ช่องแรกของแต่ละเรื่อง)

ต้องมี playwright + Pillow (python)
