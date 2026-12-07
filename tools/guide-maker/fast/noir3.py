import json,urllib.parse
exec(open('noir.py').read().split("S={}")[0])
R='#c0302a'; P='#efe0bd'; P2='#e3d2ad'; L='#8a7458'; B='#b8874a'; G='#c99a4a'
H={}
# รายการทั้งหมด: กองเอกสารคดี 3 แผ่น + คลิปทองเหลือง
H['all']=wrap(f'<rect x="13" y="8" width="24" height="31" rx="1.5" fill="{P2}" transform="rotate(9 25 24)"/><rect x="11" y="8" width="24" height="31" rx="1.5" fill="#e9d7b0" transform="rotate(3 23 24)"/><path d="M9 7 H27 L34 14 V41 H9 Z" fill="{P}"/><path d="M27 7 V14 H34" fill="#d9c79c"/>',-4,
 f'<g stroke="{L}" stroke-width="1.2"><path d="M13 20h16M13 25h16M13 30h10"/></g><rect x="14" y="3.5" width="5" height="11" rx="2.5" fill="none" stroke="{G}" stroke-width="2"/><path d="M13 35 h7" stroke="{R}" stroke-width="1.8"/>')
# สำเร็จ: ตราครั่งแดงมีเครื่องหมายถูก + ริบบิ้น
H['done']=wrap(f'<path d="M17 30 l-4 13 5-3 3 5 3-12z" fill="#8f1f1a"/><path d="M31 30 l4 13-5-3-3 5-3-12z" fill="#8f1f1a"/><path d="M24 5 C30 5 31 9 35 10 C39 12 38 16 41 20 C43 25 39 28 39 32 C37 36 32 35 28 38 C25 40 21 39 18 37 C14 35 10 35 9 30 C8 26 6 23 8 19 C10 15 10 11 14 9 C17 7 20 5 24 5 Z" fill="{R}"/>',6,
 f'<circle cx="24" cy="22" r="10" fill="none" stroke="#8f1f1a" stroke-width="1.4"/><path d="M19 22.5 l3.5 3.5 7-8" fill="none" stroke="#f3e6c8" stroke-width="3"/><path d="M15 13 q3-3 7-3.5" fill="none" stroke="#ff9b8f" stroke-width="1.6" opacity=".8"/>')
# ปักหมุด: หมุดหัวกลมแดง ปักบนกระดาษ
H['pin']=wrap(f'<rect x="9" y="17" width="27" height="24" rx="1" fill="{P}" transform="rotate(-8 22 29)"/><path d="M24 25 L15 41" fill="none" stroke="#6b6b6b" stroke-width="2.4"/><circle cx="28" cy="17" r="10" fill="{R}"/>',0,
 f'<path d="M23 12 q3-4 8-3" fill="none" stroke="#ff9b8f" stroke-width="2" opacity=".9"/><circle cx="33" cy="22" r="2" fill="#8f1f1a" stroke="none"/><g stroke="{L}" stroke-width="1.1"><path d="M13 31h9M14 36h6" transform="rotate(-8 22 29)"/></g>')
# แท็บเอกสาร: แฟ้มคดีมีป้าย CASE
H['folder']=wrap(f'<path d="M5 12 h13 l3 3 h22 v26 H5 Z" fill="{B}"/><rect x="10" y="9" width="27" height="14" rx="1" fill="{P}" transform="rotate(-4 23 16)"/><path d="M5 19 H43 V41 H5 Z" fill="#c8975a"/>',-3,
 f'<rect x="14" y="25" width="20" height="8" rx="1" fill="{P}" stroke="{O}" stroke-width="1"/><path d="M17 29h14" stroke="{R}" stroke-width="1.8"/><path d="M5 19 H43" stroke="#8a5f2c" stroke-width="1.2"/>')
