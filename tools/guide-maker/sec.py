import sys,re
# พิมพ์ตัวบท "ทั้งมาตรา" (จนถึงหัวมาตราถัดไป) — ห้ามตัดเหลือไม่กี่ร้อยตัว
# เคยตัดที่ 600 ตัว ทำให้คู่มือ ~200 เรื่องเขียนผิดว่า "ตัวบทในคลังถูกตัด" ทั้งที่ตัวบทครบ (แก้ 4 ธ.ค. 69)
f,secs=sys.argv[1],sys.argv[2:]
t=open(f).read()
th=str.maketrans('0123456789','๐๑๒๓๔๕๖๗๘๙')
HEAD=r'\nมาตรา\s+[๐-๙/]+(?:\s(?:ทวิ|ตรี|จัตวา|เบญจ|ฉ|สัตต|อัฏฐ|นว|ทศ))?(?:\[[๐-๙0-9]+\])?[\xa0 ]'
for s in secs:
    m=re.search(r'\nมาตรา\s+'+re.escape(s.translate(th))+r'(?:\[[0-9๐-๙]+\])?(?:\s|$)',t)
    if not m: print('##',s,'NOT FOUND'); continue
    e=re.search(HEAD,t[m.end():])
    body=t[m.end():m.end()+(e.start() if e else 4000)]
    print('##',s,re.sub(r'\s+',' ',body).strip()); print()