# แท็บเครดิต: เหรียญทองซ้อน
H['coin']=wrap(f'<ellipse cx="20" cy="36" rx="13" ry="5" fill="#a87a32"/><rect x="7" y="29" width="26" height="7" fill="#a87a32"/><ellipse cx="20" cy="29" rx="13" ry="5" fill="{G}"/><circle cx="31" cy="19" r="12" fill="#e2b45a"/>',8,
 f'<circle cx="31" cy="19" r="8.5" fill="none" stroke="#a87a32" stroke-width="1.3"/><text x="31" y="24.5" text-anchor="middle" font-size="14" font-weight="900" fill="#7a5420" font-family="serif" stroke="none">฿</text><path d="M23 13 q3-4 7-5" fill="none" stroke="#fff3cf" stroke-width="1.8" opacity=".8"/><path d="M10 33 q10 3 20 0" fill="none" stroke="#7a5420" stroke-width="1"/>')
# ประเด็นควรทบทวน: แว่นขยายส่องลายนิ้วมือ
H['review']=wrap(f'<rect x="5" y="7" width="24" height="31" rx="1.5" fill="{P}" transform="rotate(-6 17 22)"/><path d="M33 33 l9 9" fill="none" stroke="#6a4224" stroke-width="6"/><circle cx="26" cy="25" r="10" fill="#d8ecf2"/>',0,
 f'<g fill="none" stroke="{R}" stroke-width="1.1"><path d="M21 27 c0-4 2-7 5-7 s5 3 5 6"/><path d="M23 29 c0-4 1-6 3-6 s3 2 3 5"/><path d="M25 31 c0-3 0-5 1-5 s1 2 1 4"/></g><path d="M20 19 q3-3 7-3" fill="none" stroke="#fff" stroke-width="1.6" opacity=".8"/><circle cx="26" cy="25" r="10" fill="none" stroke="{G}" stroke-width="2.2"/>')
# ภาพย่อรายงาน: แผ่นรายงานพิมพ์ดีด คลิป + ตรา CONFIDENTIAL แดง (สูง 64x84)
TH=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 84"><g stroke-linejoin="round" stroke-linecap="round">'
 '<rect x="10" y="7" width="46" height="70" rx="2" fill="#000" opacity=".35" transform="rotate(5 33 42)"/>'
 f'<rect x="9" y="6" width="46" height="70" rx="2" fill="{P2}" stroke="{O}" stroke-width="1.4" transform="rotate(4 32 41)"/>'
 f'<g transform="rotate(-3 32 42)"><rect x="7" y="7" width="46" height="70" rx="2" fill="#f3e6c8" stroke="#f3e6c8" stroke-width="4"/><rect x="7" y="7" width="46" height="70" rx="2" fill="{P}" stroke="{O}" stroke-width="1.5"/>'
 f'<path d="M13 19h20" stroke="{O}" stroke-width="2.6"/><g stroke="{L}" stroke-width="1.6" stroke-dasharray="4 1.6"><path d="M13 28h34M13 34h34M13 40h28M13 46h34M13 52h22"/></g>'
 f'<g transform="rotate(-14 34 63)"><rect x="18" y="57" width="32" height="11" rx="2" fill="none" stroke="{R}" stroke-width="2"/><text x="34" y="65.5" text-anchor="middle" font-size="7.2" font-weight="900" fill="{R}" font-family="Courier New,monospace" letter-spacing=".4">SECRET</text></g>'
 f'<path d="M40 20 C40 26 46 26 46 20 C46 16 44 13 41 13" fill="none" stroke="{R}" stroke-width="1.3" opacity=".75"/></g>'
 f'<rect x="38" y="1.5" width="8" height="19" rx="4" fill="none" stroke="#f3e6c8" stroke-width="5"/><rect x="38" y="1.5" width="8" height="19" rx="4" fill="none" stroke="{G}" stroke-width="2.4"/><rect x="40.5" y="5" width="3" height="13" rx="1.5" fill="none" stroke="{G}" stroke-width="1.6"/>'
 '</g></svg>')
H['thumb']=TH
json.dump(H,open('noir3.json','w'))
open('n3.html','w').write('<body style="background:#1d1d1d;display:flex;flex-wrap:wrap;gap:14px;padding:14px;width:600px;align-items:center">'+''.join(f'<img src="data:image/svg+xml,{urllib.parse.quote(v)}" width="{90 if k=="thumb" else 72}">' for k,v in H.items())+'</body>')
