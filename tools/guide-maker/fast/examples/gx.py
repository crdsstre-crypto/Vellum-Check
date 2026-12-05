# ชุด 232–236: ตัวช่วยใหม่ GLOW (แสงนุ่มรอบของสำคัญ) + SKYWIN (หน้าต่างบอกเวลา เช้า/บ่าย/ค่ำ)
from pk import K
def GLOW(x,y,r=22,c='#fff7cc',op=.55):
  return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op*.35}"/><circle cx="{x}" cy="{y}" r="{r*.6}" fill="{c}" opacity="{op*.45}"/>'
def SKYWIN(x,y,t='day',w=50,h=40):
  sky={'day':('#bfe6fb','#eaf7ff'),'dusk':('#f9a8d4','#fde68a'),'night':('#1e1b4b','#4338ca')}[t]
  s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{sky[1]}"/><rect x="{x}" y="{y}" width="{w}" height="{h/2}" rx="3" fill="{sky[0]}"/>'
  if t=='night': s+=''.join(f'<circle cx="{x+6+i*9}" cy="{y+6+(i%2)*7}" r=".9" fill="#fff"/>' for i in range(5))+f'<circle cx="{x+w-10}" cy="{y+10}" r="5" fill="#fef3c7"/>'
  elif t=='dusk': s+=f'<circle cx="{x+w/2}" cy="{y+h*.62}" r="7" fill="#fb923c"/>'
  else: s+=f'<circle cx="{x+10}" cy="{y+9}" r="5" fill="#fde047"/>'
  return s+f'<path d="M{x+w/2} {y}v{h}M{x} {y+h/2}h{w}" stroke="#fff" stroke-width="2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="none" stroke="#94a3b8" stroke-width="2"/>'
# ชุด 237–241: BILL (ตั๋วแลกเงินมีต้นขั้วรอยปรุ) + FLOW (ลูกศรประบอกเส้นทางเงิน/ตั๋ว ระหว่างคน)
def BILL(x,y,amt,rot=0,c='#0f766e',w=74,h=40,note=None,nc='#b91c1c'):
  s=f'<g transform="translate({x} {y}) rotate({rot})"><g filter="url(#wsh{K})"><rect width="{w}" height="{h}" rx="3" fill="#fffdf6"/></g><rect width="{w}" height="9" rx="3" fill="{c}"/>'
  s+=f'<text x="4" y="7" font-size="5" font-weight="900" fill="#fff" font-family="sans-serif">ตั๋วแลกเงิน</text><path d="M{w-14} 0v{h}" stroke="{c}" stroke-dasharray="2 2"/>'
  s+=f'<text x="6" y="{h/2+5}" font-size="7" font-weight="900" fill="#334155" font-family="sans-serif">{amt}</text><path d="M6 {h-6}q6-5 10 0t10-2" stroke="#1d4ed8" fill="none"/>'
  if note: s+=f'<text x="6" y="{h-10}" font-size="4.6" font-weight="900" fill="{nc}" font-family="sans-serif">{note}</text>'
  return s+'</g>'
def FLOW(x0,y0,x1,y1,c='#0f766e',lab=None):
  mx,my=(x0+x1)/2,min(y0,y1)-14
  s=f'<path d="M{x0} {y0}Q{mx} {my} {x1} {y1}" stroke="{c}" stroke-width="2" fill="none" stroke-dasharray="4 3" class="cm-blink"/><circle cx="{x1}" cy="{y1}" r="3" fill="{c}"/>'
  if lab: s+=f'<rect x="{mx-16}" y="{my-2}" width="32" height="10" rx="5" fill="#fff" stroke="{c}"/><text x="{mx}" y="{my+5.6}" text-anchor="middle" font-size="5" font-weight="900" fill="{c}" font-family="sans-serif">{lab}</text>'
  return s
# ชุด 242–246: STEPS (แถบขั้นตอนบอกว่าอยู่ขั้นไหน) + VOTE (ป้ายนับเสียง เห็นด้วย/ไม่เห็นด้วย) + TABLE (โต๊ะประชุมมีเก้าอี้)
def STEPS(x,y,labels,active=0,c='#7c3aed',gap=38):
  s=f'<path d="M{x} {y}h{gap*(len(labels)-1)}" stroke="#cbd5e1" stroke-width="3"/>'
  if active: s+=f'<path d="M{x} {y}h{gap*active}" stroke="{c}" stroke-width="3"/>'
  for i,t in enumerate(labels):
    on=i<=active; s+=f'<circle cx="{x+i*gap}" cy="{y}" r="5" fill="{c if on else "#fff"}" stroke="{c}" stroke-width="2"/>'
    s+=f'<text x="{x+i*gap}" y="{y+12}" text-anchor="middle" font-size="4.8" font-weight="900" fill="{c if on else "#64748b"}" font-family="sans-serif">{t}</text>'
  return s
def VOTE(x,y,yes,no,c='#16a34a'):
  return (f'<g transform="translate({x} {y})"><rect x="-22" y="-12" width="44" height="22" rx="6" fill="#fff" stroke="#cbd5e1"/>'
   f'<text x="-11" y="3" text-anchor="middle" font-size="8" font-weight="900" fill="{c}" font-family="sans-serif">✓{yes}</text>'
   f'<text x="11" y="3" text-anchor="middle" font-size="8" font-weight="900" fill="#dc2626" font-family="sans-serif">✗{no}</text></g>')
def TABLE(x,y=146,w=110,n=4,c='#a16207',chairs=('#64748b',)):
  s=f'<ellipse cx="{x}" cy="{y-12}" rx="{w/2}" ry="9" fill="{c}"/><rect x="{x-3}" y="{y-12}" width="6" height="12" fill="{c}"/>'
  for i in range(n):
    cx=x-w/2+12+i*(w-24)/max(n-1,1); cc=chairs[i%len(chairs)]
    s=f'<rect x="{cx-7}" y="{y-34}" width="14" height="16" rx="3" fill="{cc}"/>'+s
  return s
# ชุด 247–251: ZOOM (แว่นขยายซูมตัวเลขสำคัญบนเอกสาร) + SEAL (ตรายางใหญ่เอียง เช่น อนุมัติ/จดแล้ว)
def ZOOM(x,y,t,r=17,c='#0f172a',fc='#b91c1c'):
  return (f'<g filter="url(#wsh{K})"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/></g><circle cx="{x}" cy="{y}" r="{r}" fill="#f8fafc" stroke="{c}" stroke-width="3"/>'
   f'<path d="M{x+r*.7} {y+r*.7}l9 9" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
   f'<text x="{x}" y="{y+3}" text-anchor="middle" font-size="{max(6.5,r*.42):.1f}" font-weight="900" fill="{fc}" font-family="sans-serif">{t}</text>')
def SEAL(x,y,t,c='#dc2626',rot=-12,w=56):
  return (f'<g transform="translate({x} {y}) rotate({rot})" opacity=".85"><rect x="{-w/2}" y="-10" width="{w}" height="20" rx="4" fill="none" stroke="{c}" stroke-width="2.4"/>'
   f'<rect x="{-w/2+3}" y="-7" width="{w-6}" height="14" rx="3" fill="none" stroke="{c}" stroke-width=".8"/><text y="3.4" text-anchor="middle" font-size="8" font-weight="900" fill="{c}" font-family="sans-serif">{t}</text></g>')
# ชุด 252–256: CHAT (มือถือมีบับเบิลแชตซ้าย/ขวา อ่านได้) + CHIP (ป้ายแท็กเล็ก เช่น #โฆษณา ®)
def CHAT(x,y,msgs,w=70,h=96,c='#0f172a'):
  s=f'<g filter="url(#wsh{K})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}"/></g><rect x="{x+4}" y="{y+8}" width="{w-8}" height="{h-14}" rx="5" fill="#f1f5f9"/>'
  yy=y+16
  for side,t in msgs:
    bw=min(w-14,len(t)*3.1+10); bx=x+7 if side=='l' else x+w-7-bw; bc='#fff' if side=='l' else '#bbf7d0'
    s+=f'<rect x="{bx}" y="{yy}" width="{bw}" height="11" rx="5" fill="{bc}" stroke="#cbd5e1" stroke-width=".5"/><text x="{bx+5}" y="{yy+7.6}" font-size="5" font-weight="900" fill="#334155" font-family="sans-serif">{t}</text>'
    yy+=15
  return s
def CHIP(x,y,t,c='#7c3aed',fg='#fff'):
  w=len(t)*4.2+12
  return f'<rect x="{x}" y="{y-7}" width="{w}" height="13" rx="6.5" fill="{c}"/><text x="{x+w/2}" y="{y+2.4}" text-anchor="middle" font-size="6.5" font-weight="900" fill="{fg}" font-family="sans-serif">{t}</text>'
# ชุด 257–261: HANGTAG (ป้ายแขวนแกว่งได้ บอกราคา/สถานะ) + RIBBON (ริบบิ้นแบนเนอร์ปลายแฉก)
def HANGTAG(x,y,t,c='#f59e0b',fg='#1f2937'):
  w=len(t)*4.4+14
  return (f'<g class="cm-bob"><path d="M{x} {y-14}v8" stroke="#64748b" stroke-width="1"/><g transform="translate({x} {y}) rotate(-6)">'
   f'<path d="M{-w/2} -6h{w-6}l6 6-6 6h{-(w-6)}z" fill="{c}"/><circle cx="{w/2-5}" cy="0" r="1.6" fill="#fff"/>'
   f'<text x="-2" y="2.6" text-anchor="middle" font-size="6.5" font-weight="900" fill="{fg}" font-family="sans-serif">{t}</text></g></g>')
def RIBBON(x,y,t,c='#7c3aed',w=None):
  w=w or len(t)*4.6+20
  return (f'<path d="M{x-w/2-8} {y-6}h8v12h-8l4-6z" fill="{c}" opacity=".7"/><path d="M{x+w/2} {y-6}h8l-4 6 4 6h-8z" fill="{c}" opacity=".7"/>'
   f'<rect x="{x-w/2}" y="{y-8}" width="{w}" height="16" rx="2" fill="{c}"/><text x="{x}" y="{y+3}" text-anchor="middle" font-size="7" font-weight="900" fill="#fff" font-family="sans-serif">{t}</text>')
# ชุด 262–266: ROUTE (เส้นทางมีหมุดและชื่อจุด บอกเส้นทางขนส่ง) + CRACK (รอยแตกบนของ)
def ROUTE(pts,labels=None,c='#0f766e'):
  d='M'+' L'.join(f'{x} {y}' for x,y in pts)
  s=f'<path d="{d}" stroke="#fff" stroke-width="5" fill="none" stroke-linejoin="round"/><path d="{d}" stroke="{c}" stroke-width="2.4" fill="none" stroke-dasharray="5 3" stroke-linejoin="round"/>'
  for i,(x,y) in enumerate(pts):
    s+=f'<path d="M{x} {y}c-5-6-6-9-6-11a6 6 0 0 1 12 0c0 2-1 5-6 11z" fill="{c}"/><circle cx="{x}" cy="{y-11}" r="2.2" fill="#fff"/>'
    if labels and i<len(labels) and labels[i]: s+=f'<text x="{x}" y="{y+9}" text-anchor="middle" font-size="6.5" font-weight="900" fill="{c}" font-family="sans-serif">{labels[i]}</text>'
  return s
def CRACK(x,y,s=1,c='#334155'):
  return f'<path d="M{x} {y}l{4*s} {6*s}l{-3*s} {5*s}l{5*s} {6*s}M{x+4*s} {y+6*s}l{6*s} {2*s}" stroke="{c}" stroke-width="1.4" fill="none"/>'
# ชุด 267–271: TAPE (เทปกั้นลายทแยงมีข้อความ) + STICKER (สติกเกอร์วงกลมขอบหยัก เช่น ยึดแล้ว/ตรวจแล้ว)
def TAPE(x0,x1,y,t,c='#facc15',fg='#1f2937'):
  w=x1-x0; s=f'<rect x="{x0}" y="{y-6}" width="{w}" height="12" fill="{c}"/>'+''.join(f'<path d="M{x0+i*12} {y+6}l8-12" stroke="{fg}" stroke-width="3" opacity=".25"/>' for i in range(int(w/12)))
  return s+f'<rect x="{x0+w/2-len(t)*2.4-4}" y="{y-5}" width="{len(t)*4.8+8}" height="10" fill="{c}"/><text x="{x0+w/2}" y="{y+2.6}" text-anchor="middle" font-size="6.5" font-weight="900" fill="{fg}" font-family="sans-serif">{t}</text>'
def STICKER(x,y,t,c='#dc2626',r=13):
  import math
  pts=' '.join(f'{x+(r+(2 if i%2 else 0))*math.cos(i*math.pi/10):.1f},{y+(r+(2 if i%2 else 0))*math.sin(i*math.pi/10):.1f}' for i in range(20))
  return f'<polygon points="{pts}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r-3}" fill="none" stroke="#fff" stroke-width=".8"/><text x="{x}" y="{y+2.6}" text-anchor="middle" font-size="6.5" font-weight="900" fill="#fff" font-family="sans-serif">{t}</text>'
# GOAT: แพะน่ารักมีหน้า เขา หู เครา คาบผักสลัด (แก้ตามที่ผู้ใช้ขอ ชุด 265)
def GOAT(x,y,s=1,flip=False):
  f=-1 if flip else 1
  legs=''.join(f'<rect x="{lx}" y="10" width="7" height="20" rx="3" fill="#f5f0e6"/><rect x="{lx}" y="27" width="7" height="5" rx="2" fill="#57534e"/>' for lx in (-22,-11,8,18))
  return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><ellipse cx="0" cy="34" rx="34" ry="5" fill="#000" opacity=".12"/>'+legs+
   '<path d="M-30 -6q-8-8-4-14" stroke="#e7e2d8" stroke-width="5" stroke-linecap="round" fill="none"/>'
   '<ellipse cx="0" cy="0" rx="32" ry="18" fill="#fffdf8" stroke="#d6cfc2" stroke-width="1.5"/><ellipse cx="-6" cy="-4" rx="14" ry="7" fill="#fff" opacity=".7"/>'
   '<path d="M20 -8q10-10 14-22" stroke="#fffdf8" stroke-width="14" stroke-linecap="round" fill="none"/><g transform="translate(36 -30)">'
   '<path d="M-6 -10q-6-14 4-18" stroke="#a8a29e" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M4 -10q2-14 12-14" stroke="#a8a29e" stroke-width="4" stroke-linecap="round" fill="none"/>'
   '<ellipse cx="-14" cy="-4" rx="8" ry="4" fill="#f5d0c5" transform="rotate(-25 -14 -4)"/><ellipse cx="16" cy="-4" rx="8" ry="4" fill="#f5d0c5" transform="rotate(25 16 -4)"/>'
   '<ellipse cx="0" cy="2" rx="13" ry="15" fill="#fffdf8" stroke="#d6cfc2" stroke-width="1.5"/><ellipse cx="0" cy="11" rx="9" ry="7" fill="#fde7e1"/>'
   '<circle cx="-5" cy="-1" r="2.6" fill="#1f2937"/><circle cx="5" cy="-1" r="2.6" fill="#1f2937"/><circle cx="-4.2" cy="-1.8" r=".9" fill="#fff"/><circle cx="5.8" cy="-1.8" r=".9" fill="#fff"/>'
   '<circle cx="-9" cy="5" r="2.4" fill="#fda4af" opacity=".7"/><circle cx="9" cy="5" r="2.4" fill="#fda4af" opacity=".7"/><path d="M-2 10q2 2 4 0" stroke="#9f6b5a" stroke-width="1.2" fill="none"/>'
   '<path d="M-3 17q3 9 6 0z" fill="#e7e2d8"/><path d="M4 13q10-6 16 2q-4 8-14 4z" fill="#4ade80" stroke="#16a34a" stroke-width="1"/></g></g>')
# ชุด 272–276: MONEYFLOW (เหรียญไหลตามลูกศร บอกเงินไหลไปทางไหน) + SIREN (ไฟไซเรนกระพริบ)
def MONEYFLOW(x0,y0,x1,y1,n=4,c='#16a34a'):
  s=f'<path d="M{x0} {y0}L{x1} {y1}" stroke="{c}" stroke-width="2" stroke-dasharray="3 3"/><path d="M{x1} {y1}l-7 -4v8z" fill="{c}" transform="rotate(0)"/>'
  for i in range(n):
    t=(i+.5)/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
    s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.4" fill="#facc15" stroke="#a16207"/><text x="{x:.0f}" y="{y+2:.0f}" text-anchor="middle" font-size="5" font-weight="900" fill="#713f12" font-family="sans-serif">฿</text>'
  return s
def SIREN(x,y,c='#ef4444'):
  return (f'<rect x="{x-9}" y="{y}" width="18" height="5" rx="1" fill="#334155"/><path d="M{x-7} {y}q0-12 7-12t7 12z" fill="{c}"/>'
   f'<g class="cm-blink"><path d="M{x-14} {y-10}l-6-3M{x+14} {y-10}l6-3M{x} {y-16}v-6" stroke="{c}" stroke-width="2"/></g>')

def BELL(x,y,s=1):
  # กริ่งเคาน์เตอร์โรงแรม มีประกายและเงาสะท้อน
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="12" rx="20" ry="4" fill="#000" opacity=".15"/>'
   '<rect x="-19" y="6" width="38" height="6" rx="3" fill="#78716c"/><path d="M-15 6a15 15 0 0 1 30 0z" fill="#fbbf24"/>'
   '<path d="M-9 1a10 12 0 0 1 7-8" stroke="#fff" stroke-width="2.5" stroke-linecap="round" fill="none" opacity=".8"/>'
   '<rect x="-2" y="-14" width="4" height="6" fill="#a16207"/><circle cx="0" cy="-15" r="4" fill="#fde68a" stroke="#a16207"/>'
   '<path d="M20 -16l5-4M24 -8h6M-20 -16l-5-4" stroke="#f59e0b" stroke-width="2" stroke-linecap="round"/></g>')

def CRANE(x,y,s=1,c='#f59e0b'):
  # ทาวเวอร์เครน โครงถัก แขนยื่น ตะขอแขวนคาน
  mast=''.join(f'<path d="M-5 {yy}l10 -12M5 {yy}l-10 -12" stroke="{c}" stroke-width="1.4"/>' for yy in range(0,-108,-12))
  jib=''.join(f'<path d="M{xx} -116l6 -6l6 6" stroke="{c}" stroke-width="1.2" fill="none"/>' for xx in range(-30,72,12))
  return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-6" y="-108" width="12" height="108" fill="none" stroke="{c}" stroke-width="2"/>'+mast+
   f'<rect x="-32" y="-122" width="106" height="6" fill="none" stroke="{c}" stroke-width="2"/>'+jib+
   f'<rect x="-30" y="-116" width="14" height="10" fill="#57534e"/><rect x="-4" y="-132" width="12" height="12" rx="2" fill="{c}"/><rect x="-2" y="-130" width="8" height="5" fill="#bae6fd"/>'
   f'<path d="M58 -116v46" stroke="#334155" stroke-width="1.2"/><path d="M55 -70h6l-3 6z" fill="#334155"/><rect x="40" y="-62" width="38" height="6" fill="#94a3b8"/></g>')

def OWL(x,y,s=1,c='#a16207'):
  # นกฮูกตัวเล็ก ขนอก ตากลมแวว แก้ม เท้าเกาะกิ่ง
  feathers=''.join(f'<path d="M{fx} {fy}q3 3 6 0" stroke="#78350f" stroke-width="1" fill="none" opacity=".5"/>' for fx,fy in ((-6,6),(0,6),(-3,11),(3,11),(-6,16),(0,16)))
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-18 24h36" stroke="#78350f" stroke-width="4" stroke-linecap="round"/>'
   f'<ellipse cx="0" cy="8" rx="13" ry="16" fill="{c}"/><ellipse cx="0" cy="12" rx="8" ry="10" fill="#fde68a"/>'+feathers+
   f'<path d="M-12 -4l-3 -10l8 5zM12 -4l3 -10l-8 5z" fill="{c}"/><circle cx="-5" cy="-1" r="5.5" fill="#fff"/><circle cx="5" cy="-1" r="5.5" fill="#fff"/>'
   '<circle cx="-4.5" cy="-1" r="3" fill="#1c1917"/><circle cx="5.5" cy="-1" r="3" fill="#1c1917"/><circle cx="-3.5" cy="-2.2" r="1" fill="#fff"/><circle cx="6.5" cy="-2.2" r="1" fill="#fff"/>'
   '<path d="M-1.5 4l1.5 3l1.5 -3z" fill="#f97316"/><ellipse cx="-9" cy="5" rx="2.5" ry="1.5" fill="#fb7185" opacity=".5"/><ellipse cx="9" cy="5" rx="2.5" ry="1.5" fill="#fb7185" opacity=".5"/>'
   '<path d="M-5 23v-2M-3 23v-2M3 23v-2M5 23v-2" stroke="#f97316" stroke-width="1.5"/></g>')

def ENVFLY(x0,y0,x1,y1,n=3,c='#2563eb'):
  # ซองจดหมายลอยตามเส้นโค้งเป็นจุดๆ
  out=f'<path d="M{x0} {y0}Q{(x0+x1)/2} {min(y0,y1)-26} {x1} {y1}" stroke="{c}" stroke-width="1.6" stroke-dasharray="3 4" fill="none" opacity=".6"/>'
  for i in range(n):
    t=(i+1)/(n+1); mx=(x0+x1)/2; my=min(y0,y1)-26
    px=(1-t)**2*x0+2*(1-t)*t*mx+t*t*x1; py=(1-t)**2*y0+2*(1-t)*t*my+t*t*y1
    out+=(f'<g transform="translate({px:.0f} {py:.0f}) rotate({-14+i*12})"><rect x="-10" y="-7" width="20" height="14" rx="2" fill="#fff" stroke="{c}" stroke-width="1.5"/>'
          f'<path d="M-10 -7l10 8l10-8" stroke="{c}" stroke-width="1.3" fill="none"/></g>')
  return out

def DAYRING(x,y,d,t,frac=.7,c='#e11d48',r=22):
  # วงนับวันถอยหลัง ตัวเลขกลางวง
  import math
  a=2*math.pi*frac; ex=x+r*math.sin(a); ey=y-r*math.cos(a); big=1 if frac>.5 else 0
  return (f'<g><circle cx="{x}" cy="{y}" r="{r+5}" fill="#fff" opacity=".9"/><circle cx="{x}" cy="{y}" r="{r}" stroke="#e5e7eb" stroke-width="5" fill="none"/>'
   f'<path d="M{x} {y-r}A{r} {r} 0 {big} 1 {ex:.1f} {ey:.1f}" stroke="{c}" stroke-width="5" stroke-linecap="round" fill="none"/>'
   f'<text x="{x}" y="{y+3}" text-anchor="middle" font-size="13" font-weight="900" fill="{c}">{d}</text>'
   f'<text x="{x}" y="{y+13}" text-anchor="middle" font-size="6.5" font-weight="700" fill="#475569">{t}</text></g>')

def SQUIRREL(x,y,s=1,c='#c2763a'):
  # กระรอกถือลูกโอ๊ก หางพุ่ม ตาวาว แก้ม หูมีขนปลาย
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="2" cy="26" rx="18" ry="3" fill="#000" opacity=".12"/>'
   f'<path d="M10 22q22-4 18-26q-3-16-16-12q8 6 4 16q-4 10-12 14z" fill="{c}"/><path d="M14 4q6 6 2 14" stroke="#fed7aa" stroke-width="2" fill="none" opacity=".7"/>'
   f'<ellipse cx="0" cy="14" rx="10" ry="12" fill="{c}"/><ellipse cx="-1" cy="17" rx="6" ry="8" fill="#fed7aa"/>'
   f'<circle cx="-2" cy="-2" r="9" fill="{c}"/><path d="M-9 -8l-2-8l5 5zM3 -9l2-8l2 7z" fill="{c}"/><path d="M-11 -16l1 -2M5 -17l1-2" stroke="#7c2d12" stroke-width="1.2"/>'
   '<circle cx="-5" cy="-3" r="2.6" fill="#1c1917"/><circle cx="1" cy="-3" r="2.6" fill="#1c1917"/><circle cx="-4.2" cy="-4" r=".9" fill="#fff"/><circle cx="1.8" cy="-4" r=".9" fill="#fff"/>'
   '<ellipse cx="-2" cy="1" rx="1.6" ry="1.1" fill="#7c2d12"/><ellipse cx="-9" cy="1" rx="2.2" ry="1.3" fill="#fb7185" opacity=".55"/><ellipse cx="5" cy="1" rx="2.2" ry="1.3" fill="#fb7185" opacity=".55"/>'
   '<g transform="translate(-6 12)"><ellipse rx="4" ry="5" fill="#a16207"/><path d="M-4 -3q4-5 8 0z" fill="#713f12"/></g><path d="M-10 12q2 2 6 0M-2 12q-2 2-4 0" stroke="#7c2d12" stroke-width="1.3" fill="none"/></g>')

def CHEQUE(x,y,amt,c='#0e7490',rot=-6):
  # เช็คธนาคาร มีแถบหัว ช่องจำนวนเงิน ลายเซ็น
  return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="2" y="3" width="76" height="34" rx="3" fill="#000" opacity=".12"/>'
   f'<rect width="76" height="34" rx="3" fill="#f0fdfa" stroke="{c}" stroke-width="1.6"/><rect width="76" height="8" rx="3" fill="{c}"/>'
   f'<text x="5" y="6.5" font-size="5.5" fill="#fff" font-weight="700">BANK CHEQUE</text><path d="M6 16h34M6 22h26" stroke="#99f6e4" stroke-width="2"/>'
   f'<rect x="44" y="12" width="28" height="11" rx="2" fill="#fff" stroke="{c}"/><text x="58" y="20.5" text-anchor="middle" font-size="7" font-weight="900" fill="{c}">{amt}</text>'
   f'<path d="M46 30q4-5 7 0t7 0t6-2" stroke="#334155" stroke-width="1.2" fill="none"/></g>')

def DOUBLE(x,y,t='×2',c='#dc2626'):
  # ป้ายโทษสองเท่า ซ้อนเงาสองชั้น
  return (f'<g transform="translate({x} {y})"><rect x="-18" y="-14" width="36" height="28" rx="6" fill="{c}" opacity=".25" transform="translate(6 5)"/>'
   f'<rect x="-18" y="-14" width="36" height="28" rx="6" fill="{c}" opacity=".5" transform="translate(3 2.5)"/>'
   f'<rect x="-18" y="-14" width="36" height="28" rx="6" fill="{c}"/><text y="6" text-anchor="middle" font-size="16" font-weight="900" fill="#fff">{t}</text></g>')

def HEDGEHOG(x,y,s=1,c='#8b5e3c'):
  # เม่นตัวกลม หนามเป็นชั้น หน้าครีม ตาวาว แก้ม จมูกดำ
  sp=''.join(f'<path d="M{-14+i*5} {-6+abs(i-3)*2}l-3 -9l7 5z" fill="{c}"/>' for i in range(7))
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="14" rx="20" ry="3" fill="#000" opacity=".12"/>'+sp+
   f'<ellipse cx="-2" cy="2" rx="18" ry="12" fill="{c}"/><path d="M-12 -4q4-4 8 0M-2 -6q4-4 8 0M6 -3q4-4 8 0" stroke="#5c3a20" stroke-width="1.2" fill="none"/>'
   '<path d="M10 -2q12 2 14 9q-6 5-16 3z" fill="#fde7c8"/><circle cx="24" cy="7" r="2" fill="#1c1917"/>'
   '<circle cx="14" cy="2" r="2.2" fill="#1c1917"/><circle cx="14.7" cy="1.3" r=".8" fill="#fff"/><ellipse cx="16" cy="7" rx="2.2" ry="1.3" fill="#fb7185" opacity=".55"/>'
   '<path d="M-10 13v2M-4 13v2M4 13v2M10 13v2" stroke="#5c3a20" stroke-width="2" stroke-linecap="round"/></g>')

def FACESCAN(x,y,c='#2563eb'):
  # มือถือสแกนใบหน้า กรอบมุม เส้นสแกน ติ๊กถูก
  return (f'<g transform="translate({x} {y})"><rect x="-18" y="-32" width="36" height="64" rx="7" fill="#1e293b"/><rect x="-15" y="-27" width="30" height="52" rx="4" fill="#e0f2fe"/>'
   '<circle cx="0" cy="-6" r="8" fill="#fcd9b6"/><path d="M-10 14q10-12 20 0" fill="#fcd9b6"/>'
   f'<path d="M-12 -20v-4h4M12 -20v-4h-4M-12 8v4h4M12 8v4h-4" stroke="{c}" stroke-width="2" fill="none"/>'
   f'<path d="M-12 -4h24" stroke="{c}" stroke-width="1.5" opacity=".7"/><circle cx="12" cy="20" r="6" fill="#16a34a"/><path d="M9 20l2 2l4-4" stroke="#fff" stroke-width="1.6" fill="none"/></g>')

def RECALL(x,y,c='#dc2626'):
  # กล่องสินค้าพร้อมลูกศรวนกลับ ป้าย RECALL
  return (f'<g transform="translate({x} {y})"><path d="M-20 -8l20-10l20 10v22l-20 10l-20-10z" fill="#fde68a" stroke="#a16207" stroke-width="1.6"/>'
   '<path d="M-20 -8l20 10l20-10M0 2v22" stroke="#a16207" stroke-width="1.4" fill="none"/>'
   f'<path d="M-30 -14a30 30 0 0 1 52 -8" stroke="{c}" stroke-width="2.6" fill="none"/><path d="M24 -28l-1 10l-9 -4z" fill="{c}"/>'
   f'<rect x="-22" y="16" width="44" height="12" rx="3" fill="{c}"/><text y="25" text-anchor="middle" font-size="7.5" font-weight="900" fill="#fff">RECALL</text></g>')

def OTTER(x,y,s=1,c='#92603a'):
  # นากลอยตัวถือเปลือกหอย หน้าครีม หนวด แก้ม ตาวาว
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 12q-8 2-12 -4" stroke="{c}" stroke-width="6" stroke-linecap="round" fill="none"/>'
   f'<ellipse cx="0" cy="8" rx="22" ry="11" fill="{c}"/><ellipse cx="2" cy="6" rx="12" ry="7" fill="#e7c9a6"/>'
   f'<circle cx="18" cy="-4" r="10" fill="{c}"/><ellipse cx="21" cy="-1" rx="6.5" ry="5" fill="#f3dcc0"/><circle cx="11" cy="-12" r="2.6" fill="{c}"/><circle cx="25" cy="-12" r="2.6" fill="{c}"/>'
   '<circle cx="15" cy="-6" r="1.8" fill="#1c1917"/><circle cx="23" cy="-6" r="1.8" fill="#1c1917"/><circle cx="15.6" cy="-6.6" r=".6" fill="#fff"/><circle cx="23.6" cy="-6.6" r=".6" fill="#fff"/>'
   '<ellipse cx="19" cy="-2" rx="2" ry="1.4" fill="#3f2a1a"/><path d="M13 -1h-6M13 1h-5M25 -1h6M25 1h5" stroke="#3f2a1a" stroke-width=".6"/>'
   '<ellipse cx="12" cy="0" rx="2" ry="1.2" fill="#fb7185" opacity=".55"/><ellipse cx="26" cy="0" rx="2" ry="1.2" fill="#fb7185" opacity=".55"/>'
   '<path d="M2 2q6-6 10 0z" fill="#fbcfe8" stroke="#db2777" stroke-width=".8"/><path d="M-6 16q-4 4-8 2M8 17q4 4 8 2" stroke="#3f2a1a" stroke-width="2.5" stroke-linecap="round" fill="none"/></g>')

def COURTHOUSE(x,y,s=1,c='#64748b'):
  # อาคารศาล หน้าจั่ว เสา 4 ต้น บันได ธง
  cols=''.join(f'<rect x="{-26+i*16}" y="-30" width="6" height="30" fill="#f8fafc" stroke="{c}" stroke-width="1"/>' for i in range(4))
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -30l36-20l36 20z" fill="#e2e8f0" stroke="{c}" stroke-width="1.5"/><circle cy="-38" r="4" fill="#fbbf24"/>'
   f'<rect x="-34" y="-32" width="68" height="4" fill="{c}"/>'+cols+f'<rect x="-38" y="0" width="76" height="4" fill="{c}"/><rect x="-42" y="4" width="84" height="4" fill="#94a3b8"/>'
   f'<path d="M30 -46v-18" stroke="#334155" stroke-width="1.2"/><path d="M30 -64h12l-3 4l3 4h-12z" fill="#dc2626"/></g>')

def CROWD(x,y,n=5,c='#f97316'):
  # กลุ่มคนตัวเล็กเรียงสองแถว แทนสมาชิกกลุ่ม
  out=''
  for i in range(n):
    px=x+(i%3)*18+(9 if i>=3 else 0); py=y+(14 if i>=3 else 0); col=c if i%2==0 else '#fb7185'
    out+=f'<g transform="translate({px} {py})"><circle r="5" fill="#fcd9b6"/><path d="M-7 14q0-9 7-9t7 9z" fill="{col}"/></g>'
  return out

def PANDA(x,y,s=1):
  # แพนด้านั่งกอดไผ่ หูดำ ตาดำ แก้มชมพู
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="18" ry="3" fill="#000" opacity=".12"/>'
   '<ellipse cx="0" cy="10" rx="15" ry="13" fill="#fafafa" stroke="#e5e5e5"/><ellipse cx="-11" cy="18" rx="6" ry="5" fill="#262626"/><ellipse cx="11" cy="18" rx="6" ry="5" fill="#262626"/>'
   '<path d="M-14 4q8 6 14 2q6 4 14 -2" stroke="#262626" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M10 -4v26" stroke="#65a30d" stroke-width="3"/><path d="M10 2l7-4M10 10l-6-3" stroke="#84cc16" stroke-width="2.5" stroke-linecap="round"/>'
   '<circle cx="0" cy="-10" r="12" fill="#fafafa" stroke="#e5e5e5"/><circle cx="-9" cy="-20" r="4" fill="#262626"/><circle cx="9" cy="-20" r="4" fill="#262626"/>'
   '<ellipse cx="-5" cy="-11" rx="3.2" ry="4" fill="#262626" transform="rotate(-20 -5 -11)"/><ellipse cx="5" cy="-11" rx="3.2" ry="4" fill="#262626" transform="rotate(20 5 -11)"/>'
   '<circle cx="-4.5" cy="-11.5" r="1.3" fill="#fff"/><circle cx="5.5" cy="-11.5" r="1.3" fill="#fff"/><ellipse cy="-5" rx="2" ry="1.4" fill="#262626"/>'
   '<ellipse cx="-9" cy="-5" rx="2.4" ry="1.4" fill="#fb7185" opacity=".55"/><ellipse cx="9" cy="-5" rx="2.4" ry="1.4" fill="#fb7185" opacity=".55"/></g>')

def PLOTS(x,y,w=90,h=56,n=4,c='#16a34a'):
  # ที่ดินแบ่งเป็นแปลง เส้นประแบ่ง เลขแปลง หมุดมุม
  out=f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" fill="#dcfce7" stroke="{c}" stroke-width="2"/>'
  for i in range(1,n): out+=f'<path d="M{w*i/n:.0f} 0v{h}" stroke="{c}" stroke-width="1.5" stroke-dasharray="4 3"/>'
  for i in range(n): out+=f'<text x="{w*(i+.5)/n:.0f}" y="{h/2+4:.0f}" text-anchor="middle" font-size="10" font-weight="900" fill="{c}">{i+1}</text>'
  for px,py in ((0,0),(w,0),(0,h),(w,h)): out+=f'<circle cx="{px}" cy="{py}" r="3" fill="#dc2626"/>'
  return out+f'<path d="M0 {h+8}h{w}" stroke="#64748b"/><path d="M0 {h+5}v6M{w} {h+5}v6" stroke="#64748b"/></g>'

def TRIPOD(x,y,c='#f59e0b'):
  # กล้องรังวัดบนขาตั้งสามขา
  return (f'<g transform="translate({x} {y})"><path d="M0 -30l-14 30M0 -30l14 30M0 -30v30" stroke="#78716c" stroke-width="2.4"/>'
   f'<rect x="-10" y="-44" width="20" height="14" rx="3" fill="{c}"/><circle cx="11" cy="-37" r="4" fill="#1e293b"/><circle cx="11" cy="-37" r="1.6" fill="#7dd3fc"/>'
   '<rect x="-4" y="-50" width="8" height="6" rx="1" fill="#334155"/></g>')

def FOX(x,y,s=1,c='#ea580c'):
  # จิ้งจอกนั่ง หางพุ่มปลายขาว หน้ากากขาว ตาวาว แก้ม
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="24" rx="18" ry="3" fill="#000" opacity=".12"/>'
   f'<path d="M10 20q22 0 18-20q-2 10-12 12z" fill="{c}"/><path d="M24 4q4-2 4-6q-2 6-6 6z" fill="#fff"/>'
   f'<path d="M-12 22q-2-18 12-20q14 2 12 20z" fill="{c}"/><path d="M-6 22q0-12 6-14q6 2 6 14z" fill="#fff7ed"/>'
   f'<path d="M-14 -6l-2-16l10 8zM14 -6l2-16l-10 8z" fill="{c}"/><path d="M-12 -10l-1-8l5 4zM12 -10l1-8l-5 4z" fill="#3f1d0a"/>'
   f'<path d="M-15 -6q15-14 30 0q-4 14-15 16q-11-2-15-16z" fill="{c}"/><path d="M-10 0q10 4 20 0q-3 9-10 10q-7-1-10-10z" fill="#fff"/>'
   '<circle cx="-5" cy="-3" r="2" fill="#1c1917"/><circle cx="5" cy="-3" r="2" fill="#1c1917"/><circle cx="-4.4" cy="-3.6" r=".7" fill="#fff"/><circle cx="5.6" cy="-3.6" r=".7" fill="#fff"/>'
   '<ellipse cy="6" rx="2" ry="1.4" fill="#1c1917"/><ellipse cx="-9" cy="2" rx="2.2" ry="1.3" fill="#fb7185" opacity=".55"/><ellipse cx="9" cy="2" rx="2.2" ry="1.3" fill="#fb7185" opacity=".55"/></g>')

def EVIBAG(x,y,t='A',c='#2563eb'):
  # ถุงหลักฐานซิปล็อก มีป้ายหมายเลข และของข้างใน
  return (f'<g transform="translate({x} {y})"><rect x="-16" y="-20" width="32" height="40" rx="3" fill="#e0f2fe" fill-opacity=".85" stroke="#94a3b8" stroke-width="1.5"/>'
   f'<rect x="-16" y="-20" width="32" height="6" fill="#ef4444"/><rect x="-10" y="-6" width="20" height="14" rx="2" fill="#fff" stroke="#cbd5e1"/>'
   f'<path d="M-6 0h12M-6 4h8" stroke="#94a3b8"/><circle cx="10" cy="14" r="7" fill="{c}"/><text x="10" y="17" text-anchor="middle" font-size="8" font-weight="900" fill="#fff">{t}</text></g>')

def PCT(x,y,p=30,c='#7c3aed',r=18):
  # วงกลมเปอร์เซ็นต์ เติมสัดส่วน พร้อมตัวเลข
  import math
  a=2*math.pi*p/100; ex=x+r*math.sin(a); ey=y-r*math.cos(a); big=1 if p>50 else 0
  return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#f1f5f9" stroke="#cbd5e1"/><path d="M{x} {y}L{x} {y-r}A{r} {r} 0 {big} 1 {ex:.1f} {ey:.1f}z" fill="{c}"/>'
   f'<circle cx="{x}" cy="{y}" r="{r*.55:.1f}" fill="#fff"/><text x="{x}" y="{y+4}" text-anchor="middle" font-size="9" font-weight="900" fill="{c}">≤{p}%</text></g>')

def KOALA(x,y,s=1,c='#9ca3af'):
  # โคอาล่าเกาะกิ่ง หูฟู จมูกใหญ่ ตาวาว แก้ม
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 24h52" stroke="#78350f" stroke-width="5" stroke-linecap="round"/><path d="M14 22q6-4 10 2" stroke="#65a30d" stroke-width="3" fill="none"/><ellipse cx="18" cy="18" rx="4" ry="2" fill="#84cc16"/>'
   f'<ellipse cx="0" cy="10" rx="14" ry="13" fill="{c}"/><ellipse cx="0" cy="14" rx="8" ry="8" fill="#e5e7eb"/>'
   f'<circle cx="-15" cy="-12" r="9" fill="{c}"/><circle cx="15" cy="-12" r="9" fill="{c}"/><circle cx="-15" cy="-12" r="5" fill="#f3f4f6"/><circle cx="15" cy="-12" r="5" fill="#f3f4f6"/>'
   f'<circle cx="0" cy="-6" r="13" fill="{c}"/><ellipse cx="0" cy="-3" rx="4.5" ry="6" fill="#374151"/><ellipse cx="-1.5" cy="-6" rx="1.2" ry="1.6" fill="#9ca3af"/>'
   '<circle cx="-6" cy="-9" r="2" fill="#111827"/><circle cx="6" cy="-9" r="2" fill="#111827"/><circle cx="-5.4" cy="-9.6" r=".7" fill="#fff"/><circle cx="6.6" cy="-9.6" r=".7" fill="#fff"/>'
   '<ellipse cx="-9" cy="-2" rx="2.4" ry="1.4" fill="#fb7185" opacity=".55"/><ellipse cx="9" cy="-2" rx="2.4" ry="1.4" fill="#fb7185" opacity=".55"/>'
   '<path d="M-8 20q-2 4 2 6M8 20q2 4 -2 6" stroke="#6b7280" stroke-width="4" stroke-linecap="round" fill="none"/></g>')

def JSCALE(x,y,tilt=8,c='#a16207',l='',r=''):
  # ตาชั่งความยุติธรรม เอียงได้ มีป้ายสองข้าง
  import math
  dx=34*math.cos(math.radians(tilt)); dy=34*math.sin(math.radians(tilt))
  return (f'<g transform="translate({x} {y})"><path d="M0 0v40M-14 40h28" stroke="{c}" stroke-width="3"/><circle r="4" fill="{c}"/>'
   f'<path d="M{-dx:.1f} {dy:.1f}L{dx:.1f} {-dy:.1f}" stroke="{c}" stroke-width="3"/>'
   f'<path d="M{-dx:.1f} {dy:.1f}l-10 14h20z" fill="#fde68a" stroke="{c}"/><path d="M{dx:.1f} {-dy:.1f}l-10 14h20z" fill="#fde68a" stroke="{c}"/>'
   f'<text x="{-dx:.1f}" y="{dy+12:.1f}" text-anchor="middle" font-size="6.5" font-weight="900" fill="#7c2d12">{l}</text>'
   f'<text x="{dx:.1f}" y="{-dy+12:.1f}" text-anchor="middle" font-size="6.5" font-weight="900" fill="#7c2d12">{r}</text></g>')

def STAIRS(x,y,labels,c='#4f46e5'):
  # บันไดขึ้นศาลสูง แต่ละขั้นมีป้าย ลูกศรขึ้น
  out=f'<g transform="translate({x} {y})">'
  for i,t in enumerate(labels):
    out+=f'<rect x="{i*34}" y="{-i*14}" width="34" height="{14*(i+1)}" fill="{c}" opacity="{.35+i*.2:.2f}"/><text x="{i*34+17}" y="{-i*14+10}" text-anchor="middle" font-size="6.5" font-weight="900" fill="#fff">{t}</text>'
  n=len(labels); return out+f'<path d="M4 -8L{n*34-6} {-n*14+4}" stroke="#16a34a" stroke-width="2" stroke-dasharray="3 3"/><path d="M{n*34-6} {-n*14+4}l-8 1l4 6z" fill="#16a34a"/></g>'

def PENGUIN(x,y,s=1):
  # เพนกวินตัวกลม พุงขาว ปากส้ม แก้มชมพู ถือซอง
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="26" rx="16" ry="3" fill="#000" opacity=".12"/>'
   '<ellipse cx="0" cy="8" rx="15" ry="19" fill="#1e293b"/><ellipse cx="0" cy="12" rx="10" ry="14" fill="#f8fafc"/>'
   '<circle cx="0" cy="-10" r="11" fill="#1e293b"/><path d="M-7 -12q7-6 14 0q0 8-7 9q-7-1-7-9z" fill="#f8fafc"/>'
   '<circle cx="-3.5" cy="-11" r="1.8" fill="#0f172a"/><circle cx="3.5" cy="-11" r="1.8" fill="#0f172a"/><circle cx="-3" cy="-11.6" r=".6" fill="#fff"/><circle cx="4" cy="-11.6" r=".6" fill="#fff"/>'
   '<path d="M-3 -7h6l-3 4z" fill="#f97316"/><ellipse cx="-7" cy="-6" rx="2" ry="1.2" fill="#fb7185" opacity=".6"/><ellipse cx="7" cy="-6" rx="2" ry="1.2" fill="#fb7185" opacity=".6"/>'
   '<path d="M-15 2q-8 8-4 14M15 2q8 8 4 14" stroke="#1e293b" stroke-width="5" stroke-linecap="round" fill="none"/>'
   '<path d="M-7 26h6M1 26h6" stroke="#f97316" stroke-width="3" stroke-linecap="round"/>'
   '<g transform="translate(16 12) rotate(-12)"><rect x="-7" y="-5" width="14" height="10" rx="1" fill="#fff" stroke="#94a3b8"/><path d="M-7 -5l7 5l7-5" stroke="#94a3b8" fill="none"/></g></g>')

def SCROLL(x,y,t='',c='#a16207',w=70):
  # ม้วนกระดาษคำพิพากษา ปลายม้วนสองด้าน ริบบิ้นตรา
  return (f'<g transform="translate({x} {y})"><rect x="{-w/2}" y="-18" width="{w}" height="36" fill="#fffbeb" stroke="{c}" stroke-width="1.5"/>'
   f'<rect x="{-w/2-5}" y="-21" width="8" height="42" rx="4" fill="#fde68a" stroke="{c}"/><rect x="{w/2-3}" y="-21" width="8" height="42" rx="4" fill="#fde68a" stroke="{c}"/>'
   f'<path d="M{-w/2+8} -8h{w-20}M{-w/2+8} 0h{w-30}M{-w/2+8} 8h{w-24}" stroke="#e7d7b0" stroke-width="2"/>'
   f'<circle cx="{w/2-14}" cy="10" r="6" fill="#dc2626"/><path d="M{w/2-17} 15l-2 8l5-3l3 4l1-8" fill="#dc2626"/>'
   f'<text y="-24" text-anchor="middle" font-size="7" font-weight="900" fill="{c}">{t}</text></g>')

def SAFEBOX(x,y,c='#475569'):
  # ตู้เซฟเก็บเอกสาร มีหน้าปัดหมุนและเอกสารโผล่
  return (f'<g transform="translate({x} {y})"><rect x="-20" y="-22" width="40" height="44" rx="4" fill="{c}"/><rect x="-16" y="-18" width="32" height="36" rx="3" fill="#64748b"/>'
   '<circle cx="2" cy="0" r="8" fill="#e2e8f0" stroke="#334155" stroke-width="2"/><path d="M2 -6v6l4 3" stroke="#334155" stroke-width="1.5"/>'
   '<rect x="-14" y="-28" width="18" height="10" fill="#fff" stroke="#cbd5e1" transform="rotate(-8)"/><rect x="-12" y="20" width="6" height="4" fill="#334155"/><rect x="6" y="20" width="6" height="4" fill="#334155"/></g>')

def RACCOON(x,y,s=1,c='#9ca3af'):
  # แรคคูนหน้ากากดำ หางลายวง ตาวาว แก้ม
  tail=''.join(f'<path d="M{14+i*4} {18-i*4}l6 -2" stroke="#374151" stroke-width="3"/>' for i in range(4))
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="24" rx="18" ry="3" fill="#000" opacity=".12"/>'
   f'<path d="M10 20q16-2 18-18" stroke="{c}" stroke-width="8" stroke-linecap="round" fill="none"/>'+tail+
   f'<ellipse cx="0" cy="12" rx="13" ry="12" fill="{c}"/><ellipse cx="0" cy="15" rx="7" ry="7" fill="#e5e7eb"/>'
   f'<path d="M-12 -12l-3-9l8 5zM12 -12l3-9l-8 5z" fill="{c}"/><ellipse cx="0" cy="-6" rx="13" ry="11" fill="{c}"/>'
   '<path d="M-12 -7q6-5 12 0q6-5 12 0q-2 6-12 6q-10 0-12-6z" fill="#1f2937"/><path d="M-4 0q4 6 8 0z" fill="#f3f4f6"/>'
   '<circle cx="-5" cy="-6" r="2.2" fill="#fff"/><circle cx="5" cy="-6" r="2.2" fill="#fff"/><circle cx="-5" cy="-6" r="1.3" fill="#111827"/><circle cx="5" cy="-6" r="1.3" fill="#111827"/>'
   '<ellipse cx="0" cy="1" rx="1.8" ry="1.2" fill="#111827"/><ellipse cx="-9" cy="1" rx="2" ry="1.2" fill="#fb7185" opacity=".55"/><ellipse cx="9" cy="1" rx="2" ry="1.2" fill="#fb7185" opacity=".55"/></g>')

def STAND(x,y,c='#92400e'):
  # คอกพยานไม้ มีไมค์และแก้วน้ำ
  return (f'<g transform="translate({x} {y})"><rect x="-26" y="-6" width="52" height="40" rx="3" fill="{c}"/><rect x="-30" y="-12" width="60" height="8" rx="3" fill="#b45309"/>'
   '<path d="M-20 4h40M-20 14h40M-20 24h40" stroke="#78350f" stroke-width="1"/><path d="M6 -12v-14" stroke="#334155" stroke-width="2"/><rect x="3" y="-34" width="6" height="10" rx="3" fill="#1e293b"/>'
   '<path d="M-16 -12v-10h8v10z" fill="#bae6fd" stroke="#64748b"/></g>')

def FEEJAR(x,y,t='คืน',c='#16a34a'):
  # โหลเหรียญค่าธรรมเนียมพร้อมลูกศรคืนเงิน
  coins=''.join(f'<ellipse cx="{-8+(i%3)*8}" cy="{14-(i//3)*6}" rx="5" ry="2.5" fill="#facc15" stroke="#a16207"/>' for i in range(6))
  return (f'<g transform="translate({x} {y})"><path d="M-16 -16h32v4q4 2 4 8v24q0 6-6 6h-28q-6 0-6-6v-24q0-6 4-8z" fill="#e0f2fe" fill-opacity=".85" stroke="#94a3b8" stroke-width="1.5"/>'
   f'<rect x="-14" y="-22" width="28" height="7" rx="2" fill="#64748b"/>'+coins+
   f'<path d="M22 -6q14 6 4 20" stroke="{c}" stroke-width="2.5" fill="none"/><path d="M26 14l-7 -1l4 -6z" fill="{c}"/>'
   f'<text x="30" y="-10" font-size="8" font-weight="900" fill="{c}">{t}</text></g>')

def BEAVER(x,y,s=1,c='#92400e'):
  # บีเวอร์ฟันหน้าใหญ่ หางแบนลายตาราง ตาวาว แก้ม
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="24" rx="18" ry="3" fill="#000" opacity=".12"/>'
   '<ellipse cx="18" cy="20" rx="12" ry="5" fill="#57534e" transform="rotate(-15 18 20)"/><path d="M10 18l16 -4M12 22l16 -4M16 14l4 10M22 13l4 10" stroke="#3f3f46" stroke-width=".8"/>'
   f'<ellipse cx="0" cy="10" rx="13" ry="14" fill="{c}"/><ellipse cx="0" cy="14" rx="8" ry="9" fill="#d6a77a"/>'
   f'<circle cx="0" cy="-8" r="12" fill="{c}"/><circle cx="-10" cy="-17" r="3.5" fill="{c}"/><circle cx="10" cy="-17" r="3.5" fill="{c}"/>'
   '<ellipse cx="0" cy="-3" rx="7" ry="5" fill="#d6a77a"/><ellipse cx="0" cy="-6" rx="2.5" ry="1.6" fill="#1c1917"/>'
   '<rect x="-2.5" y="-2" width="5" height="5" rx="1" fill="#fff" stroke="#e7e5e4"/><path d="M0 -2v5" stroke="#e7e5e4" stroke-width=".6"/>'
   '<circle cx="-5" cy="-11" r="2" fill="#1c1917"/><circle cx="5" cy="-11" r="2" fill="#1c1917"/><circle cx="-4.4" cy="-11.6" r=".7" fill="#fff"/><circle cx="5.6" cy="-11.6" r=".7" fill="#fff"/>'
   '<ellipse cx="-9" cy="-4" rx="2.2" ry="1.3" fill="#fb7185" opacity=".55"/><ellipse cx="9" cy="-4" rx="2.2" ry="1.3" fill="#fb7185" opacity=".55"/></g>')

def PROXY(x,y,t='มอบฉันทะ',c='#7c3aed'):
  # ใบมอบฉันทะ บัตรประชาชนคู่ และตราประทับ
  return (f'<g transform="translate({x} {y})"><rect x="-26" y="-30" width="52" height="60" rx="3" fill="#fff" stroke="{c}" stroke-width="1.5"/>'
   f'<rect x="-26" y="-30" width="52" height="12" rx="3" fill="{c}"/><text y="-21" text-anchor="middle" font-size="7" font-weight="900" fill="#fff">{t}</text>'
   '<path d="M-18 -10h36M-18 -3h28M-18 4h32" stroke="#cbd5e1" stroke-width="2"/>'
   '<rect x="-20" y="12" width="16" height="11" rx="2" fill="#bfdbfe"/><rect x="0" y="12" width="16" height="11" rx="2" fill="#bfdbfe"/><circle cx="-15" cy="17" r="2.5" fill="#64748b"/><circle cx="5" cy="17" r="2.5" fill="#64748b"/>'
   f'<circle cx="20" cy="22" r="8" fill="none" stroke="#dc2626" stroke-width="2" opacity=".8"/></g>')

def INBOX(x,y,n=3,c='#0284c7'):
  # ถาดรับเอกสารศาล ซองอีเมลบินเข้า นาฬิกาเส้นตาย
  env=''.join(f'<g transform="translate({-30+i*16} {-34-i*6}) rotate({-10+i*8})"><rect x="-8" y="-5" width="16" height="11" rx="1.5" fill="#fff" stroke="{c}"/><path d="M-8 -5l8 6l8 -6" stroke="{c}" fill="none"/></g>' for i in range(n))
  return (f'<g transform="translate({x} {y})"><path d="M-30 0h60l-6 18h-48z" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.5"/><rect x="-24" y="-6" width="44" height="8" rx="1" fill="#fff" stroke="#cbd5e1"/>'+env+
   '<g transform="translate(36 -18)"><circle r="10" fill="#fff" stroke="#dc2626" stroke-width="2"/><path d="M0 0v-6M0 0l5 2" stroke="#0f172a" stroke-width="1.6"/></g></g>')

def HAMSTER(x,y,s=1,c='#fdba74'):
  # แฮมสเตอร์แก้มป่อง หูชมพู ตาวาว ถือเมล็ด
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="17" ry="3" fill="#000" opacity=".12"/>'
   f'<ellipse cx="0" cy="8" rx="16" ry="15" fill="{c}"/><ellipse cx="0" cy="12" rx="10" ry="9" fill="#fff7ed"/>'
   f'<circle cx="-11" cy="-10" r="5" fill="{c}"/><circle cx="11" cy="-10" r="5" fill="{c}"/><circle cx="-11" cy="-10" r="2.8" fill="#fda4af"/><circle cx="11" cy="-10" r="2.8" fill="#fda4af"/>'
   f'<ellipse cx="0" cy="-3" rx="14" ry="11" fill="{c}"/><ellipse cx="-9" cy="1" rx="6" ry="5" fill="#fff7ed"/><ellipse cx="9" cy="1" rx="6" ry="5" fill="#fff7ed"/>'
   '<circle cx="-5" cy="-5" r="2.2" fill="#1c1917"/><circle cx="5" cy="-5" r="2.2" fill="#1c1917"/><circle cx="-4.3" cy="-5.7" r=".8" fill="#fff"/><circle cx="5.7" cy="-5.7" r=".8" fill="#fff"/>'
   '<ellipse cx="0" cy="-1" rx="1.6" ry="1.1" fill="#f472b6"/><path d="M-2 1q2 2 4 0" stroke="#7c2d12" stroke-width=".8" fill="none"/>'
   '<ellipse cx="-10" cy="2" rx="2.4" ry="1.4" fill="#fb7185" opacity=".55"/><ellipse cx="10" cy="2" rx="2.4" ry="1.4" fill="#fb7185" opacity=".55"/>'
   '<ellipse cx="0" cy="10" rx="3" ry="4.5" fill="#a16207"/><circle cx="-3" cy="10" r="2" fill="'+c+'"/><circle cx="3" cy="10" r="2" fill="'+c+'"/></g>')

def SHRINE(x,y,c='#dc2626'):
  # ศาลเจ้าเล็ก หลังคาโค้ง ธูป ดอกไม้
  return (f'<g transform="translate({x} {y})"><rect x="-4" y="8" width="8" height="22" fill="#a8a29e"/><rect x="-18" y="-14" width="36" height="24" rx="2" fill="{c}"/>'
   '<path d="M-24 -14q24 -16 48 0z" fill="#facc15" stroke="#a16207"/><rect x="-8" y="-8" width="16" height="14" fill="#7f1d1d"/>'
   '<path d="M-3 -12v-8M0 -12v-10M3 -12v-8" stroke="#a16207" stroke-width="1.2"/><circle cx="0" cy="-23" r="1.4" fill="#f97316" opacity=".8"/>'
   '<circle cx="-14" cy="6" r="3" fill="#fde047"/><circle cx="14" cy="6" r="3" fill="#fde047"/></g>')

def WHEEL(x,y,c='#0f766e'):
  # ล้อวัดระยะของพนักงานสำรวจ + ป้ายตัวเลขเมตร
  return (f'<g transform="translate({x} {y})"><circle r="12" fill="#fff" stroke="{c}" stroke-width="3"/><circle r="2" fill="{c}"/>'
   f'<path d="M0 0l-26 -40" stroke="#475569" stroke-width="3"/><rect x="-34" y="-50" width="16" height="10" rx="2" fill="#1e293b"/><text x="-26" y="-43" text-anchor="middle" font-size="6" font-weight="900" fill="#4ade80">24.5</text>'
   f'<path d="M12 10h40" stroke="{c}" stroke-width="2" stroke-dasharray="3 3"/></g>')

def RABBIT(x,y,s=1,c='#f5f5f4'):
  # กระต่ายหูยาวด้านในชมพู ตาวาว แก้ม จมูกกระดิก หางปุย
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="24" rx="16" ry="3" fill="#000" opacity=".12"/><circle cx="14" cy="16" r="5" fill="#fff" stroke="#e7e5e4"/>'
   f'<ellipse cx="0" cy="10" rx="14" ry="14" fill="{c}" stroke="#e7e5e4"/><ellipse cx="-6" cy="22" rx="6" ry="3" fill="{c}" stroke="#e7e5e4"/><ellipse cx="6" cy="22" rx="6" ry="3" fill="{c}" stroke="#e7e5e4"/>'
   f'<ellipse cx="-6" cy="-26" rx="4.5" ry="13" fill="{c}" stroke="#e7e5e4" transform="rotate(-10 -6 -26)"/><ellipse cx="6" cy="-26" rx="4.5" ry="13" fill="{c}" stroke="#e7e5e4" transform="rotate(10 6 -26)"/>'
   '<ellipse cx="-6" cy="-26" rx="2.2" ry="9" fill="#fbcfe8" transform="rotate(-10 -6 -26)"/><ellipse cx="6" cy="-26" rx="2.2" ry="9" fill="#fbcfe8" transform="rotate(10 6 -26)"/>'
   f'<circle cx="0" cy="-7" r="11" fill="{c}" stroke="#e7e5e4"/><circle cx="-4.5" cy="-9" r="2" fill="#1c1917"/><circle cx="4.5" cy="-9" r="2" fill="#1c1917"/><circle cx="-3.9" cy="-9.6" r=".7" fill="#fff"/><circle cx="5.1" cy="-9.6" r=".7" fill="#fff"/>'
   '<path d="M-1.5 -4h3l-1.5 1.8z" fill="#f472b6"/><path d="M0 -2.2q-2 2 -3.5 1M0 -2.2q2 2 3.5 1" stroke="#78716c" stroke-width=".7" fill="none"/>'
   '<ellipse cx="-8" cy="-4" rx="2.3" ry="1.3" fill="#fb7185" opacity=".55"/><ellipse cx="8" cy="-4" rx="2.3" ry="1.3" fill="#fb7185" opacity=".55"/></g>')

def AWARD(x,y,t='คำชี้ขาด',c='#b45309'):
  # คำชี้ขาดอนุญาโต ม้วนกระดาษ ตราครั่ง ริบบิ้น
  return (f'<g transform="translate({x} {y})"><rect x="-28" y="-30" width="56" height="60" rx="3" fill="#fffbeb" stroke="{c}" stroke-width="1.5"/>'
   f'<rect x="-28" y="-30" width="56" height="11" fill="{c}"/><text y="-22" text-anchor="middle" font-size="7" font-weight="900" fill="#fff">{t}</text>'
   '<path d="M-20 -10h40M-20 -3h32M-20 4h36" stroke="#e7e5e4" stroke-width="2"/>'
   '<circle cx="14" cy="18" r="8" fill="#dc2626"/><circle cx="14" cy="18" r="4.5" fill="none" stroke="#fecaca"/><path d="M10 24l-3 10l6 -4l4 5l1 -10" fill="#dc2626"/></g>')

def KEYRACK(x,y,n=6,c='#a16207'):
  # แผงกุญแจห้องพักโรงแรม มีป้ายเลขห้อง
  ks=''.join(f'<g transform="translate({-30+(i%3)*30} {-8+(i//3)*22})"><circle r="2" fill="#475569"/><path d="M0 2v6" stroke="#475569"/><circle cy="12" r="4" fill="none" stroke="#facc15" stroke-width="2"/><rect x="-6" y="16" width="12" height="7" rx="1" fill="#fef3c7"/><text y="21.5" text-anchor="middle" font-size="5" font-weight="900" fill="#92400e">{101+i}</text></g>' for i in range(n))
  return f'<g transform="translate({x} {y})"><rect x="-44" y="-18" width="88" height="56" rx="4" fill="{c}"/>{ks}</g>'

def TURTLE(x,y,s=1,c='#16a34a'):
  # เต่ากระดองลายหกเหลี่ยม หน้ายิ้ม ตาวาว แก้มชมพู
  hexes=''.join(f'<path d="M{dx-5} {dy}l2.5 -4.3h5l2.5 4.3l-2.5 4.3h-5z" fill="#4ade80" stroke="#15803d" stroke-width=".8"/>' for dx,dy in [(0,-2),(-10,2),(10,2),(-5,-8),(5,-8)])
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="16" rx="22" ry="3" fill="#000" opacity=".12"/>'
   '<ellipse cx="-14" cy="12" rx="5" ry="4" fill="#86efac"/><ellipse cx="12" cy="12" rx="5" ry="4" fill="#86efac"/><path d="M-20 4l-6 2l6 2" fill="#86efac"/>'
   f'<path d="M-20 8q0 -24 20 -24q20 0 20 24z" fill="{c}" stroke="#14532d" stroke-width="1.2"/>'+hexes+
   '<circle cx="24" cy="-2" r="8" fill="#86efac" stroke="#15803d"/><circle cx="26" cy="-4" r="1.8" fill="#14532d"/><circle cx="26.5" cy="-4.6" r=".6" fill="#fff"/>'
   '<path d="M25 1q3 2 6 0" stroke="#14532d" stroke-width=".8" fill="none"/><ellipse cx="22" cy="1" rx="2" ry="1.2" fill="#fb7185" opacity=".6"/></g>')

def SACKS(x,y,n=5,c='#f5f5f4',t='ข้าว'):
  # กองกระสอบข้าว/น้ำตาล ซ้อนเป็นพีระมิด
  out=''
  rows=[(0,3),(1,2)] if n<=5 else [(0,4),(1,3),(2,2)]
  for r,k in rows:
    for i in range(k):
      cx=(i-(k-1)/2)*26; cy=-r*16
      out+=f'<g transform="translate({cx} {cy})"><path d="M-12 -8q12 -5 24 0v14q-12 5 -24 0z" fill="{c}" stroke="#a8a29e"/><path d="M-12 -8l-3 -3M12 -8l3 -3" stroke="#a8a29e"/><text y="3" text-anchor="middle" font-size="5.5" font-weight="900" fill="#78716c">{t}</text></g>'
  return f'<g transform="translate({x} {y})">{out}</g>'

def BILLSET(x,y,c='#0369a1'):
  # ตั๋วแลกเงินคู่ฉีก 2 ฉบับ มีเลขลำดับ 1/2 2/2
  out=''
  for i in range(2):
    out+=(f'<g transform="translate({i*14} {i*10}) rotate({-6+i*8})"><rect x="-30" y="-16" width="60" height="32" rx="2" fill="#f0f9ff" stroke="{c}" stroke-width="1.5"/>'
      f'<path d="M-30 -16l6 4l6 -4l6 4l6 -4l6 4l6 -4l6 4l6 -4l6 4l6 -4" stroke="{c}" fill="none" stroke-width=".8"/><path d="M-22 0h30M-22 6h22" stroke="#bae6fd" stroke-width="2"/>'
      f'<rect x="12" y="-4" width="14" height="10" rx="2" fill="{c}"/><text x="19" y="3.5" text-anchor="middle" font-size="6" font-weight="900" fill="#fff">{i+1}/2</text></g>')
  return f'<g transform="translate({x} {y})">{out}</g>'

def DUCK(x,y,s=1,c='#fde047'):
  # ลูกเป็ดขนฟู ปากส้ม ตาวาว แก้มชมพู ปีกเล็ก
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="15" ry="3" fill="#000" opacity=".12"/>'
   '<path d="M-6 18v4h-4M6 18v4h4" stroke="#f97316" stroke-width="2" fill="none"/>'
   f'<ellipse cx="0" cy="8" rx="14" ry="12" fill="{c}" stroke="#eab308"/><path d="M8 4q8 2 6 10q-6 -2 -8 -6z" fill="#facc15" stroke="#eab308" stroke-width=".8"/>'
   f'<circle cx="-2" cy="-10" r="11" fill="{c}" stroke="#eab308"/><path d="M-4 -21q2 -5 5 -2q2 -4 4 0" stroke="#eab308" fill="none"/>'
   '<path d="M-14 -8q-8 1 -9 4q6 3 10 0z" fill="#fb923c" stroke="#ea580c" stroke-width=".8"/>'
   '<circle cx="-6" cy="-13" r="2" fill="#1c1917"/><circle cx="2" cy="-13" r="2" fill="#1c1917"/><circle cx="-5.4" cy="-13.6" r=".7" fill="#fff"/><circle cx="2.6" cy="-13.6" r=".7" fill="#fff"/>'
   '<ellipse cx="-9" cy="-6" rx="2.2" ry="1.3" fill="#fb7185" opacity=".6"/><ellipse cx="5" cy="-7" rx="2.2" ry="1.3" fill="#fb7185" opacity=".6"/></g>')

def BURNT(x,y,n=3):
  # ห้องแถวไหม้เกรียม คานดำ ควันลอย
  out=''
  for i in range(n):
    out+=(f'<g transform="translate({(i-(n-1)/2)*34} 0)"><rect x="-16" y="-30" width="32" height="44" fill="#57534e"/><path d="M-16 -30l8 -10h16l8 10" fill="#292524"/>'
      '<rect x="-10" y="-20" width="8" height="10" fill="#1c1917"/><rect x="2" y="-20" width="8" height="10" fill="#1c1917"/><path d="M-12 14l6 -14l4 10l6 -12l4 16" stroke="#0c0a09" stroke-width="2" fill="none"/></g>')
  smoke=''.join(f'<circle cx="{-20+i*16}" cy="{-50-i*6}" r="{8+i*2}" fill="#a8a29e" opacity="{.35-i*.06:.2f}"/>' for i in range(4))
  return f'<g transform="translate({x} {y})">{smoke}{out}</g>'

def CONDO(x,y,floors=5,c='#7c3aed'):
  # อาคารชุดหลายชั้น หน้าต่างเรียง มีห้องร้านชั้นล่างไฮไลต์
  win=''.join(f'<rect x="{-22+j*12}" y="{-12-i*14}" width="8" height="9" rx="1" fill="#e0e7ff"/>' for i in range(floors) for j in range(4))
  return (f'<g transform="translate({x} {y})"><rect x="-28" y="{-18-floors*14}" width="56" height="{floors*14+30}" rx="2" fill="{c}"/>{win}'
   '<rect x="-24" y="2" width="22" height="10" fill="#fde047"/><text x="-13" y="9.5" text-anchor="middle" font-size="5.5" font-weight="900" fill="#713f12">ร้าน</text></g>')

def LAMB(x,y,s=1):
  # ลูกแกะขนหยิกปุยเมฆ หน้าครีม ตาวาว หูตก แก้มชมพู
  fluff=''.join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#fafaf9" stroke="#e7e5e4"/>' for dx,dy in [(-10,4),(0,0),(10,4),(-12,14),(0,16),(12,14),(-4,8),(6,8)])
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="26" rx="16" ry="3" fill="#000" opacity=".12"/>'
   '<rect x="-9" y="18" width="4" height="8" rx="2" fill="#44403c"/><rect x="5" y="18" width="4" height="8" rx="2" fill="#44403c"/>'+fluff+
   '<circle cx="-6" cy="-12" r="5" fill="#fafaf9"/><circle cx="2" cy="-14" r="5" fill="#fafaf9"/><circle cx="8" cy="-11" r="4.5" fill="#fafaf9"/>'
   '<ellipse cx="0" cy="-4" rx="9" ry="10" fill="#fde7cf" stroke="#e7c9a8"/><ellipse cx="-11" cy="-4" rx="5" ry="2.6" fill="#fde7cf" transform="rotate(25 -11 -4)"/><ellipse cx="11" cy="-4" rx="5" ry="2.6" fill="#fde7cf" transform="rotate(-25 11 -4)"/>'
   '<circle cx="-3.5" cy="-5" r="1.8" fill="#1c1917"/><circle cx="3.5" cy="-5" r="1.8" fill="#1c1917"/><circle cx="-3" cy="-5.6" r=".6" fill="#fff"/><circle cx="4" cy="-5.6" r=".6" fill="#fff"/>'
   '<path d="M-1.5 0h3l-1.5 1.5z" fill="#f472b6"/><path d="M0 1.5q-2 2 -3 1M0 1.5q2 2 3 1" stroke="#a8a29e" stroke-width=".6" fill="none"/>'
   '<ellipse cx="-6" cy="-1" rx="2" ry="1.2" fill="#fb7185" opacity=".55"/><ellipse cx="6" cy="-1" rx="2" ry="1.2" fill="#fb7185" opacity=".55"/></g>')

def CINEMA(x,y,c='#1e293b'):
  # จอฉายหนัง ลำแสงโปรเจกเตอร์ แถวเก้าอี้
  seats=''.join(f'<rect x="{-36+i*14}" y="{18+r*10}" width="11" height="8" rx="3" fill="#be123c"/>' for r in range(2) for i in range(6))
  return (f'<g transform="translate({x} {y})"><rect x="-40" y="-36" width="80" height="44" rx="2" fill="#f8fafc" stroke="{c}" stroke-width="3"/>'
   '<path d="M-30 -10l14 -12l12 8l16 -14l18 18v6h-60z" fill="#93c5fd"/><circle cx="22" cy="-26" r="5" fill="#fde047"/>'
   '<path d="M50 -40l-90 16l90 30z" fill="#fef9c3" opacity=".25"/>'+seats+'</g>')

def LEDGERBOOK(x,y,c='#0f766e'):
  # สมุดงบดุลเปิด กราฟแท่ง เครื่องหมายผู้สอบบัญชี
  return (f'<g transform="translate({x} {y})"><path d="M-34 -22h32q2 0 2 2v40q0 -2 -2 -2h-32z" fill="#fff" stroke="{c}"/><path d="M34 -22h-32q-2 0 -2 2v40q0 -2 2 -2h32z" fill="#fff" stroke="{c}"/>'
   '<path d="M-28 -12h22M-28 -6h18M-28 0h22M-28 6h14" stroke="#cbd5e1" stroke-width="2"/>'
   f'<rect x="8" y="2" width="5" height="12" fill="{c}"/><rect x="15" y="-4" width="5" height="18" fill="#14b8a6"/><rect x="22" y="-10" width="5" height="24" fill="#5eead4"/>'
   '<circle cx="26" cy="-16" r="5" fill="none" stroke="#dc2626" stroke-width="1.5"/><path d="M23.5 -16l2 2l3 -4" stroke="#dc2626" stroke-width="1.3" fill="none"/></g>')

def KITTEN(x,y,s=1,c='#fdba74'):
  # ลูกแมวส้มลายทาง ตาโต หนวด แก้มชมพู หางม้วน
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="15" ry="3" fill="#000" opacity=".12"/>'
   f'<path d="M12 16q14 -2 10 -16" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/>'
   f'<ellipse cx="0" cy="10" rx="12" ry="12" fill="{c}"/><path d="M-6 2q6 2 12 0M-8 8q8 2 16 0" stroke="#ea580c" stroke-width="1.5" fill="none"/><ellipse cx="0" cy="14" rx="6" ry="6" fill="#fff7ed"/>'
   f'<path d="M-11 -14l-2 -10l8 6zM11 -14l2 -10l-8 6z" fill="{c}"/><path d="M-10 -15l-1 -6l4 3zM10 -15l1 -6l-4 3z" fill="#fda4af"/>'
   f'<circle cx="0" cy="-8" r="11" fill="{c}"/><path d="M-4 -18l1 4M0 -19v4M4 -18l-1 4" stroke="#ea580c" stroke-width="1.3"/>'
   '<ellipse cx="-4.5" cy="-9" rx="2.4" ry="2.8" fill="#1c1917"/><ellipse cx="4.5" cy="-9" rx="2.4" ry="2.8" fill="#1c1917"/><circle cx="-3.8" cy="-10" r=".9" fill="#fff"/><circle cx="5.2" cy="-10" r=".9" fill="#fff"/>'
   '<path d="M-1.2 -5h2.4l-1.2 1.4z" fill="#f472b6"/><path d="M0 -3.6q-2 2 -3.5 1M0 -3.6q2 2 3.5 1" stroke="#7c2d12" stroke-width=".7" fill="none"/>'
   '<path d="M-6 -5h-8M-6 -3.5l-7 2M6 -5h8M6 -3.5l7 2" stroke="#7c2d12" stroke-width=".5"/>'
   '<ellipse cx="-7.5" cy="-4.5" rx="2" ry="1.2" fill="#fb7185" opacity=".55"/><ellipse cx="7.5" cy="-4.5" rx="2" ry="1.2" fill="#fb7185" opacity=".55"/></g>')

def PEG(x,y,c='#dc2626',t='หลักเขต'):
  # หมุดหลักเขตคอนกรีต หัวแดง ป้ายห้ามเคลื่อนย้าย
  return (f'<g transform="translate({x} {y})"><ellipse cy="14" rx="14" ry="4" fill="#000" opacity=".15"/><path d="M-7 14v-26h14v26z" fill="#e7e5e4" stroke="#a8a29e"/><rect x="-7" y="-16" width="14" height="6" fill="{c}"/>'
   f'<path d="M-4 -2h8M-4 4h8" stroke="#a8a29e"/><g transform="translate(22 -12)"><rect x="-16" y="-7" width="32" height="13" rx="2" fill="#fff" stroke="{c}"/><text y="2.5" text-anchor="middle" font-size="6" font-weight="900" fill="{c}">{t}</text></g></g>')

def PRICEBOARD(x,y,a='2.6 ล้าน',b='4 ล้าน',c='#0369a1'):
  # ป้ายเทียบราคาประเมินกับราคาซื้อขาย ลูกศรชี้ราคาประเมิน
  return (f'<g transform="translate({x} {y})"><rect x="-38" y="-24" width="76" height="48" rx="4" fill="#fff" stroke="{c}" stroke-width="2"/>'
   f'<text x="-30" y="-8" font-size="6.5" font-weight="900" fill="{c}">ราคาประเมิน</text><text x="30" y="-8" text-anchor="end" font-size="7.5" font-weight="900" fill="#15803d">{a}</text>'
   f'<text x="-30" y="12" font-size="6.5" font-weight="900" fill="#64748b">ราคาซื้อขาย</text><text x="30" y="12" text-anchor="end" font-size="7.5" font-weight="900" fill="#64748b">{b}</text>'
   '<path d="M-44 -10l-8 0M-48 -14l-4 4l4 4" stroke="#15803d" stroke-width="2" fill="none"/></g>')

def PIGLET(x,y,s=1,c='#fbcfe8'):
  # ลูกหมูชมพู จมูกกลมสองรู หูพับ ตาวาว แก้มแดง หางม้วน
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="16" ry="3" fill="#000" opacity=".12"/>'
   f'<path d="M14 8q8 -2 6 4q-2 4 2 4" stroke="#f472b6" stroke-width="1.5" fill="none"/>'
   f'<ellipse cx="0" cy="10" rx="15" ry="12" fill="{c}" stroke="#f9a8d4"/><rect x="-10" y="18" width="5" height="5" rx="2" fill="#f9a8d4"/><rect x="5" y="18" width="5" height="5" rx="2" fill="#f9a8d4"/>'
   f'<circle cx="0" cy="-6" r="11" fill="{c}" stroke="#f9a8d4"/><path d="M-10 -14l-4 -6l8 2zM10 -14l4 -6l-8 2z" fill="#f9a8d4"/>'
   '<ellipse cx="0" cy="-2" rx="5" ry="3.6" fill="#f9a8d4" stroke="#ec4899" stroke-width=".8"/><ellipse cx="-1.8" cy="-2" rx=".9" ry="1.3" fill="#9d174d"/><ellipse cx="1.8" cy="-2" rx=".9" ry="1.3" fill="#9d174d"/>'
   '<circle cx="-4.5" cy="-9" r="1.8" fill="#1c1917"/><circle cx="4.5" cy="-9" r="1.8" fill="#1c1917"/><circle cx="-4" cy="-9.6" r=".6" fill="#fff"/><circle cx="5" cy="-9.6" r=".6" fill="#fff"/>'
   '<ellipse cx="-8" cy="-3" rx="2.2" ry="1.3" fill="#fb7185" opacity=".7"/><ellipse cx="8" cy="-3" rx="2.2" ry="1.3" fill="#fb7185" opacity=".7"/></g>')

def PIEHOLD(x,y,pct=45,c='#dc2626'):
  # วงกลมสัดส่วนหุ้นต่างชาติ เส้นเกณฑ์ 49%
  import math
  a=pct/100*2*math.pi; ex=22*math.sin(a); ey=-22*math.cos(a); big=1 if pct>50 else 0
  t=49/100*2*math.pi; tx=26*math.sin(t); ty=-26*math.cos(t)
  return (f'<g transform="translate({x} {y})"><circle r="22" fill="#e0f2fe"/><path d="M0 0v-22a22 22 0 {big} 1 {ex:.1f} {ey:.1f}z" fill="{c}" opacity=".8"/>'
   f'<path d="M0 0L{tx:.1f} {ty:.1f}" stroke="#1e293b" stroke-width="2" stroke-dasharray="3 2"/><text x="{tx+4:.1f}" y="{ty+10:.1f}" font-size="7" font-weight="900" fill="#1e293b">49%</text>'
   f'<text y="36" text-anchor="middle" font-size="8" font-weight="900" fill="{c}">ต่างชาติ {pct}%</text></g>')

def GLOBEPIN(x,y,c='#0891b2'):
  # ลูกโลกพร้อมหมุดที่ดินในไทย
  return (f'<g transform="translate({x} {y})"><circle r="20" fill="#bae6fd" stroke="{c}" stroke-width="2"/><path d="M-20 0h40M0 -20q12 20 0 40M0 -20q-12 20 0 40" stroke="{c}" fill="none"/>'
   '<path d="M-6 -6q4 -6 10 -2q2 6 -4 10q-6 0 -6 -8z" fill="#86efac"/><g transform="translate(2 -14)"><path d="M0 0c-6 -8 -6 -14 0 -14s6 6 0 14z" fill="#dc2626"/><circle cy="-9" r="2" fill="#fff"/></g></g>')

def CALF(x,y,s=1,c='#fafaf9'):
  # ลูกวัวลายจุด จมูกชมพู ตาวาว หูกาง เขาเล็ก แก้ม
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="24" rx="16" ry="3" fill="#000" opacity=".12"/>'
   f'<rect x="-11" y="14" width="5" height="10" rx="2" fill="{c}" stroke="#d6d3d1"/><rect x="6" y="14" width="5" height="10" rx="2" fill="{c}" stroke="#d6d3d1"/>'
   f'<ellipse cx="0" cy="8" rx="15" ry="11" fill="{c}" stroke="#d6d3d1"/><ellipse cx="-6" cy="6" rx="5" ry="4" fill="#44403c"/><ellipse cx="8" cy="11" rx="4" ry="3" fill="#44403c"/>'
   '<path d="M-6 -20l-2 -5M6 -20l2 -5" stroke="#fde68a" stroke-width="3" stroke-linecap="round"/>'
   f'<ellipse cx="-14" cy="-14" rx="6" ry="3" fill="{c}" stroke="#d6d3d1" transform="rotate(-20 -14 -14)"/><ellipse cx="14" cy="-14" rx="6" ry="3" fill="{c}" stroke="#d6d3d1" transform="rotate(20 14 -14)"/>'
   f'<circle cx="0" cy="-10" r="11" fill="{c}" stroke="#d6d3d1"/><ellipse cx="4" cy="-16" rx="4" ry="3" fill="#44403c"/>'
   '<ellipse cx="0" cy="-3" rx="7" ry="5" fill="#fbcfe8" stroke="#f9a8d4"/><circle cx="-2.5" cy="-3" r="1" fill="#9d174d"/><circle cx="2.5" cy="-3" r="1" fill="#9d174d"/>'
   '<circle cx="-4.5" cy="-11" r="2" fill="#1c1917"/><circle cx="4.5" cy="-11" r="2" fill="#1c1917"/><circle cx="-4" cy="-11.6" r=".7" fill="#fff"/><circle cx="5" cy="-11.6" r=".7" fill="#fff"/>'
   '<ellipse cx="-8.5" cy="-6" rx="2" ry="1.2" fill="#fb7185" opacity=".6"/><ellipse cx="8.5" cy="-6" rx="2" ry="1.2" fill="#fb7185" opacity=".6"/></g>')

def SLIDE(x,y,c='#f97316'):
  # สไลเดอร์เด็ก บันได ราวจับ พื้นยาง
  return (f'<g transform="translate({x} {y})"><rect x="-40" y="22" width="80" height="6" rx="3" fill="#86efac"/>'
   '<path d="M-26 22v-44M-14 22v-44" stroke="#3b82f6" stroke-width="3"/>'+''.join(f'<path d="M-26 {14-i*10}h12" stroke="#3b82f6" stroke-width="2"/>' for i in range(4))+
   f'<rect x="-30" y="-26" width="20" height="5" rx="2" fill="#facc15"/><path d="M-12 -22q20 4 36 40l6 4" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>'
   '<path d="M-12 -28q18 4 34 38" stroke="#fde68a" stroke-width="1.5" fill="none"/></g>')

def RAINWALL(x,y,c='#64748b'):
  # ผนังร้าวน้ำฝนไหลจากหลังคาข้างเคียง
  drops=''.join(f'<path d="M{-14+i*7} {-30+(i%2)*6}l-2 6" stroke="#38bdf8" stroke-width="1.6"/>' for i in range(6))
  return (f'<g transform="translate({x} {y})"><rect x="-24" y="-24" width="48" height="50" fill="#e7e5e4" stroke="{c}"/>'
   '<path d="M-6 -24l4 12l-6 8l8 10l-4 12" stroke="#44403c" stroke-width="1.8" fill="none"/><path d="M-30 -34h60l-6 8h-48z" fill="#9ca3af"/>'+drops+
   '<path d="M-24 26q24 6 48 0" stroke="#38bdf8" stroke-width="3" fill="none" opacity=".6"/></g>')

def HIPPO(x,y,s=1,c='#c4b5fd'):
  # ฮิปโปม่วงพาสเทล ปากกว้าง รูจมูก ตาวาวบนหัว หูเล็ก แก้มชมพู
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="24" rx="18" ry="3" fill="#000" opacity=".12"/>'
   f'<ellipse cx="0" cy="10" rx="17" ry="13" fill="{c}" stroke="#a78bfa"/><rect x="-12" y="18" width="7" height="7" rx="3" fill="{c}"/><rect x="5" y="18" width="7" height="7" rx="3" fill="{c}"/>'
   f'<ellipse cx="0" cy="-6" rx="13" ry="10" fill="{c}" stroke="#a78bfa"/><ellipse cx="0" cy="0" rx="12" ry="7" fill="#ddd6fe" stroke="#a78bfa"/>'
   '<ellipse cx="-4" cy="-2" rx="1.3" ry="1" fill="#6d28d9"/><ellipse cx="4" cy="-2" rx="1.3" ry="1" fill="#6d28d9"/>'
   f'<circle cx="-9" cy="-16" r="3" fill="{c}" stroke="#a78bfa"/><circle cx="9" cy="-16" r="3" fill="{c}" stroke="#a78bfa"/>'
   '<circle cx="-5" cy="-11" r="2" fill="#1c1917"/><circle cx="5" cy="-11" r="2" fill="#1c1917"/><circle cx="-4.4" cy="-11.6" r=".7" fill="#fff"/><circle cx="5.6" cy="-11.6" r=".7" fill="#fff"/>'
   '<path d="M-5 4q5 3 10 0" stroke="#6d28d9" stroke-width=".9" fill="none"/>'
   '<ellipse cx="-11" cy="-3" rx="2.3" ry="1.3" fill="#fb7185" opacity=".6"/><ellipse cx="11" cy="-3" rx="2.3" ry="1.3" fill="#fb7185" opacity=".6"/></g>')

def MANGOCRATE(x,y,c='#a16207'):
  # ลังไม้ใส่มะม่วงเหลือง มีป้ายเกรด
  m=''.join(f'<ellipse cx="{-22+i*11}" cy="{-6-(i%2)*3}" rx="6" ry="4.5" fill="#facc15" stroke="#ca8a04" transform="rotate(-20 {-22+i*11} -6)"/><path d="M{-20+i*11} -10q2 -3 4 -2" stroke="#16a34a" stroke-width="1.5" fill="none"/>' for i in range(5))
  return (f'<g transform="translate({x} {y})"><ellipse cx="0" cy="16" rx="34" ry="3" fill="#000" opacity=".12"/>'+m+
   f'<rect x="-30" y="-4" width="60" height="20" rx="2" fill="{c}"/><path d="M-30 3h60M-30 10h60" stroke="#78350f" stroke-width="1.2"/><rect x="-10" y="0" width="20" height="9" rx="1.5" fill="#fff"/><text x="0" y="7" font-size="6" font-weight="900" text-anchor="middle" fill="#a16207">เกรด A</text></g>')

def EVIDBOX(x,y,c='#b45309'):
  # กล่องหลักฐานคาดเทปแดง "อายัด" แฟ้มโผล่
  return (f'<g transform="translate({x} {y})"><ellipse cx="0" cy="22" rx="30" ry="3" fill="#000" opacity=".12"/>'
   '<rect x="-14" y="-22" width="12" height="16" fill="#fef3c7" stroke="#d97706" transform="rotate(-8)"/><rect x="0" y="-24" width="12" height="18" fill="#dbeafe" stroke="#2563eb" transform="rotate(6)"/>'
   f'<rect x="-26" y="-8" width="52" height="30" rx="2" fill="{c}"/><path d="M-26 -8l8 -6h36l8 6" fill="#d97706"/>'
   '<path d="M-28 2l56 10" stroke="#dc2626" stroke-width="6"/><text x="0" y="10" font-size="6" font-weight="900" text-anchor="middle" fill="#fff" transform="rotate(10 0 8)">อายัด</text></g>')

def FROG(x,y,s=1,c='#86efac'):
  # กบเขียวพาสเทล ตาโตบนหัว ม่านตาวาว แก้มชมพู ยิ้มกว้าง ขาพับ
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="20" rx="18" ry="3" fill="#000" opacity=".12"/>'
   f'<ellipse cx="-13" cy="15" rx="7" ry="4" fill="{c}" stroke="#16a34a"/><ellipse cx="13" cy="15" rx="7" ry="4" fill="{c}" stroke="#16a34a"/>'
   f'<ellipse cx="0" cy="6" rx="16" ry="12" fill="{c}" stroke="#16a34a"/><ellipse cx="0" cy="10" rx="9" ry="6" fill="#dcfce7"/>'
   f'<circle cx="-8" cy="-6" r="6" fill="{c}" stroke="#16a34a"/><circle cx="8" cy="-6" r="6" fill="{c}" stroke="#16a34a"/>'
   '<circle cx="-8" cy="-6" r="3.6" fill="#fff"/><circle cx="8" cy="-6" r="3.6" fill="#fff"/><circle cx="-7.4" cy="-5.6" r="2.2" fill="#1c1917"/><circle cx="8.6" cy="-5.6" r="2.2" fill="#1c1917"/>'
   '<circle cx="-6.6" cy="-6.6" r=".8" fill="#fff"/><circle cx="9.4" cy="-6.6" r=".8" fill="#fff"/>'
   '<path d="M-7 3q7 5 14 0" stroke="#15803d" stroke-width="1.1" fill="none"/>'
   '<ellipse cx="-11" cy="3" rx="2.4" ry="1.3" fill="#fb7185" opacity=".6"/><ellipse cx="11" cy="3" rx="2.4" ry="1.3" fill="#fb7185" opacity=".6"/></g>')

def PANDA(x,y,s=1):
  # แพนด้าขาวดำ ลายรอบตา ตาวาว แก้มชมพู หูดำ ถือใบไผ่
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="18" ry="3" fill="#000" opacity=".12"/>'
   '<ellipse cx="0" cy="10" rx="16" ry="13" fill="#fafafa" stroke="#a8a29e"/><ellipse cx="-11" cy="12" rx="5" ry="7" fill="#292524"/><ellipse cx="11" cy="12" rx="5" ry="7" fill="#292524"/>'
   '<circle cx="-10" cy="-15" r="5" fill="#292524"/><circle cx="10" cy="-15" r="5" fill="#292524"/><circle cx="0" cy="-5" r="13" fill="#fafafa" stroke="#a8a29e"/>'
   '<ellipse cx="-5" cy="-6" rx="3.6" ry="4.4" fill="#292524" transform="rotate(-20 -5 -6)"/><ellipse cx="5" cy="-6" rx="3.6" ry="4.4" fill="#292524" transform="rotate(20 5 -6)"/>'
   '<circle cx="-5" cy="-6" r="1.6" fill="#fff"/><circle cx="5" cy="-6" r="1.6" fill="#fff"/><circle cx="-4.6" cy="-6.4" r=".6" fill="#292524"/><circle cx="5.4" cy="-6.4" r=".6" fill="#292524"/>'
   '<ellipse cx="0" cy="0" rx="2" ry="1.4" fill="#292524"/><path d="M-3 2.5q3 2.5 6 0" stroke="#292524" stroke-width=".9" fill="none"/>'
   '<ellipse cx="-9" cy="1" rx="2.2" ry="1.2" fill="#fb7185" opacity=".55"/><ellipse cx="9" cy="1" rx="2.2" ry="1.2" fill="#fb7185" opacity=".55"/>'
   '<path d="M14 4l8 -14" stroke="#16a34a" stroke-width="1.6"/><ellipse cx="20" cy="-8" rx="5" ry="2" fill="#4ade80" transform="rotate(-50 20 -8)"/></g>')

def PASSPORT(x,y,c='#1e3a8a',x_=True):
  # หนังสือเดินทาง + ตั๋ว ถูกขีดกากบาท
  return (f'<g transform="translate({x} {y})"><g transform="rotate(-8)"><rect x="-16" y="-22" width="32" height="44" rx="3" fill="{c}"/><circle cy="-4" r="7" fill="none" stroke="#fde68a" stroke-width="1.5"/><path d="M-7 -4h14M0 -11v14" stroke="#fde68a" stroke-width="1"/><rect x="-9" y="10" width="18" height="3" rx="1.5" fill="#fde68a"/></g>'
   '<g transform="translate(18 12) rotate(10)"><rect x="-16" y="-8" width="32" height="16" rx="2" fill="#fff" stroke="#0ea5e9"/><path d="M-10 0l8 -3 2 2 6 -2-6 5z" fill="#0ea5e9"/></g>'
   +('<path d="M-22 -26l48 52M26 -26l-48 52" stroke="#dc2626" stroke-width="4" opacity=".8"/>' if x_ else '')+'</g>')

def PCTBAR(x,y,pct=30,line=50,c='#2563eb',w=90):
  # แถบร้อยละที่ได้รับ เทียบเส้นเกณฑ์
  return (f'<g transform="translate({x} {y})"><rect x="{-w/2}" y="-8" width="{w}" height="16" rx="8" fill="#fff" stroke="#cbd5e1"/>'
   f'<rect x="{-w/2}" y="-8" width="{w*pct/100}" height="16" rx="8" fill="{c}"/><text x="{-w/2+w*pct/200}" y="3.5" font-size="8" font-weight="900" text-anchor="middle" fill="#fff">{pct}%</text>'
   f'<path d="M{-w/2+w*line/100} -14v28" stroke="#dc2626" stroke-width="2" stroke-dasharray="3 2"/><text x="{-w/2+w*line/100}" y="-17" font-size="6.5" font-weight="900" text-anchor="middle" fill="#dc2626">เกณฑ์ {line}%</text></g>')

def OWL(x,y,s=1,c='#d6b48a'):
  # นกฮูกน้ำตาลอ่อน ตากลมโตวงขาว ม่านตาวาว จะงอยปากส้ม แก้มชมพู ขนหู
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="16" ry="3" fill="#000" opacity=".12"/>'
   f'<ellipse cx="0" cy="4" rx="15" ry="18" fill="{c}" stroke="#92400e"/><ellipse cx="0" cy="10" rx="9" ry="10" fill="#fef3c7"/>'
   '<path d="M-13 -12l-3 -9 8 5zM13 -12l3 -9 -8 5z" fill="#a16207"/>'
   '<circle cx="-6" cy="-6" r="6" fill="#fff" stroke="#92400e"/><circle cx="6" cy="-6" r="6" fill="#fff" stroke="#92400e"/>'
   '<circle cx="-6" cy="-5.5" r="3.4" fill="#1c1917"/><circle cx="6" cy="-5.5" r="3.4" fill="#1c1917"/><circle cx="-5" cy="-6.6" r="1.2" fill="#fff"/><circle cx="7" cy="-6.6" r="1.2" fill="#fff"/>'
   '<path d="M-2 0l2 4 2-4z" fill="#f97316"/>'
   '<ellipse cx="-11" cy="2" rx="2.4" ry="1.3" fill="#fb7185" opacity=".55"/><ellipse cx="11" cy="2" rx="2.4" ry="1.3" fill="#fb7185" opacity=".55"/>'
   '<path d="M-6 22v3M-3 22v3M3 22v3M6 22v3" stroke="#f97316" stroke-width="1.5"/></g>')

def DORMBLDG(x,y,c='#f472b6',sign='หอพักหญิง',shop='ร้าน'):
  # ตึกหอพักเหนือร้าน ป้ายไทย "หอพัก" หน้าต่าง 3 ชั้น
  w=''.join(f'<rect x="{-30+(i%3)*22}" y="{-50+(i//3)*16}" width="14" height="10" rx="1.5" fill="#e0f2fe" stroke="#94a3b8"/>' for i in range(9))
  return (f'<g transform="translate({x} {y})"><ellipse cy="22" rx="46" ry="4" fill="#000" opacity=".1"/><rect x="-38" y="-58" width="76" height="80" rx="2" fill="#fff7ed" stroke="#a8a29e"/>'+w+
   f'<rect x="-38" y="0" width="76" height="22" fill="{c}" opacity=".35"/><path d="M-40 0h80" stroke="{c}" stroke-width="3"/><text y="14" font-size="7" font-weight="900" text-anchor="middle" fill="#7c2d12">{shop}</text>'
   f'<rect x="-30" y="-72" width="60" height="13" rx="3" fill="{c}"/><text y="-62.5" font-size="7.5" font-weight="900" text-anchor="middle" fill="#fff">{sign}</text></g>')

def FIREKIT(x,y):
  # ถังดับเพลิงแดง + กล่องยากากบาทเขียว
  return (f'<g transform="translate({x} {y})"><ellipse cy="20" rx="26" ry="3" fill="#000" opacity=".12"/><rect x="-22" y="-14" width="14" height="34" rx="6" fill="#dc2626"/><rect x="-19" y="-20" width="8" height="7" fill="#1e293b"/><path d="M-11 -18q8 -2 8 8" stroke="#1e293b" stroke-width="2" fill="none"/>'
   '<rect x="0" y="0" width="24" height="20" rx="3" fill="#fff" stroke="#16a34a" stroke-width="2"/><path d="M12 4v12M6 10h12" stroke="#16a34a" stroke-width="3.5"/></g>')

def KOALA(x,y,s=1,c='#cbd5e1'):
  # โคอาลาเทาฟู หูกลมใหญ่ขนในหูขาว จมูกดำโต ตาวาว แก้มชมพู
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="17" ry="3" fill="#000" opacity=".12"/>'
   f'<ellipse cx="0" cy="10" rx="15" ry="13" fill="{c}" stroke="#64748b"/><ellipse cx="0" cy="13" rx="8" ry="8" fill="#f1f5f9"/>'
   f'<circle cx="-14" cy="-12" r="8" fill="{c}" stroke="#64748b"/><circle cx="14" cy="-12" r="8" fill="{c}" stroke="#64748b"/><circle cx="-14" cy="-12" r="4.5" fill="#f8fafc"/><circle cx="14" cy="-12" r="4.5" fill="#f8fafc"/>'
   f'<circle cx="0" cy="-5" r="12" fill="{c}" stroke="#64748b"/>'
   '<circle cx="-5" cy="-7" r="2.2" fill="#1c1917"/><circle cx="5" cy="-7" r="2.2" fill="#1c1917"/><circle cx="-4.3" cy="-7.7" r=".8" fill="#fff"/><circle cx="5.7" cy="-7.7" r=".8" fill="#fff"/>'
   '<ellipse cx="0" cy="-1" rx="3.4" ry="4.2" fill="#334155"/><path d="M-3 5q3 2 6 0" stroke="#334155" stroke-width=".9" fill="none"/>'
   '<ellipse cx="-8" cy="1" rx="2.3" ry="1.3" fill="#fb7185" opacity=".55"/><ellipse cx="8" cy="1" rx="2.3" ry="1.3" fill="#fb7185" opacity=".55"/></g>')

def TROPHY(x,y,c='#f59e0b',t='ดีเด่น'):
  # ถ้วยรางวัลทอง ริบบิ้น ประกาย
  return (f'<g transform="translate({x} {y})"><ellipse cy="26" rx="22" ry="3" fill="#000" opacity=".12"/><path d="M-18 -26h36v8a18 18 0 0 1-36 0z" fill="{c}" stroke="#b45309" stroke-width="2"/>'
   '<path d="M-18 -20h-8a8 8 0 0 0 8 12M18 -20h8a8 8 0 0 1-8 12" stroke="#b45309" stroke-width="2.5" fill="none"/><rect x="-4" y="0" width="8" height="12" fill="#d97706"/><rect x="-16" y="12" width="32" height="12" rx="2" fill="#78350f"/>'
   f'<text y="21" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fde68a">{t}</text><path d="M24 -32l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" fill="#fde047"/></g>')

def FINESLIP(x,y,amt='300,000',c='#dc2626'):
  # ใบแจ้งค่าปรับ ตัวเลขใหญ่ ตราแดง
  return (f'<g transform="translate({x} {y}) rotate(-4)"><rect x="-34" y="-24" width="68" height="48" rx="3" fill="#fff" stroke="{c}" stroke-width="2"/><rect x="-34" y="-24" width="68" height="11" rx="3" fill="{c}"/>'
   f'<text y="-16" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fff">ค่าปรับไม่เกิน</text><text y="6" font-size="11" font-weight="900" text-anchor="middle" fill="{c}">{amt}</text>'
   '<text y="17" font-size="6" font-weight="800" text-anchor="middle" fill="#64748b">บาท</text></g>')

# ---- ตัวช่วยจากสายงาน 392–426 (รวมกลับเข้ามา) ----
def SANDGLASS(x,y,c='#a16207',s=1):
  """นาฬิกาทรายตั้งโต๊ะ ทรายไหล (cm-bob) — ใช้สื่อ 'เวลาใกล้หมด'"""
  return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-34" width="28" height="5" rx="2" fill="{c}"/><rect x="-14" y="0" width="28" height="5" rx="2" fill="{c}"/>'
   f'<path d="M-10 -29q0 12 10 15q10-3 10-15z" fill="#e0f2fe" stroke="#94a3b8"/><path d="M-10 0q0-12 10-15q10 3 10 15z" fill="#e0f2fe" stroke="#94a3b8"/>'
   f'<path d="M-6 -27q0 8 6 10q6-2 6-10z" fill="#fbbf24"/><path d="M-8 0q2-7 8-7q6 0 8 7z" fill="#fbbf24"/><path class="cm-bob" d="M0 -16v9" stroke="#f59e0b" stroke-width="1.6"/>'
   f'<path d="M-13 -29v29M13 -29v29" stroke="{c}" stroke-width="2"/></g>')
def CAPY(x,y,s=1,c='#b07a4a'):
  """คาปิบารานั่งชิล มีส้มบนหัว ตา หู แก้มชมพู จมูกใหญ่"""
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="20" ry="13" fill="{c}"/><rect x="-14" y="8" width="6" height="7" rx="3" fill="#8a5a32"/><rect x="8" y="8" width="6" height="7" rx="3" fill="#8a5a32"/>'
   f'<rect x="8" y="-22" width="20" height="18" rx="8" fill="{c}"/><ellipse cx="25" cy="-10" rx="6" ry="5" fill="#8a5a32"/><circle cx="23" cy="-11" r=".9" fill="#1c1917"/><circle cx="27" cy="-11" r=".9" fill="#1c1917"/>'
   f'<circle cx="16" cy="-16" r="1.8" fill="#1c1917"/><circle cx="16.6" cy="-16.6" r=".6" fill="#fff"/><ellipse cx="12" cy="-23" rx="3" ry="2.2" fill="#8a5a32"/><ellipse cx="14" cy="-10" rx="2.6" ry="1.4" fill="#fb7185" opacity=".55"/>'
   f'<circle cx="18" cy="-27" r="4" fill="#fb923c"/><path d="M18 -31l2 -3" stroke="#16a34a" stroke-width="1.4"/></g>')
def PINBOARD(x,y,w,h,items,c='#a16207'):
  """บอร์ดไม้ก๊อกมีกระดาษโน้ตปักหมุด items=[(text,color)]"""
  from fgk import TX; from pk import K
  s=f'<g filter="url(#wsh{K})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#d6a77a" stroke="{c}" stroke-width="3"/></g>'
  for i,(t,cc) in enumerate(items):
    nx=x+6+(i%2)*(w/2-2); ny=y+6+(i//2)*22; r=(-4,3,2,-3)[i%4]
    s+=f'<g transform="rotate({r} {nx+w/4} {ny+9})"><rect x="{nx}" y="{ny}" width="{w/2-10}" height="18" fill="{cc}"/><circle cx="{nx+(w/2-10)/2}" cy="{ny+2}" r="1.8" fill="#dc2626"/>'+TX(nx+3,ny+12,t,4.6,'#1f2937')+'</g>'
  return s
def CALGRID(x,y,title,marks=None,hol=None,c='#2563eb',w=70):
  """ปฏิทินเดือนย่อ 5x7 ช่อง marks={วัน:สี} วงวันสำคัญ hol=[วันหยุดสีแดง]"""
  from fgk import TX; from pk import K
  marks=marks or {}; hol=hol or []; cw=w/7; ch=8
  s=f'<g filter="url(#wsh{K})"><rect x="{x}" y="{y}" width="{w}" height="{12+ch*5+4}" rx="4" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w}" height="11" rx="4" fill="{c}"/>'+TX(x+w/2,y+8,title,5,'#fff','middle')
  for d in range(1,32):
    i=d-1; cx=x+cw*(i%7)+cw/2; cy=y+18+ch*(i//7)
    if d in hol: s+=f'<rect x="{cx-cw/2+.5}" y="{cy-5.5}" width="{cw-1}" height="{ch-1}" rx="1.5" fill="#fecaca"/>'
    if d in marks: s+=f'<circle cx="{cx}" cy="{cy-1.6}" r="3.8" fill="none" stroke="{marks[d]}" stroke-width="1.4"/>'
    s+=TX(cx,cy,str(d),3.8,'#b91c1c' if d in hol else '#334155','middle')
  return s
def THERMO(x,y,val='39°',c='#ef4444'):
  """ปรอทวัดไข้ มีสเกลและค่าตัวเลข"""
  from fgk import TX
  return (f'<g transform="translate({x} {y})"><rect x="-4" y="-34" width="8" height="34" rx="4" fill="#fff" stroke="#94a3b8"/><circle cy="2" r="6" fill="{c}"/><rect x="-2" y="-26" width="4" height="28" rx="2" fill="{c}"/>'
   +''.join(f'<path d="M4 {-30+i*6}h3" stroke="#94a3b8"/>' for i in range(5))+'</g>'+TX(x+12,y-22,val,6,c))
def DUCKLING(x,y,s=1):
  """ลูกเป็ดเหลือง ตาวาว แก้มชมพู ปากส้ม ปีกเล็ก ขนบนหัว"""
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="13" ry="10" fill="#fde047"/><path d="M-6 -2q-6 4 0 8" fill="#facc15"/><circle cx="8" cy="-12" r="8" fill="#fde047"/>'
   '<path d="M7 -20q2 -4 4 0q2 -3 3 1" stroke="#facc15" stroke-width="1.6" fill="none"/><path d="M15 -12l6 1.5l-6 2z" fill="#fb923c"/><circle cx="10" cy="-14" r="1.6" fill="#1c1917"/><circle cx="10.5" cy="-14.6" r=".5" fill="#fff"/>'
   '<ellipse cx="9" cy="-9.6" rx="2" ry="1.2" fill="#fb7185" opacity=".6"/><path d="M-4 10v4M3 10v4" stroke="#fb923c" stroke-width="1.6"/></g>')
def TIMELINE(x,y,w,pts,c='#2563eb'):
  """เส้นเวลาแนวนอน pts=[(สัดส่วน0-1, ป้าย, สี)] หมุดวงกลม + ป้ายใต้หมุด — ใช้เล่าลำดับวันตามมาตรา"""
  from fgk import TX
  s=f'<path d="M{x} {y}h{w}" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/><path d="M{x+w} {y}l-5 -3.5v7z" fill="{c}"/>'
  for f,t,cc in pts:
    px=x+f*w
    s+=f'<circle cx="{px}" cy="{y}" r="4.2" fill="#fff" stroke="{cc}" stroke-width="2"/><circle cx="{px}" cy="{y}" r="1.6" fill="{cc}"/>'+TX(px,y+12,t,4.6,cc,'middle')
  return s
def ALPACA(x,y,s=1,c='#fef3c7'):
  """อัลปากาขนฟู คอยาว หูตั้ง ตาวาว แก้มชมพู ผ้าพันคอ"""
  fluff=''.join(f'<circle cx="{dx}" cy="{dy}" r="5" fill="{c}"/>' for dx,dy in [(-12,0),(-6,-4),(0,-5),(6,-4),(12,0),(-8,6),(0,7),(8,6)])
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="16" ry="3" fill="#000" opacity=".12"/>'
   f'<rect x="-11" y="8" width="5" height="14" rx="2.5" fill="#e7d3a8"/><rect x="6" y="8" width="5" height="14" rx="2.5" fill="#e7d3a8"/>{fluff}'
   f'<rect x="4" y="-26" width="11" height="24" rx="5.5" fill="{c}"/><path d="M3 -8h13" stroke="#f472b6" stroke-width="3.2" stroke-linecap="round"/>'
   f'<ellipse cx="10" cy="-30" rx="9" ry="8" fill="{c}"/><circle cx="6" cy="-37" r="3.2" fill="{c}"/><circle cx="10" cy="-38" r="3.4" fill="{c}"/><circle cx="14" cy="-37" r="3.2" fill="{c}"/>'
   '<path d="M4 -36l-2 -7l4 3z" fill="#e7d3a8"/><path d="M16 -36l2 -7l-4 3z" fill="#e7d3a8"/>'
   '<ellipse cx="12" cy="-26" rx="4.5" ry="3.4" fill="#fff7ed"/><path d="M11 -26.5l1 1l1 -1M12 -25.5v1.2" stroke="#78350f" stroke-width=".7" fill="none"/>'
   '<circle cx="7" cy="-31" r="1.6" fill="#1c1917"/><circle cx="14" cy="-31" r="1.6" fill="#1c1917"/><circle cx="7.5" cy="-31.5" r=".5" fill="#fff"/><circle cx="14.5" cy="-31.5" r=".5" fill="#fff"/>'
   '<ellipse cx="4.5" cy="-27.5" rx="1.8" ry="1.1" fill="#fb7185" opacity=".6"/><ellipse cx="17" cy="-27.5" rx="1.8" ry="1.1" fill="#fb7185" opacity=".6"/></g>')
def HANDOVER(x,y,c='#7c3aed'):
  """กล่องส่งมอบ: ดวงตรา + สมุดบัญชี + กุญแจ (อำนาจจัดการเปลี่ยนมือ)"""
  from fgk import TX; from pk import K
  return (f'<g filter="url(#wsh{K})"><path d="M{x} {y}h56l-6 26h-44z" fill="#e9d5ff" stroke="{c}" stroke-width="1.6"/></g>'
   f'<rect x="{x+6}" y="{y-16}" width="18" height="22" rx="2" fill="#1e3a8a"/><rect x="{x+9}" y="{y-13}" width="12" height="3" fill="#fde68a"/>'
   f'<rect x="{x+28}" y="{y-10}" width="8" height="10" rx="1" fill="#b91c1c"/><ellipse cx="{x+32}" cy="{y-11}" rx="6" ry="3" fill="#dc2626"/>'
   f'<circle cx="{x+46}" cy="{y-8}" r="4" fill="none" stroke="#ca8a04" stroke-width="2"/><path d="M{x+46} {y-4}v8M{x+46} {y+1}h3" stroke="#ca8a04" stroke-width="2"/>'
   +TX(x+28,y+16,'ส่งมอบ',5.2,c,'middle'))
def GAVEL(x,y,s=1,rot=-25):
  """ค้อนศาลไม้ + แท่นรอง (cm-bob ที่หัวค้อน) — สื่อคำสั่งศาล"""
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="8" rx="16" ry="4" fill="#78350f"/><ellipse cx="0" cy="6" rx="16" ry="4" fill="#a16207"/>'
   f'<g class="cm-bob" transform="rotate({rot})"><rect x="-2" y="-30" width="4" height="30" rx="2" fill="#92400e"/><rect x="-12" y="-38" width="24" height="11" rx="3" fill="#b45309"/><rect x="-14" y="-37" width="3" height="9" rx="1" fill="#fbbf24"/><rect x="11" y="-37" width="3" height="9" rx="1" fill="#fbbf24"/></g></g>')
def MINIBUB(x,y,t,c='#334155',bgc='#fff',w=None):
  """บับเบิลคำพูดเล็กของตัวประกอบในฉาก (ข้อความ ≤ 12 ตัว) ปลายชี้ลงซ้าย"""
  from fgk import TX
  w=w or 8+len(t)*4.4
  return (f'<g><rect x="{x}" y="{y-9}" width="{w}" height="14" rx="7" fill="{bgc}" stroke="{c}" stroke-width="1"/><path d="M{x+8} {y+5}l-4 6l9 -6" fill="{bgc}" stroke="{c}" stroke-width="1"/>'
   +TX(x+w/2,y+1.6,t,5,c,'middle')+'</g>')
def COMPARE2(x,y,w,h,la,lb,rows,ca='#64748b',cb='#0f766e'):
  """การ์ดเทียบ 2 คอลัมน์ (เช่น ฟื้นฟูทั่วไป vs SME) rows=[(ซ้าย,ขวา)]"""
  from fgk import TX; from pk import K
  s=f'<g filter="url(#wsh{K})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff"/></g>'
  s+=f'<rect x="{x}" y="{y}" width="{w/2}" height="12" rx="6" fill="{ca}"/><rect x="{x+w/2}" y="{y}" width="{w/2}" height="12" rx="6" fill="{cb}"/>'
  s+=TX(x+w/4,y+8.5,la,5,'#fff','middle')+TX(x+w*3/4,y+8.5,lb,5,'#fff','middle')+f'<path d="M{x+w/2} {y+14}v{h-18}" stroke="#e2e8f0"/>'
  for i,(a,b) in enumerate(rows):
    yy=y+22+i*9; s+=TX(x+w/4,yy,a,4.6,'#475569','middle')+TX(x+w*3/4,yy,b,4.6,cb,'middle')
  return s
def SLOTH(x,y,s=1,c='#c8a27a'):
  """สลอธห้อยกิ่ง ยิ้มง่วงๆ หน้ากากตา แขนยาวกอดกิ่ง"""
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -22h60" stroke="#78350f" stroke-width="4" stroke-linecap="round"/>'
   '<path d="M-24 -26q3 -6 6 0" stroke="#4d7c0f" stroke-width="3" fill="#84cc16"/><path d="M20 -26q3 -6 6 0" stroke="#4d7c0f" stroke-width="3" fill="#84cc16"/>'
   f'<path d="M-12 -22q-2 14 4 20M12 -22q2 14 -4 20" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round"/>'
   f'<ellipse cx="0" cy="6" rx="14" ry="16" fill="{c}"/><circle cx="0" cy="-6" r="10" fill="#f5e6d3"/>'
   '<ellipse cx="-4.5" cy="-7" rx="3.4" ry="2.2" fill="#78350f" transform="rotate(-15 -4.5 -7)"/><ellipse cx="4.5" cy="-7" rx="3.4" ry="2.2" fill="#78350f" transform="rotate(15 4.5 -7)"/>'
   '<path d="M-6 -7.4q1.4 1 2.6 0M3.4 -7.4q1.4 1 2.6 0" stroke="#fff" stroke-width=".9" fill="none"/><ellipse cx="0" cy="-3.6" rx="1.6" ry="1.1" fill="#3f2a1a"/>'
   '<path d="M-2.6 -1.4q2.6 2 5.2 0" stroke="#3f2a1a" stroke-width=".9" fill="none"/><ellipse cx="-7" cy="-2.4" rx="1.8" ry="1" fill="#fb7185" opacity=".55"/><ellipse cx="7" cy="-2.4" rx="1.8" ry="1" fill="#fb7185" opacity=".55"/></g>')
def PIGGY(x,y,s=1,c='#f9a8d4',t=''):
  """กระปุกหมูออมสิน + ช่องหยอด + เหรียญลอย (ป้ายบนตัวได้)"""
  from fgk import TX
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="16" rx="18" ry="3" fill="#000" opacity=".12"/>'
   f'<rect x="-12" y="8" width="5" height="8" rx="2" fill="{c}"/><rect x="7" y="8" width="5" height="8" rx="2" fill="{c}"/>'
   f'<ellipse cx="0" cy="0" rx="18" ry="13" fill="{c}"/><ellipse cx="17" cy="1" rx="5" ry="4.4" fill="#f472b6"/><circle cx="16" cy="0" r=".9" fill="#831843"/><circle cx="18.6" cy="0" r=".9" fill="#831843"/>'
   f'<path d="M4 -12l3 -6l4 6z" fill="{c}"/><circle cx="9" cy="-4" r="1.5" fill="#1c1917"/><rect x="-6" y="-13" width="10" height="2.4" rx="1.2" fill="#831843"/>'
   '<circle cx="-1" cy="-22" r="5" fill="#fbbf24" stroke="#d97706"/><path d="M-18 0q-6 -3 -4 -8" stroke="#f472b6" stroke-width="1.6" fill="none"/>'
   +(TX(-2,5,t,5.4,'#831843','middle') if t else '')+'</g>')
def CASEBOX(x,y,t='ปิดคดี',c='#475569',lid=True):
  """กล่องเก็บแฟ้มคดี มีแฟ้มโผล่ ป้ายหน้ากล่อง (lid=False = เปิดฝา แฟ้มโผล่ = เปิดคดีใหม่)"""
  from fgk import TX; from pk import K
  s=f'<g filter="url(#wsh{K})"><rect x="{x}" y="{y}" width="56" height="34" rx="3" fill="#e7d3a8" stroke="#a16207" stroke-width="1.4"/></g>'
  s+=''.join(f'<rect x="{x+8+i*13}" y="{y-(10 if not lid else 4)}" width="11" height="14" rx="1.5" fill="{cc}"/>' for i,cc in enumerate(['#93c5fd','#fca5a5','#86efac']))
  if lid: s+=f'<rect x="{x-3}" y="{y-6}" width="62" height="9" rx="2" fill="#d6b77a" stroke="#a16207" stroke-width="1.2"/>'
  else: s+=f'<rect x="{x+40}" y="{y-24}" width="9" height="30" rx="2" fill="#d6b77a" stroke="#a16207" transform="rotate(30 {x+44} {y-9})"/>'
  return s+f'<rect x="{x+12}" y="{y+12}" width="32" height="12" rx="2" fill="#fff"/>'+TX(x+28,y+20.5,t,5,c,'middle')
def TALLY(x,y,rows,c='#1e293b',w=80):
  """กระดานตัวเลขสำคัญ rows=[(ตัวเลข,ความหมาย)] ตัวเลขใหญ่ซ้าย คำอธิบายขวา"""
  from fgk import TX; from pk import K
  h=10+len(rows)*12
  s=f'<g filter="url(#wsh{K})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}"/></g>'
  for i,(n,t) in enumerate(rows):
    yy=y+14+i*12; s+=TX(x+8,yy,n,6.4,'#fde047')+TX(x+30,yy,t,4.8,'#e2e8f0')
  return s
def SUITCASE(x,y,s=1,c='#0ea5e9'):
  """กระเป๋าเดินทางมีล้อ ป้ายห้อย สติกเกอร์เครื่องบิน (สื่อหนีไปต่างประเทศ)"""
  from fgk import TX
  return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-4" y="-34" width="8" height="10" rx="2" fill="none" stroke="#475569" stroke-width="2.4"/>'
   f'<rect x="-16" y="-26" width="32" height="40" rx="5" fill="{c}"/><path d="M-8 -22v32M8 -22v32" stroke="#fff" stroke-width="1.6" opacity=".6"/>'
   '<circle cx="-10" cy="17" r="3" fill="#1e293b"/><circle cx="10" cy="17" r="3" fill="#1e293b"/>'
   '<path d="M14 -18l8 4v8" stroke="#a16207" stroke-width="1" fill="none"/><rect x="18" y="-6" width="9" height="6" rx="1" fill="#fde68a"/>'
   '<path d="M-6 -6l12 -4l-2 3l4 1l-3 1l-1 3l-2 -3z" fill="#fff"/></g>')
def FLAMINGO(x,y,s=1):
  """ฟลามิงโกยืนขาเดียว คอโค้ง จะงอยดำปลาย ตาเล็ก"""
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="26" rx="10" ry="2.4" fill="#000" opacity=".12"/>'
   '<path d="M0 0v26M0 12l7 -6" stroke="#f472b6" stroke-width="1.8" fill="none"/>'
   '<ellipse cx="0" cy="-4" rx="12" ry="8" fill="#f9a8d4"/><path d="M-10 -6q-6 -2 -8 4q6 0 8 -1" fill="#f472b6"/>'
   '<path d="M8 -8q6 -10 0 -18q-6 -8 2 -12" stroke="#f9a8d4" stroke-width="4" fill="none" stroke-linecap="round"/>'
   '<circle cx="11" cy="-38" r="5" fill="#f9a8d4"/><path d="M15 -38q6 1 5 6l-3 -2z" fill="#fff"/><path d="M19 -34l1 3l-3 -2z" fill="#1f2937"/>'
   '<circle cx="12" cy="-39.4" r="1.1" fill="#1f2937"/><ellipse cx="9.5" cy="-36.4" rx="1.4" ry=".8" fill="#fb7185" opacity=".6"/></g>')
def NAMESWAP(x,y,old,new,c='#7c3aed'):
  """ป้ายร้านชื่อใหม่แปะทับชื่อเก่า (มุมชื่อเก่าโผล่) — สื่อใช้ชื่ออื่นค้าขาย"""
  from fgk import TX; from pk import K
  return (f'<g filter="url(#wsh{K})"><rect x="{x}" y="{y}" width="70" height="22" rx="3" fill="#e5e7eb"/></g>'+TX(x+35,y+14,old,5.6,'#94a3b8','middle')
   +f'<rect x="{x+6}" y="{y-6}" width="66" height="20" rx="3" fill="{c}" transform="rotate(-5 {x+39} {y+4})"/>'
   +f'<g transform="rotate(-5 {x+39} {y+4})">'+TX(x+39,y+7.5,new,6,'#fff','middle')+'</g>')
def QUOTESLIP(x,y,no='QT-0912',exp='ยืนราคา 7 วัน',c='#0f766e'):
  """ใบเสนอราคา หัวสี มีเลขที่ แถบวันหมดอายุ และช่องลายเซ็นลูกค้า"""
  from fgk import TX; from pk import K
  return (f'<g filter="url(#wsh{K})"><rect x="{x}" y="{y}" width="64" height="76" rx="4" fill="#fff"/></g><rect x="{x}" y="{y}" width="64" height="13" rx="4" fill="{c}"/>'
   +TX(x+32,y+9.4,'ใบเสนอราคา',5.4,'#fff','middle')+TX(x+6,y+21,no,4.4,'#64748b')
   +''.join(f'<path d="M{x+6} {y+28+i*7}h52" stroke="#e2e8f0" stroke-width="2"/>' for i in range(4))
   +f'<rect x="{x+4}" y="{y+56}" width="56" height="8" rx="2" fill="#fef3c7"/>'+TX(x+32,y+62,exp,4.4,'#b45309','middle')
   +f'<path d="M{x+8} {y+71}h26" stroke="#94a3b8" stroke-dasharray="2 2"/>'+TX(x+44,y+72,'ลงชื่อ',4,'#94a3b8','middle'))
def SCAFFOLD(x,y,w=70,h=56,c='#f59e0b'):
  """บ้านกำลังต่อเติม: โครงหลังคา + นั่งร้านเหล็ก + ผนังใหม่สีอ่อน"""
  s=f'<path d="M{x} {y}l{w/2} -22l{w/2} 22z" fill="#fca5a5" stroke="#b91c1c" stroke-width="1.2"/><rect x="{x+4}" y="{y}" width="{w-8}" height="{h}" fill="#fef3c7" stroke="#d6d3d1"/>'
  s+=f'<rect x="{x+w/2-7}" y="{y+h-20}" width="14" height="20" fill="#a16207"/>'
  for i in range(4): s+=f'<path d="M{x-6+i*((w+12)/3)} {y-8}v{h+8}" stroke="{c}" stroke-width="2"/>'
  for j in range(3): s+=f'<path d="M{x-6} {y+j*h/2.4}h{w+12}" stroke="{c}" stroke-width="2"/>'
  return s
def TOUCAN(x,y,s=1):
  """นกทูแคนปากใหญ่สีส้มเหลือง เกาะกิ่ง"""
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 12h28" stroke="#78350f" stroke-width="3" stroke-linecap="round"/>'
   '<ellipse cx="0" cy="0" rx="9" ry="12" fill="#1f2937"/><ellipse cx="2" cy="-2" rx="5" ry="6" fill="#fef9c3"/>'
   '<path d="M6 -8q16 -2 18 6q-10 4 -18 0z" fill="#fb923c"/><path d="M6 -8q16 -2 18 6l-18 -3z" fill="#facc15"/><circle cx="23" cy="-2" r="1.4" fill="#dc2626"/>'
   '<circle cx="3" cy="-7" r="2.6" fill="#38bdf8"/><circle cx="3" cy="-7" r="1.2" fill="#111"/><circle cx="3.5" cy="-7.5" r=".4" fill="#fff"/>'
   '<path d="M-6 10l-2 6M2 10l1 6" stroke="#38bdf8" stroke-width="1.6"/><path d="M-8 4q-6 6 -4 12" stroke="#111" stroke-width="3" fill="none"/></g>')
def RECEIPTSLIP(x,y,amt='12,000',c='#0f766e',stamp='ชำระแล้ว'):
  """ใบเสร็จขอบหยัก ยอดเงิน ตราประทับ"""
  from fgk import TX
  zig=''.join(f'l3 4l3 -4' for _ in range(8))
  return (f'<path d="M{x} {y}h48v54{zig.replace("l3 4l3 -4","l-3 4l-3 -4")}z" fill="#fff" stroke="#cbd5e1"/>'
   +TX(x+24,y+9,'ใบเสร็จรับเงิน',4.8,c,'middle')+''.join(f'<path d="M{x+6} {y+16+i*6}h36" stroke="#e2e8f0" stroke-width="2"/>' for i in range(3))
   +TX(x+24,y+42,amt,6.4,'#1e293b','middle')+f'<g transform="rotate(-12 {x+30} {y+48})"><rect x="{x+12}" y="{y+43}" width="36" height="10" rx="2" fill="none" stroke="{c}" stroke-width="1.4"/>'+TX(x+30,y+50.5,stamp,4.4,c,'middle')+'</g>')
def TRIO(x,y,cols=('#f59e0b','#3b82f6','#ec4899'),s=1):
  """หุ้นส่วน 3 คน หัวกลม+ไหล่ ยืนเรียง (ตัวประกอบเล็ก)"""
  out=f'<g transform="translate({x} {y}) scale({s})">'
  for i,c in enumerate(cols):
    dx=i*16; out+=f'<path d="M{dx-8} 18q8 -12 16 0z" fill="{c}"/><circle cx="{dx}" cy="0" r="6" fill="#e8b896"/><path d="M{dx-6} -2q6 -8 12 0" fill="#3f2a1a"/>'
  return out+'</g>'
def SNAIL(x,y,s=1,c='#f9a8d4'):
  """หอยทากเปลือกก้นหอย ตาบนก้าน ยิ้ม (สื่อมาช้า)"""
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="10" rx="18" ry="3" fill="#000" opacity=".1"/>'
   '<path d="M-16 8q0 -4 6 -4h22q6 0 8 4z" fill="#bef264"/><path d="M14 4q4 -10 2 -16M18 4q6 -10 6 -15" stroke="#84cc16" stroke-width="2" fill="none"/>'
   '<circle cx="16" cy="-12" r="2" fill="#1f2937"/><circle cx="24" cy="-11" r="2" fill="#1f2937"/>'
   f'<circle cx="-2" cy="-4" r="11" fill="{c}"/><path d="M-2 -4m-7 0a7 7 0 1 0 7 -7a5 5 0 1 1 -5 5a3 3 0 1 0 3 -3" stroke="#be185d" stroke-width="1.6" fill="none"/>'
   '<path d="M14 2q2 2 4 0" stroke="#3f6212" stroke-width="1" fill="none"/></g>')
def WAREHOUSEBLDG(x,y,w=80,c='#64748b'):
  """อาคารคลังสินค้าหลังคาโค้ง ประตูม้วน ป้ายเลขคลัง"""
  from fgk import TX
  return (f'<path d="M{x} {y}q{w/2} -26 {w} 0v42h-{w}z" fill="#e2e8f0" stroke="{c}" stroke-width="1.6"/>'
   f'<rect x="{x+w*.3}" y="{y+12}" width="{w*.4}" height="30" fill="#cbd5e1" stroke="{c}"/>'+''.join(f'<path d="M{x+w*.3} {y+16+i*5}h{w*.4}" stroke="#94a3b8"/>' for i in range(5))
   +f'<rect x="{x+w*.36}" y="{y-6}" width="{w*.28}" height="9" rx="2" fill="{c}"/>'+TX(x+w/2,y+0.5,'คลัง 3',4.6,'#fff','middle'))
def CERTSHARE(x,y,t='ใบหุ้น',c='#7c3aed'):
  """ใบหุ้นกรอบลายเส้นทอง ตราวงกลม"""
  from fgk import TX; from pk import K
  return (f'<g filter="url(#wsh{K})"><rect x="{x}" y="{y}" width="66" height="44" rx="3" fill="#fefce8"/></g><rect x="{x+3}" y="{y+3}" width="60" height="38" rx="2" fill="none" stroke="#ca8a04" stroke-dasharray="2 1.5"/>'
   +TX(x+33,y+14,t,6,c,'middle')+f'<path d="M{x+10} {y+22}h34M{x+10} {y+28}h28" stroke="#d6d3d1" stroke-width="2"/><circle cx="{x+52}" cy="{y+31}" r="6" fill="{c}" opacity=".85"/>')
def PANGOLIN(x,y,s=1,c='#a16207'):
  """ตัวนิ่มเกล็ดซ้อน หางยาว จมูกแหลม ตาเล็ก"""
  sc=''.join(f'<path d="M{-14+i*6} {-4+abs(i-2)*1.5}q3 -6 6 0" fill="#ca8a04" stroke="{c}" stroke-width=".8"/>' for i in range(6))
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="10" rx="22" ry="3" fill="#000" opacity=".1"/>'
   f'<path d="M-18 6q-10 -2 -14 -10q6 6 14 4z" fill="{c}"/><ellipse cx="0" cy="0" rx="18" ry="9" fill="#d97706"/>{sc}'
   f'<path d="M16 -2q10 0 14 4q-6 3 -14 2z" fill="#fcd34d"/><circle cx="20" cy="-1" r="1.3" fill="#1f2937"/><circle cx="20.4" cy="-1.4" r=".4" fill="#fff"/>'
   '<rect x="-10" y="6" width="4" height="5" rx="2" fill="#92400e"/><rect x="6" y="6" width="4" height="5" rx="2" fill="#92400e"/></g>')

# ---- ชุด 489–496: เอกสารติ๊กถูก / การ์ดขั้นตอน / แถบโน้ต (ตำแหน่ง: เนื้อหาเริ่ม y≥64) ----
_F='font-family="sans-serif" font-weight="900"'
def LETTER(x,y,title,items,c='#ea580c',w=112,rot=-2,cols=2,rowh=12):
    per=(len(items)+cols-1)//cols; h=18+per*rowh
    s=(f'<g transform="translate({x} {y}) rotate({rot})"><g filter="drop-shadow(0 3px 4px rgba(0,0,0,.18))"><rect width="{w}" height="{h}" rx="3" fill="#fffdf7"/></g>'
       f'<rect width="{w}" height="13" rx="3" fill="{c}"/><text x="{w/2}" y="9.5" text-anchor="middle" font-size="6.4" fill="#fff" {_F}>{title}</text>')
    cw=(w-8)/cols
    for i,t in enumerate(items):
        cx=6+(i//per)*cw; cy=22+(i%per)*rowh
        s+=(f'<circle cx="{cx+4}" cy="{cy}" r="4.2" fill="#dcfce7" stroke="#16a34a" stroke-width="1"/><path d="M{cx+2} {cy}l1.6 1.8l3 -3.4" stroke="#16a34a" stroke-width="1.3" fill="none"/>'
            f'<text x="{cx+11}" y="{cy+2.2}" font-size="5.6" fill="#334155" {_F}>{t}</text>')
    return s+'</g>'
def STEPCARD(x,y,n,t,sub,c,icon=''):
    return (f'<g transform="translate({x} {y})"><g filter="drop-shadow(0 2px 3px rgba(0,0,0,.15))"><rect width="58" height="36" rx="7" fill="#fff" stroke="{c}" stroke-width="2"/></g>'
      f'<circle cx="10" cy="10" r="6" fill="{c}"/><text x="10" y="13" text-anchor="middle" font-size="7" fill="#fff" {_F}>{n}</text>{icon}'
      f'<text x="29" y="24" text-anchor="middle" font-size="6.6" fill="#1e293b" {_F}>{t}</text><text x="29" y="32" text-anchor="middle" font-size="5.2" fill="#64748b" {_F}>{sub}</text></g>')
def ARROW(x,y,c='#334155',l=8):
    return f'<path d="M{x} {y}h{l}" stroke="{c}" stroke-width="2.2"/><path d="M{x+l} {y}l-4 -3v6z" fill="{c}"/>'
def NOTEBAR(x,y,t,c='#047857',w=132,rot=-2):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect width="{w}" height="15" rx="7.5" fill="{c}"/><text x="{w/2}" y="10" text-anchor="middle" font-size="5.4" fill="#fff" {_F}>{t}</text></g>'
def ICON(k,c):
    d={'mag':f'<g transform="translate(44 10) scale(.7)"><circle r="6" fill="#fff" stroke="{c}" stroke-width="2"/><path d="M4 4l5 5" stroke="{c}" stroke-width="2.6"/></g>',
       'pen':f'<g transform="translate(46 10) rotate(35) scale(.7)"><rect x="-2.5" y="-9" width="5" height="16" rx="1" fill="{c}"/><path d="M-2.5 7l2.5 5l2.5 -5z" fill="#fde68a"/></g>',
       'mail':f'<g transform="translate(40 4) scale(.75)"><rect width="16" height="12" rx="1.5" fill="#fff" stroke="{c}" stroke-width="1.4"/><path d="M0 0l8 6l8 -6" stroke="{c}" stroke-width="1.4" fill="none"/></g>',
       'clock':f'<g transform="translate(46 10)"><circle r="6" fill="#fff" stroke="{c}" stroke-width="1.6"/><path d="M0 -3.5v3.5l2.5 2" stroke="{c}" stroke-width="1.4" fill="none"/></g>',
       'shield':f'<g transform="translate(46 10)"><path d="M0 -7l6 2v4c0 4 -3 6 -6 7c-3 -1 -6 -3 -6 -7v-4z" fill="#fff" stroke="{c}" stroke-width="1.6"/></g>',
       'coin':f'<g transform="translate(46 10)"><circle r="6" fill="#fde68a" stroke="{c}" stroke-width="1.6"/><text y="2.6" text-anchor="middle" font-size="7" fill="{c}" {_F}>฿</text></g>'}
    return d.get(k,'')
def CRACKWALL(x,y,w=70,h=80,c='#a8a29e'):
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" fill="#e7e5e4" stroke="{c}" stroke-width="1.6"/>'
      +''.join(f'<path d="M0 {i*12}h{w}" stroke="#d6d3d1" stroke-width="1"/>' for i in range(1,h//12+1))
      +f'<path d="M{w*.6} 0l-6 16l8 10l-10 14l6 12l-8 {h-52}" stroke="#57534e" stroke-width="1.8" fill="none"/></g>')
def TILTSIGN(x,y,t='ร้านร้าง',c='#64748b',rot=14):
    return (f'<g transform="translate({x} {y})"><path d="M0 0v34" stroke="#57534e" stroke-width="3"/><g transform="rotate({rot})"><rect x="-4" y="-2" width="60" height="22" rx="2" fill="#f1f5f9" stroke="{c}" stroke-width="2"/>'
      f'<text x="26" y="12.5" text-anchor="middle" font-size="7" fill="{c}" {_F}>{t}</text><circle cx="2" cy="2" r="1.4" fill="#78716c"/></g>'
      f'<path d="M40 30l4 6M48 26l6 4" stroke="#f59e0b" stroke-width="2" stroke-linecap="round"/></g>')
def FRUITSTALL(x,y,fallen=False):
    s=f'<g transform="translate({x} {y})"><rect x="0" y="20" width="70" height="26" fill="#a16207"/><path d="M-4 20h78l-6 -8h-66z" fill="#facc15"/>'
    cols=['#f97316','#ef4444','#84cc16','#facc15','#f97316','#a855f7']
    for i,cc in enumerate(cols):
        cx=8+i*11; cy=(30+((i*7)%9)) if fallen else 14
        s+=f'<circle cx="{cx}" cy="{cy if not fallen else cy+18}" r="4.6" fill="{cc}"/>'
    return s+'</g>'
def TENT(x,y,torn=False,c='#0ea5e9'):
    return (f'<g transform="translate({x} {y})"><path d="M0 40l30 -40l30 40z" fill="{c}"/><path d="M30 0l-6 40h12z" fill="#0c4a6e" opacity=".5"/>'
      +(f'<path d="M14 22l6 4l-4 4l7 3" stroke="#fff" stroke-width="2" fill="none"/><path d="M40 18l5 6" stroke="#fff" stroke-width="2"/>' if torn else '')+'</g>')
def WINDLINES(x,y,c='#94a3b8'):
    return ''.join(f'<path d="M{x} {y+i*10}q14 -6 28 0t28 0" stroke="{c}" stroke-width="1.6" fill="none" opacity=".7"/>' for i in range(3))
def SHOPFRONT(x,y,w=96,c='#0f766e',t='ร้าน'):
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="70" fill="#fff7ed" stroke="#78716c" stroke-width="1.4"/><path d="M-4 0h{w+8}l-6 -12h-{w-4}z" fill="{c}"/>'
      +''.join(f'<path d="M{-4+i*((w+8)/6)} 0l{(w+8)/12} -12" stroke="#fff" stroke-width="3" opacity=".5"/>' for i in range(6))
      +f'<rect x="8" y="10" width="{w/2-12}" height="26" fill="#bae6fd" stroke="#78716c"/><rect x="{w/2+4}" y="10" width="{w/2-12}" height="60" fill="#e7e5e4" stroke="#78716c"/>'
      f'<rect x="{w/2-30}" y="-30" width="60" height="14" rx="3" fill="#fff" stroke="{c}" stroke-width="1.6"/><text x="{w/2}" y="-20" text-anchor="middle" font-size="7" fill="{c}" {_F}>{t}</text></g>')
def STAIRS(x,y,n=5,c='#a8a29e'):
    return ''.join(f'<rect x="{x+i*9}" y="{y-i*8}" width="{(n-i)*9}" height="8" fill="#e7e5e4" stroke="{c}" stroke-width="1"/>' for i in range(n))
def SPEAKER(x,y,c='#7c3aed'):
    return (f'<g transform="translate({x} {y})"><rect width="20" height="30" rx="3" fill="#1e1b4b"/><circle cx="10" cy="10" r="5" fill="#4c1d95"/><circle cx="10" cy="22" r="6" fill="#4c1d95"/>'
      f'<path d="M24 8q6 6 0 14M28 4q10 10 0 22" stroke="{c}" stroke-width="2" fill="none"/><text x="40" y="6" font-size="9" fill="{c}" {_F}>♪</text></g>')

def BEAR(x,y,s=1,c='#c08457'):
  # หมีน้ำตาลอ่อน ปากสีครีม หูกลมในชมพู ตาวาว แก้มชมพู ถือป้ายเล็ก
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="17" ry="3" fill="#000" opacity=".12"/>'
   f'<ellipse cx="0" cy="10" rx="14" ry="13" fill="{c}" stroke="#7c4a24"/><ellipse cx="0" cy="13" rx="8" ry="8" fill="#fde7c8"/>'
   f'<circle cx="-10" cy="-15" r="5.5" fill="{c}" stroke="#7c4a24"/><circle cx="10" cy="-15" r="5.5" fill="{c}" stroke="#7c4a24"/><circle cx="-10" cy="-15" r="2.8" fill="#fbcfe8"/><circle cx="10" cy="-15" r="2.8" fill="#fbcfe8"/>'
   f'<circle cx="0" cy="-5" r="12" fill="{c}" stroke="#7c4a24"/><ellipse cx="0" cy="0" rx="6" ry="4.6" fill="#fde7c8"/>'
   '<circle cx="-4.6" cy="-7" r="2.1" fill="#1c1917"/><circle cx="4.6" cy="-7" r="2.1" fill="#1c1917"/><circle cx="-4" cy="-7.7" r=".8" fill="#fff"/><circle cx="5.2" cy="-7.7" r=".8" fill="#fff"/>'
   '<ellipse cx="0" cy="-1.6" rx="2" ry="1.4" fill="#3f2a1d"/><path d="M-2.4 1.6q2.4 2 4.8 0" stroke="#3f2a1d" stroke-width=".9" fill="none"/>'
   '<ellipse cx="-8.5" cy="-1" rx="2.2" ry="1.2" fill="#fb7185" opacity=".55"/><ellipse cx="8.5" cy="-1" rx="2.2" ry="1.2" fill="#fb7185" opacity=".55"/></g>')

def VATCERT(x,y,t='ใบทะเบียน VAT',c='#7c3aed',stamp=None):
  # ใบทะเบียน ภาษีมูลค่าเพิ่มในกรอบ ตราประทับวงกลม
  s=f'<g transform="translate(22 14) rotate(-14)"><circle r="11" fill="none" stroke="#dc2626" stroke-width="2"/><text y="3" font-size="6.5" font-weight="900" text-anchor="middle" fill="#dc2626">{stamp}</text></g>' if stamp else ''
  return (f'<g transform="translate({x} {y})"><ellipse cy="32" rx="34" ry="3" fill="#000" opacity=".1"/><rect x="-34" y="-28" width="68" height="56" rx="3" fill="#a16207"/><rect x="-29" y="-23" width="58" height="46" fill="#fffbeb"/>'
   f'<text y="-10" font-size="7" font-weight="900" text-anchor="middle" fill="{c}">{t}</text>'+''.join(f'<rect x="-20" y="{-2+i*7}" width="{40-(i%2)*12}" height="3" rx="1.5" fill="{c}" opacity=".3"/>' for i in range(3))+s+'</g>')

def CASHREG(x,y,c='#0f766e'):
  # เครื่องบันทึกการเก็บเงิน + สลิปใบกำกับอย่างย่อ
  return (f'<g transform="translate({x} {y})"><ellipse cy="22" rx="32" ry="3" fill="#000" opacity=".12"/><rect x="-28" y="-2" width="56" height="24" rx="4" fill="{c}"/><rect x="-22" y="-20" width="30" height="18" rx="2" fill="#1e293b"/><text x="-7" y="-8" font-size="7" font-weight="900" text-anchor="middle" fill="#4ade80">฿107</text>'
   ''.join(f'<rect x="{-22+(i%4)*8}" y="{3+(i//4)*7}" width="6" height="5" rx="1" fill="#ccfbf1"/>' for i in range(8))+
   '<g transform="translate(18 -14) rotate(8)"><rect x="-8" y="-16" width="16" height="30" fill="#fff" stroke="#94a3b8"/>'+''.join(f'<rect x="-5" y="{-12+i*5}" width="{10-(i%2)*4}" height="2" fill="#94a3b8"/>' for i in range(5))+'</g></g>')

def MOUSE(x,y,s=1,c='#e5e7eb'):
  # หนูเทาอ่อน หูกลมใหญ่ด้านในชมพู ตาวาว จมูกชมพู หนวด หาง
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="15" ry="3" fill="#000" opacity=".12"/><path d="M12 16q14 2 10 -10" stroke="#f9a8d4" stroke-width="2" fill="none"/>'
   f'<ellipse cx="0" cy="11" rx="13" ry="12" fill="{c}" stroke="#9ca3af"/>'
   f'<circle cx="-11" cy="-13" r="8" fill="{c}" stroke="#9ca3af"/><circle cx="11" cy="-13" r="8" fill="{c}" stroke="#9ca3af"/><circle cx="-11" cy="-13" r="4.6" fill="#fbcfe8"/><circle cx="11" cy="-13" r="4.6" fill="#fbcfe8"/>'
   f'<ellipse cx="0" cy="-3" rx="11" ry="10" fill="{c}" stroke="#9ca3af"/>'
   '<circle cx="-4.4" cy="-5" r="2.1" fill="#1c1917"/><circle cx="4.4" cy="-5" r="2.1" fill="#1c1917"/><circle cx="-3.8" cy="-5.7" r=".8" fill="#fff"/><circle cx="5" cy="-5.7" r=".8" fill="#fff"/>'
   '<circle cx="0" cy="1" r="1.8" fill="#f472b6"/><path d="M-3 1h-8M-3 3l-7 2M3 1h8M3 3l7 2" stroke="#9ca3af" stroke-width=".6"/>'
   '<ellipse cx="-7.5" cy="2" rx="2" ry="1.1" fill="#fb7185" opacity=".55"/><ellipse cx="7.5" cy="2" rx="2" ry="1.1" fill="#fb7185" opacity=".55"/></g>')

def CONTAINER(x,y,c='#2563eb',t='IMPORT'):
  # ตู้คอนเทนเนอร์ลอน + ปั้นจั่นเล็ก
  return (f'<g transform="translate({x} {y})"><ellipse cy="22" rx="44" ry="3" fill="#000" opacity=".1"/><rect x="-40" y="-14" width="80" height="34" rx="2" fill="{c}"/>'
   +''.join(f'<path d="M{-34+i*8} -10v26" stroke="#fff" stroke-width="1.4" opacity=".35"/>' for i in range(9))+
   f'<rect x="-18" y="-6" width="36" height="12" rx="2" fill="#fff"/><text y="3" font-size="7" font-weight="900" text-anchor="middle" fill="{c}">{t}</text>'
   '<path d="M30 -14v-26h-30M0 -40v8" stroke="#f59e0b" stroke-width="3" fill="none"/></g>')

def PRICETAG(x,y,t='฿107',sub='รวม VAT',c='#e11d48'):
  # ป้ายราคาแขวน มีเชือก ตัวเลขใหญ่
  return (f'<g transform="translate({x} {y}) rotate(-8)"><path d="M-30 -14h46l14 14-14 14h-46z" fill="#fff" stroke="{c}" stroke-width="2"/><circle cx="22" cy="0" r="3" fill="none" stroke="{c}"/><path d="M25 0q14 -10 18 -24" stroke="#a16207" stroke-width="1.4" fill="none"/>'
   f'<text x="-8" y="2" font-size="11" font-weight="900" text-anchor="middle" fill="{c}">{t}</text><text x="-8" y="11" font-size="6.5" font-weight="800" text-anchor="middle" fill="#64748b">{sub}</text></g>')

def LIONCUB(x,y,s=1,c='#fbbf24'):
  # ลูกสิงโตแผงขนส้มฟู หน้าเหลือง ตาวาว จมูกชมพู แก้มชมพู
  mane=''.join(f'<circle cx="{13*__import__("math").cos(a*0.5236):.1f}" cy="{-5+13*__import__("math").sin(a*0.5236):.1f}" r="6" fill="#f97316"/>' for a in range(12))
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="16" ry="3" fill="#000" opacity=".12"/><ellipse cx="0" cy="12" rx="12" ry="11" fill="{c}" stroke="#b45309"/>'
   +mane+f'<circle cx="0" cy="-5" r="11" fill="{c}" stroke="#b45309"/><circle cx="-8" cy="-14" r="3" fill="{c}" stroke="#b45309"/><circle cx="8" cy="-14" r="3" fill="{c}" stroke="#b45309"/>'
   '<circle cx="-4.2" cy="-7" r="2" fill="#1c1917"/><circle cx="4.2" cy="-7" r="2" fill="#1c1917"/><circle cx="-3.6" cy="-7.7" r=".8" fill="#fff"/><circle cx="4.8" cy="-7.7" r=".8" fill="#fff"/>'
   '<ellipse cx="0" cy="-1" rx="4.5" ry="3.4" fill="#fef3c7"/><path d="M-1.6 -2.4h3.2l-1.6 1.8z" fill="#f472b6"/><path d="M-2.4 0.6q2.4 1.8 4.8 0" stroke="#92400e" stroke-width=".8" fill="none"/>'
   '<ellipse cx="-7.5" cy="-1" rx="2" ry="1.1" fill="#fb7185" opacity=".55"/><ellipse cx="7.5" cy="-1" rx="2" ry="1.1" fill="#fb7185" opacity=".55"/></g>')

def STAMPSHEET(x,y,c='#16a34a',v='1',crossed=True):
  # แสตมป์อากรขอบหยัก 2 ดวง ขีดฆ่าด้วยวันที่
  def one(dx):
    teeth=''.join(f'<circle cx="{dx-11+i*4.4}" cy="-15" r="1.3" fill="#f8fafc"/><circle cx="{dx-11+i*4.4}" cy="15" r="1.3" fill="#f8fafc"/>' for i in range(6))
    return f'<rect x="{dx-12}" y="-15" width="24" height="30" fill="{c}"/><rect x="{dx-9}" y="-12" width="18" height="24" fill="none" stroke="#fff" stroke-width="1"/><text x="{dx}" y="5" font-size="11" font-weight="900" text-anchor="middle" fill="#fff">{v}</text>'+teeth
  x_='<path d="M-30 -10l60 18M-30 4l60 -12" stroke="#1e3a8a" stroke-width="1.8"/><text x="0" y="28" font-size="6.5" font-weight="800" text-anchor="middle" fill="#1e3a8a">ขีดฆ่า 29/11</text>' if crossed else ''
  return f'<g transform="translate({x} {y}) rotate(-4)"><rect x="-30" y="-20" width="60" height="40" rx="2" fill="#f8fafc" stroke="#cbd5e1"/>'+one(-14)+one(14)+x_+'</g>'

def RECEIPTBOOK(x,y,c='#0891b2'):
  # เล่มใบรับมีต้นขั้ว เลขเล่ม/เลขที่ รอยปรุ
  return (f'<g transform="translate({x} {y})"><ellipse cy="28" rx="40" ry="3" fill="#000" opacity=".1"/><rect x="-40" y="-26" width="80" height="52" rx="3" fill="{c}"/>'
   '<rect x="-36" y="-22" width="22" height="44" fill="#ecfeff"/><path d="M-14 -22v44" stroke="#64748b" stroke-dasharray="2 2"/><rect x="-14" y="-22" width="50" height="44" fill="#fff"/>'
   f'<text x="-25" y="-12" font-size="6.5" font-weight="900" text-anchor="middle" fill="{c}">ต้นขั้ว</text><text x="11" y="-12" font-size="7" font-weight="900" text-anchor="middle" fill="{c}">ใบรับ</text>'
   +''.join(f'<rect x="-8" y="{-4+i*7}" width="{38-(i%2)*10}" height="3" rx="1.5" fill="#bae6fd"/><rect x="-32" y="{-4+i*7}" width="14" height="3" rx="1.5" fill="#bae6fd"/>' for i in range(4))+'</g>')

def ZEBRA(x,y,s=1):
  # ม้าลายตัวน้อย ลายดำบนพื้นขาว แผงคอตั้ง ตาวาว แก้มชมพู จมูกเทา
  st=''.join(f'<path d="M{-12+i*6} -2q2 8 0 18" stroke="#1f2937" stroke-width="2.2" fill="none"/>' for i in range(5))
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="16" ry="3" fill="#000" opacity=".12"/><ellipse cx="0" cy="10" rx="14" ry="12" fill="#fafafa" stroke="#6b7280"/>'+st+
   '<path d="M-6 -22q6 -8 12 0" stroke="#1f2937" stroke-width="4" fill="none"/><ellipse cx="0" cy="-6" rx="10" ry="12" fill="#fafafa" stroke="#6b7280"/>'
   '<path d="M-8 -12q4 2 0 5M8 -12q-4 2 0 5" stroke="#1f2937" stroke-width="2" fill="none"/><path d="M-9 -16l-3 -6 5 3M9 -16l3 -6 -5 3" fill="#fafafa" stroke="#6b7280"/>'
   '<circle cx="-4" cy="-8" r="2" fill="#1c1917"/><circle cx="4" cy="-8" r="2" fill="#1c1917"/><circle cx="-3.4" cy="-8.7" r=".8" fill="#fff"/><circle cx="4.6" cy="-8.7" r=".8" fill="#fff"/>'
   '<ellipse cx="0" cy="1" rx="6" ry="4" fill="#9ca3af"/><circle cx="-2" cy="1" r=".9" fill="#374151"/><circle cx="2" cy="1" r=".9" fill="#374151"/>'
   '<ellipse cx="-7.5" cy="-3" rx="2" ry="1.1" fill="#fb7185" opacity=".55"/><ellipse cx="7.5" cy="-3" rx="2" ry="1.1" fill="#fb7185" opacity=".55"/></g>')

def TAXCERT(x,y,c='#0f766e',t='หนังสือรับรอง',sub='หัก ณ ที่จ่าย',pct=None):
  # หนังสือรับรองการหักภาษี 2 ฉบับซ้อน + ป้ายเปอร์เซ็นต์
  p=f'<g transform="translate(28 -26)"><circle r="12" fill="#fff" stroke="{c}" stroke-width="2.4"/><text y="4" font-size="9" font-weight="900" text-anchor="middle" fill="{c}">{pct}</text></g>' if pct else ''
  return (f'<g transform="translate({x} {y})"><ellipse cy="34" rx="36" ry="3" fill="#000" opacity=".1"/><rect x="-28" y="-30" width="56" height="64" rx="2" fill="#f1f5f9" stroke="#94a3b8" transform="rotate(6)"/>'
   f'<rect x="-30" y="-32" width="56" height="64" rx="2" fill="#fff" stroke="{c}" stroke-width="2"/><rect x="-30" y="-32" width="56" height="13" rx="2" fill="{c}"/><text x="-2" y="-23" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fff">{t}</text>'
   f'<text x="-2" y="-8" font-size="6.5" font-weight="800" text-anchor="middle" fill="{c}">{sub}</text>'+''.join(f'<rect x="-22" y="{0+i*8}" width="{40-(i%2)*12}" height="3" rx="1.5" fill="{c}" opacity=".3"/>' for i in range(3))+p+'</g>')

def PUPPY(x,y,s=1,c='#f5d0a9'):
  # ลูกหมาหูตก ขนครีม ปื้นน้ำตาลรอบตาข้างหนึ่ง ตาวาว จมูกดำ ลิ้นชมพู
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="22" rx="16" ry="3" fill="#000" opacity=".12"/><path d="M12 12q12 -4 10 -14" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round"/>'
   f'<ellipse cx="0" cy="11" rx="13" ry="11" fill="{c}" stroke="#a16207"/><circle cx="0" cy="-5" r="12" fill="{c}" stroke="#a16207"/>'
   '<ellipse cx="-12" cy="-4" rx="4.5" ry="8" fill="#a16207" transform="rotate(18 -12 -4)"/><ellipse cx="12" cy="-4" rx="4.5" ry="8" fill="#a16207" transform="rotate(-18 12 -4)"/>'
   '<ellipse cx="4.5" cy="-7" rx="4" ry="3.6" fill="#d6a76a"/>'
   '<circle cx="-4.5" cy="-7" r="2.1" fill="#1c1917"/><circle cx="4.5" cy="-7" r="2.1" fill="#1c1917"/><circle cx="-3.9" cy="-7.7" r=".8" fill="#fff"/><circle cx="5.1" cy="-7.7" r=".8" fill="#fff"/>'
   '<ellipse cx="0" cy="-1" rx="2.4" ry="1.8" fill="#1c1917"/><path d="M-3 1.6q3 2.4 6 0" stroke="#78350f" stroke-width=".9" fill="none"/><ellipse cx="0" cy="4" rx="1.6" ry="2.2" fill="#fb7185"/>'
   '<ellipse cx="-8" cy="-1" rx="2" ry="1.1" fill="#fb7185" opacity=".5"/><ellipse cx="8" cy="-1" rx="2" ry="1.1" fill="#fb7185" opacity=".5"/></g>')

def SUMMONS(x,y,c='#b91c1c',t='หมายเรียก',sub='ล่วงหน้า 7 วัน'):
  # ซองหมายเรียกราชการ ตราครุฑวงกลม ประทับด่วน
  return (f'<g transform="translate({x} {y}) rotate(-4)"><ellipse cy="30" rx="38" ry="3" fill="#000" opacity=".1"/><rect x="-38" y="-24" width="76" height="50" rx="3" fill="#fefce8" stroke="#a16207" stroke-width="2"/>'
   '<path d="M-38 -24l38 26 38 -26" stroke="#a16207" stroke-width="1.6" fill="none"/><circle cx="0" cy="-6" r="7" fill="#fde68a" stroke="#a16207"/><path d="M-3 -8l3 -3 3 3M0 -11v8" stroke="#a16207" stroke-width="1.4" fill="none"/>'
   f'<rect x="-30" y="8" width="60" height="13" rx="2" fill="{c}"/><text y="17.5" font-size="7.5" font-weight="900" text-anchor="middle" fill="#fff">{t}</text>'
   f'<text x="22" y="-14" font-size="6.5" font-weight="800" text-anchor="middle" fill="{c}">{sub}</text></g>')

def MEERKAT(x,y,s=1,c='#d6b48a'):
  # เมียร์แคทยืนตัวตรง ปื้นดำรอบตา ตาวาว จมูกดำ แก้มชมพู มือพับหน้าอก
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="24" rx="12" ry="3" fill="#000" opacity=".12"/>'
   f'<ellipse cx="0" cy="10" rx="9" ry="15" fill="{c}" stroke="#92400e"/><ellipse cx="0" cy="12" rx="5" ry="10" fill="#fef3c7"/>'
   '<path d="M-6 4q6 4 12 0" stroke="#92400e" stroke-width="2.4" fill="none"/>'
   f'<ellipse cx="0" cy="-12" rx="8" ry="9" fill="{c}" stroke="#92400e"/><circle cx="-7" cy="-16" r="2.4" fill="#78350f"/><circle cx="7" cy="-16" r="2.4" fill="#78350f"/>'
   '<ellipse cx="-3.4" cy="-13" rx="2.6" ry="2.8" fill="#3f2a1d"/><ellipse cx="3.4" cy="-13" rx="2.6" ry="2.8" fill="#3f2a1d"/>'
   '<circle cx="-3.4" cy="-13" r="1.5" fill="#1c1917"/><circle cx="3.4" cy="-13" r="1.5" fill="#1c1917"/><circle cx="-2.9" cy="-13.6" r=".6" fill="#fff"/><circle cx="3.9" cy="-13.6" r=".6" fill="#fff"/>'
   '<ellipse cx="0" cy="-7" rx="1.6" ry="1.2" fill="#1c1917"/><ellipse cx="-5.5" cy="-8" rx="1.6" ry="1" fill="#fb7185" opacity=".55"/><ellipse cx="5.5" cy="-8" rx="1.6" ry="1" fill="#fb7185" opacity=".55"/></g>')

def BANKLOCK(x,y,c='#1d4ed8'):
  # สมุดบัญชีธนาคาร + โซ่และแม่กุญแจ (อายัด)
  return (f'<g transform="translate({x} {y})"><ellipse cy="28" rx="34" ry="3" fill="#000" opacity=".1"/><rect x="-30" y="-24" width="60" height="44" rx="3" fill="{c}"/><rect x="-24" y="-18" width="48" height="10" rx="2" fill="#fff" opacity=".9"/>'
   f'<text y="-10.5" font-size="6.5" font-weight="900" text-anchor="middle" fill="{c}">บัญชีร้าน</text>'
   '<path d="M-34 4q34 -12 68 0" stroke="#64748b" stroke-width="3" stroke-dasharray="5 2" fill="none"/>'
   '<g transform="translate(0 8)"><rect x="-9" y="-2" width="18" height="15" rx="3" fill="#f59e0b" stroke="#92400e"/><path d="M-5 -2v-5a5 5 0 0 1 10 0v5" fill="none" stroke="#92400e" stroke-width="2.4"/><circle cy="5" r="2" fill="#78350f"/></g></g>')

def PARROT(x,y,s=1):
  # นกแก้วเขียวหัวแดง จะงอยปากเหลืองงุ้ม ตาวาววงขาว แก้มชมพู ปีกฟ้า
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="24" rx="12" ry="3" fill="#000" opacity=".12"/><path d="M-4 18l-4 10M4 18l4 10" stroke="#f59e0b" stroke-width="2"/>'
   '<path d="M2 18q4 14 10 18l-4 -16z" fill="#2563eb"/><ellipse cx="0" cy="6" rx="11" ry="14" fill="#22c55e" stroke="#15803d"/><path d="M-10 0q-6 10 2 18" fill="#3b82f6" stroke="#1d4ed8"/>'
   '<circle cx="0" cy="-12" r="10" fill="#ef4444" stroke="#b91c1c"/><circle cx="-3" cy="-13" r="3.6" fill="#fff"/><circle cx="-3" cy="-13" r="2" fill="#1c1917"/><circle cx="-2.4" cy="-13.7" r=".7" fill="#fff"/>'
   '<path d="M5 -14q8 0 7 7q-3 -2 -7 -2z" fill="#facc15" stroke="#a16207"/><ellipse cx="-6" cy="-7" rx="2" ry="1.1" fill="#fbcfe8" opacity=".8"/></g>')

def BALSHEET(x,y,c='#0f766e',t='งบดุล'):
  # งบดุลสองฝั่ง สินทรัพย์ = หนี้สิน+ทุน พร้อมตราผู้สอบ
  return (f'<g transform="translate({x} {y})"><ellipse cy="34" rx="40" ry="3" fill="#000" opacity=".1"/><rect x="-40" y="-30" width="80" height="62" rx="3" fill="#fff" stroke="{c}" stroke-width="2"/>'
   f'<rect x="-40" y="-30" width="80" height="12" rx="3" fill="{c}"/><text y="-21" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">{t}</text><path d="M0 -16v42" stroke="{c}" stroke-dasharray="2 2"/>'
   +''.join(f'<rect x="-34" y="{-12+i*8}" width="{28-(i%2)*6}" height="3" rx="1.5" fill="{c}" opacity=".35"/><rect x="6" y="{-12+i*8}" width="{28-(i%3)*6}" height="3" rx="1.5" fill="{c}" opacity=".35"/>' for i in range(4))+
   '<g transform="translate(26 22) rotate(-12)"><circle r="8" fill="none" stroke="#dc2626" stroke-width="1.6"/><text y="2.5" font-size="6.5" font-weight="900" text-anchor="middle" fill="#dc2626">รับรอง</text></g></g>')

def GROUPCHART(x,y,a='ผลิต',b='หน้าร้าน',c='#7c3aed'):
  # สองบริษัทเชื่อมด้วยลูกศรราคา + ป้าย "เครือเดียวกัน"
  return (f'<g transform="translate({x} {y})"><rect x="-48" y="-16" width="36" height="30" rx="4" fill="#ede9fe" stroke="{c}" stroke-width="2"/><text x="-30" y="3" font-size="7" font-weight="900" text-anchor="middle" fill="{c}">{a}</text>'
   f'<rect x="12" y="-16" width="36" height="30" rx="4" fill="#ede9fe" stroke="{c}" stroke-width="2"/><text x="30" y="3" font-size="7" font-weight="900" text-anchor="middle" fill="{c}">{b}</text>'
   f'<path d="M-10 -2h20l-5 -4M10 -2l-5 4" stroke="{c}" stroke-width="2.4" fill="none"/><text y="-8" font-size="6.5" font-weight="900" text-anchor="middle" fill="#dc2626">฿½</text>'
   f'<path d="M-30 14v10h60v-10" stroke="{c}" stroke-width="1.6" fill="none" stroke-dasharray="3 2"/><text y="32" font-size="6.5" font-weight="800" text-anchor="middle" fill="{c}">เครือเดียวกัน</text></g>')

def FAWN(x,y,s=1):
  # ลูกกวางจุดขาว หูยาว ตาโตวาว แก้มชมพู จมูกดำ
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="26" rx="16" ry="3" fill="#000" opacity=".12"/><path d="M-8 14v12M-2 14v12M6 14v12M11 12v14" stroke="#92400e" stroke-width="3" stroke-linecap="round"/>'
   '<ellipse cx="2" cy="8" rx="15" ry="10" fill="#d97706" stroke="#92400e"/><circle cx="-2" cy="4" r="1.6" fill="#fff"/><circle cx="5" cy="8" r="1.4" fill="#fff"/><circle cx="9" cy="3" r="1.4" fill="#fff"/>'
   '<path d="M-14 -16q-10 -6 -12 2q6 2 10 0z" fill="#d97706" stroke="#92400e"/><path d="M-2 -16q10 -6 12 2q-6 2 -10 0z" fill="#d97706" stroke="#92400e"/><path d="M-12 -14q-6 -2 -8 1" stroke="#fbcfe8" stroke-width="2"/>'
   '<ellipse cx="-8" cy="-8" rx="10" ry="11" fill="#f59e0b" stroke="#92400e"/><ellipse cx="-8" cy="-3" rx="6" ry="5" fill="#fef3c7"/><circle cx="-12" cy="-10" r="3" fill="#1c1917"/><circle cx="-4" cy="-10" r="3" fill="#1c1917"/>'
   '<circle cx="-11" cy="-11" r="1" fill="#fff"/><circle cx="-3" cy="-11" r="1" fill="#fff"/><ellipse cx="-8" cy="-4" rx="2" ry="1.4" fill="#1c1917"/><path d="M-10 -1q2 2 4 0" stroke="#78350f" fill="none"/><ellipse cx="-15" cy="-5" rx="2" ry="1.2" fill="#f9a8d4" opacity=".8"/><ellipse cx="-1" cy="-5" rx="2" ry="1.2" fill="#f9a8d4" opacity=".8"/></g>')

def FXBOARD(x,y,c='#0f766e'):
  # ป้ายเรตแลกเงิน 3 สกุล ตัวเลขดิจิทัล
  rows=[('USD','35.20'),('EUR','38.10'),('JPY','0.23')]
  return (f'<g transform="translate({x} {y})"><rect x="-38" y="-30" width="76" height="58" rx="4" fill="#0f172a" stroke="{c}" stroke-width="2.4"/><text y="-19" font-size="7" font-weight="900" text-anchor="middle" fill="#5eead4">เรตวันนี้</text>'
   +''.join(f'<text x="-30" y="{-6+i*12}" font-size="7" font-weight="900" fill="#fde68a">{a}</text><text x="30" y="{-6+i*12}" font-size="7" font-weight="900" text-anchor="end" fill="#4ade80">{b}</text>' for i,(a,b) in enumerate(rows))+'</g>')

def COOPBOOK(x,y,c='#16a34a'):
  # สมุดสมาชิกสหกรณ์ + ป้ายยกเว้น
  return (f'<g transform="translate({x} {y})"><ellipse cy="30" rx="34" ry="3" fill="#000" opacity=".1"/><rect x="-28" y="-28" width="56" height="54" rx="4" fill="{c}"/><rect x="-22" y="-22" width="44" height="14" rx="2" fill="#fff"/><text y="-12" font-size="7" font-weight="900" text-anchor="middle" fill="{c}">สมาชิกสหกรณ์</text>'
   '<circle cy="8" r="9" fill="#fff"/><path d="M-7 12q7 -12 14 0" fill="#bbf7d0"/><circle cy="4" r="3.5" fill="#86efac"/><g transform="translate(22 20) rotate(-12)"><rect x="-16" y="-6" width="32" height="12" rx="3" fill="#fde047" stroke="#a16207"/><text y="3" font-size="6.5" font-weight="900" text-anchor="middle" fill="#713f12">ยกเว้น</text></g></g>')

def GIRAFFE(x,y,s=1):
  # ยีราฟน้อย คอยาว ลายจุดน้ำตาล เขาสั้นปลายกลม ตาโตขนตายาว แก้มชมพู
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="2" cy="30" rx="16" ry="3" fill="#000" opacity=".12"/><path d="M-6 16v14M0 16v14M8 16v14M13 14v16" stroke="#d97706" stroke-width="3.4" stroke-linecap="round"/>'
   '<ellipse cx="4" cy="12" rx="14" ry="8" fill="#fcd34d" stroke="#b45309"/><path d="M-6 8q-4 -16 -2 -30" stroke="#fcd34d" stroke-width="9" stroke-linecap="round"/><path d="M-6 8q-4 -16 -2 -30" stroke="#b45309" stroke-width="10.4" stroke-linecap="round" opacity=".25"/>'
   '<circle cx="2" cy="10" r="2.4" fill="#b45309"/><circle cx="10" cy="14" r="2" fill="#b45309"/><circle cx="-7" cy="-6" r="1.8" fill="#b45309"/><circle cx="-6" cy="-16" r="1.6" fill="#b45309"/>'
   '<path d="M-12 -34v-6M-4 -34v-6" stroke="#b45309" stroke-width="2"/><circle cx="-12" cy="-41" r="2" fill="#92400e"/><circle cx="-4" cy="-41" r="2" fill="#92400e"/>'
   '<ellipse cx="-8" cy="-28" rx="9" ry="8" fill="#fcd34d" stroke="#b45309"/><ellipse cx="-11" cy="-23" rx="5" ry="3.6" fill="#fde68a"/><circle cx="-12" cy="-30" r="2.4" fill="#1c1917"/><circle cx="-4" cy="-30" r="2.4" fill="#1c1917"/>'
   '<circle cx="-11.4" cy="-30.8" r=".8" fill="#fff"/><circle cx="-3.4" cy="-30.8" r=".8" fill="#fff"/><path d="M-15 -33l-2 -2M-1 -33l2 -2" stroke="#1c1917"/><ellipse cx="-16" cy="-25" rx="1.8" ry="1.1" fill="#f9a8d4" opacity=".8"/><ellipse cx="0" cy="-25" rx="1.8" ry="1.1" fill="#f9a8d4" opacity=".8"/></g>')

def UNIONFLAG(x,y,t='สหภาพแรงงาน',c='#dc2626'):
  # ธงสหภาพบนเสา + มือจับกัน
  return (f'<g transform="translate({x} {y})"><path d="M-30 34v-66" stroke="#78350f" stroke-width="3"/><path d="M-29 -32h60q-6 10 0 20h-60z" fill="{c}"/><text x="1" y="-19" font-size="7" font-weight="900" text-anchor="middle" fill="#fff">{t}</text>'
   '<g transform="translate(6 14)"><path d="M-16 0q8 -8 16 0q8 -8 16 0" stroke="#e8b896" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-16 0q8 -8 16 0q8 -8 16 0" stroke="#a16207" stroke-width="1" fill="none"/></g></g>')

def SEALPUP(x,y,s=1):
  # ลูกแมวน้ำขาวนวล ตาดำโตวาว หนวด จมูกชมพู ครีบเล็ก
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="18" rx="20" ry="3" fill="#000" opacity=".12"/><path d="M14 12q10 -2 14 4q-8 4 -14 0z" fill="#e2e8f0" stroke="#94a3b8"/>'
   '<ellipse cx="0" cy="6" rx="18" ry="12" fill="#f8fafc" stroke="#94a3b8"/><path d="M-10 14q-6 4 -2 6q4 -1 6 -4z" fill="#e2e8f0" stroke="#94a3b8"/>'
   '<circle cx="-6" cy="-6" r="12" fill="#f8fafc" stroke="#94a3b8"/><circle cx="-11" cy="-8" r="3.4" fill="#1c1917"/><circle cx="-1" cy="-8" r="3.4" fill="#1c1917"/><circle cx="-12" cy="-9.4" r="1.2" fill="#fff"/><circle cx="-2" cy="-9.4" r="1.2" fill="#fff"/>'
   '<ellipse cx="-6" cy="-2" rx="2.2" ry="1.4" fill="#f472b6"/><path d="M-8 1q2 2 4 0" stroke="#64748b" fill="none"/><path d="M-12 -1h-8M-12 1l-7 3M0 -1h8M0 1l7 3" stroke="#94a3b8" stroke-width=".7"/>'
   '<ellipse cx="-15" cy="-3" rx="2" ry="1.2" fill="#fbcfe8" opacity=".9"/><ellipse cx="3" cy="-3" rx="2" ry="1.2" fill="#fbcfe8" opacity=".9"/></g>')

def KIDS(x,y,n=3,c='#db2777'):
  # เด็กเล็กเรียงตามความสูง พร้อมป้ายอายุ ≤15
  return (f'<g transform="translate({x} {y})">'+''.join(f'<g transform="translate({-24+i*18} 0)"><rect x="-6" y="{-6-i*3}" width="12" height="{18+i*3}" rx="5" fill="{["#fda4af","#93c5fd","#fde68a","#c4b5fd"][i%4]}"/><circle cy="{-12-i*3}" r="6" fill="#e8b896"/><circle cx="-2" cy="{-13-i*3}" r=".9" fill="#1c1917"/><circle cx="2" cy="{-13-i*3}" r=".9" fill="#1c1917"/></g>' for i in range(n))+
   f'<g transform="translate(0 22)"><rect x="-26" y="-6" width="52" height="12" rx="6" fill="#fff" stroke="{c}"/><text y="3" font-size="6.5" font-weight="900" text-anchor="middle" fill="{c}">ไม่เกิน 15 ปี</text></g></g>')

def CRAB(x,y,s=1):
  # ปูน้อยสีส้มแดง ตาก้านยาววาว ก้ามชูทักทาย แก้มชมพู
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="16" rx="18" ry="3" fill="#000" opacity=".12"/>'
   +''.join(f'<path d="M{sx*12} {6+i*3}l{sx*8} {4+i}" stroke="#c2410c" stroke-width="2.2" stroke-linecap="round"/>' for sx in (-1,1) for i in range(3))+
   '<ellipse cy="4" rx="16" ry="11" fill="#f97316" stroke="#c2410c"/><path d="M-16 -2q-10 -6 -8 -16" stroke="#c2410c" stroke-width="3" fill="none"/><path d="M16 -2q10 -6 8 -16" stroke="#c2410c" stroke-width="3" fill="none"/>'
   '<path d="M-24 -18q-6 -2 -4 -8q4 2 6 0q2 6 -2 8z" fill="#fb923c" stroke="#c2410c"/><path d="M24 -18q6 -2 4 -8q-4 2 -6 0q-2 6 2 8z" fill="#fb923c" stroke="#c2410c"/>'
   '<path d="M-5 -6v-8M5 -6v-8" stroke="#c2410c" stroke-width="2"/><circle cx="-5" cy="-16" r="3.4" fill="#fff" stroke="#c2410c"/><circle cx="5" cy="-16" r="3.4" fill="#fff" stroke="#c2410c"/><circle cx="-5" cy="-16" r="1.8" fill="#1c1917"/><circle cx="5" cy="-16" r="1.8" fill="#1c1917"/><circle cx="-4.4" cy="-16.8" r=".6" fill="#fff"/><circle cx="5.6" cy="-16.8" r=".6" fill="#fff"/>'
   '<path d="M-4 6q4 4 8 0" stroke="#7c2d12" stroke-width="1.4" fill="none"/><ellipse cx="-9" cy="3" rx="2.4" ry="1.4" fill="#fda4af"/><ellipse cx="9" cy="3" rx="2.4" ry="1.4" fill="#fda4af"/></g>')

def BOTTLES(x,y,cols=('#22c55e','#f97316','#ef4444'),c='#334155'):
  # ขวดซอสสามขวด ฉลากเล็ก
  return (f'<g transform="translate({x} {y})">'+''.join(f'<g transform="translate({-24+i*24} 0)"><rect x="-4" y="-34" width="8" height="8" rx="1" fill="#e5e7eb" stroke="{c}"/><path d="M-9 -26h18v34a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3z" fill="{col}" stroke="{c}"/><rect x="-7" y="-14" width="14" height="10" rx="1" fill="#fff"/></g>' for i,col in enumerate(cols))+'</g>')

def MONKEY(x,y,s=1):
  # ลิงน้อยหน้าหัวใจสีครีม หูกลม ตาโตวาว แก้มชมพู หางม้วน
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="24" rx="15" ry="3" fill="#000" opacity=".12"/><path d="M12 16q16 0 12 -14q-4 -6 -8 0" stroke="#92400e" stroke-width="3" fill="none"/>'
   '<ellipse cy="12" rx="12" ry="11" fill="#b45309"/><ellipse cy="14" rx="7" ry="7" fill="#fde68a"/><path d="M-7 22v4M7 22v4" stroke="#92400e" stroke-width="4" stroke-linecap="round"/>'
   '<circle cx="-14" cy="-8" r="6" fill="#b45309"/><circle cx="14" cy="-8" r="6" fill="#b45309"/><circle cx="-14" cy="-8" r="3.4" fill="#fecaca"/><circle cx="14" cy="-8" r="3.4" fill="#fecaca"/>'
   '<circle cy="-8" r="13" fill="#b45309"/><path d="M0 -12q-10 -8 -10 2q0 10 10 12q10 -2 10 -12q0 -10 -10 -2z" fill="#fde68a"/>'
   '<circle cx="-4.4" cy="-8" r="2.6" fill="#1c1917"/><circle cx="4.4" cy="-8" r="2.6" fill="#1c1917"/><circle cx="-3.8" cy="-8.8" r=".9" fill="#fff"/><circle cx="5" cy="-8.8" r=".9" fill="#fff"/>'
   '<path d="M-3 -1q3 3 6 0" stroke="#78350f" stroke-width="1.2" fill="none"/><ellipse cx="-8" cy="-3" rx="2" ry="1.2" fill="#f9a8d4"/><ellipse cx="8" cy="-3" rx="2" ry="1.2" fill="#f9a8d4"/></g>')

def CONDOTOWER(x,y,c='#0369a1',shop='#f59e0b'):
  # ตึกคอนโด ชั้นล่างเป็นโซนการค้า สีต่าง
  return (f'<g transform="translate({x} {y})"><rect x="-26" y="-56" width="52" height="80" fill="#e2e8f0" stroke="{c}" stroke-width="2"/>'
   +''.join(f'<rect x="{-20+(i%4)*11}" y="{-50+(i//4)*12}" width="7" height="8" fill="#bfdbfe"/>' for i in range(20))+
   f'<rect x="-26" y="8" width="52" height="16" fill="{shop}"/><text y="19" font-size="6.5" font-weight="900" text-anchor="middle" fill="#fff">โซนการค้า</text></g>')

def HAMSTER(x,y,s=1):
  # แฮมสเตอร์กลมป๊อก สีส้มขาว แก้มป่องชมพู ตาเม็ดวาว มือเล็กถือเมล็ด
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="18" rx="16" ry="3" fill="#000" opacity=".12"/><ellipse cy="4" rx="16" ry="15" fill="#fdba74" stroke="#c2410c"/>'
   '<ellipse cy="9" rx="11" ry="10" fill="#fff7ed"/><circle cx="-11" cy="-9" r="5" fill="#fdba74" stroke="#c2410c"/><circle cx="11" cy="-9" r="5" fill="#fdba74" stroke="#c2410c"/><circle cx="-11" cy="-9" r="2.6" fill="#fecaca"/><circle cx="11" cy="-9" r="2.6" fill="#fecaca"/>'
   '<circle cx="-5" cy="-1" r="2.6" fill="#1c1917"/><circle cx="5" cy="-1" r="2.6" fill="#1c1917"/><circle cx="-4.4" cy="-1.8" r=".9" fill="#fff"/><circle cx="5.6" cy="-1.8" r=".9" fill="#fff"/>'
   '<ellipse cy="3" rx="1.6" ry="1.1" fill="#f472b6"/><path d="M-2 5q2 2 4 0" stroke="#7c2d12" fill="none"/><ellipse cx="-9" cy="4" rx="3.4" ry="2.4" fill="#fbcfe8"/><ellipse cx="9" cy="4" rx="3.4" ry="2.4" fill="#fbcfe8"/>'
   '<ellipse cx="0" cy="12" rx="3" ry="4" fill="#a16207"/><ellipse cx="-3.4" cy="11" rx="2" ry="1.6" fill="#fdba74"/><ellipse cx="3.4" cy="11" rx="2" ry="1.6" fill="#fdba74"/></g>')

def POLARBEAR(x,y,s=1):
  # หมีขาวน้อย ขนฟู หูกลม จมูกดำมัน ตาวาว แก้มชมพู ผ้าพันคอฟ้า
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="22" rx="17" ry="3" fill="#000" opacity=".12"/><ellipse cy="8" rx="15" ry="13" fill="#f8fafc" stroke="#94a3b8"/>'
   '<path d="M-9 18v4M9 18v4" stroke="#cbd5e1" stroke-width="6" stroke-linecap="round"/><path d="M-12 -2q12 6 24 0v5q-12 6 -24 0z" fill="#38bdf8"/>'
   '<circle cx="-10" cy="-18" r="5" fill="#f8fafc" stroke="#94a3b8"/><circle cx="10" cy="-18" r="5" fill="#f8fafc" stroke="#94a3b8"/><circle cx="-10" cy="-18" r="2.4" fill="#e2e8f0"/><circle cx="10" cy="-18" r="2.4" fill="#e2e8f0"/>'
   '<circle cy="-9" r="12" fill="#f8fafc" stroke="#94a3b8"/><ellipse cy="-4" rx="6" ry="4.4" fill="#fff"/><circle cx="-4.6" cy="-11" r="2.4" fill="#1c1917"/><circle cx="4.6" cy="-11" r="2.4" fill="#1c1917"/><circle cx="-4" cy="-11.8" r=".8" fill="#fff"/><circle cx="5.2" cy="-11.8" r=".8" fill="#fff"/>'
   '<ellipse cy="-6" rx="2.6" ry="1.8" fill="#1c1917"/><path d="M-2 -2q2 2 4 0" stroke="#475569" fill="none"/><ellipse cx="-8" cy="-5" rx="2.2" ry="1.3" fill="#fbcfe8"/><ellipse cx="8" cy="-5" rx="2.2" ry="1.3" fill="#fbcfe8"/></g>')

def TIGERCUB(x,y,s=1):
  # ลูกเสือส้มลายดำ ตาโตวาว แก้มขาวฟู จมูกชมพู หูมีขนขาว
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="22" rx="16" ry="3" fill="#000" opacity=".12"/><ellipse cy="10" rx="13" ry="11" fill="#fb923c" stroke="#c2410c"/>'
   '<path d="M-6 2l3 6M0 1v7M6 2l-3 6" stroke="#1c1917" stroke-width="1.6"/><path d="M-8 20v3M8 20v3" stroke="#fb923c" stroke-width="6" stroke-linecap="round"/><path d="M12 14q12 -2 10 -12" stroke="#fb923c" stroke-width="4" fill="none"/>'
   '<circle cx="-10" cy="-18" r="5" fill="#fb923c" stroke="#c2410c"/><circle cx="10" cy="-18" r="5" fill="#fb923c" stroke="#c2410c"/><circle cx="-10" cy="-18" r="2.4" fill="#fff"/><circle cx="10" cy="-18" r="2.4" fill="#fff"/>'
   '<circle cy="-8" r="12" fill="#fb923c" stroke="#c2410c"/><path d="M-3 -19l1 4M3 -19l-1 4M0 -20v4M-11 -10h4M11 -10h-4M-11 -6h3M11 -6h-3" stroke="#1c1917" stroke-width="1.6"/>'
   '<ellipse cx="-5" cy="-2" rx="5" ry="4" fill="#fff"/><ellipse cx="5" cy="-2" rx="5" ry="4" fill="#fff"/><circle cx="-4.6" cy="-9" r="2.6" fill="#1c1917"/><circle cx="4.6" cy="-9" r="2.6" fill="#1c1917"/><circle cx="-4" cy="-9.8" r=".9" fill="#fff"/><circle cx="5.2" cy="-9.8" r=".9" fill="#fff"/>'
   '<path d="M-2 -4h4l-2 2.4z" fill="#f472b6"/><path d="M-2 0q2 2 4 0" stroke="#7c2d12" fill="none"/><ellipse cx="-9" cy="-3" rx="1.8" ry="1.1" fill="#fbcfe8"/><ellipse cx="9" cy="-3" rx="1.8" ry="1.1" fill="#fbcfe8"/></g>')

def BADGER(x,y,s=1):
  # แบดเจอร์น้อย หน้าแถบขาวดำ ตาวาว แก้มชมพู ตัวเทานุ่ม
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="20" rx="18" ry="3" fill="#000" opacity=".12"/><ellipse cx="4" cy="8" rx="17" ry="11" fill="#9ca3af" stroke="#4b5563"/>'
   '<path d="M-8 16v4M12 16v4" stroke="#374151" stroke-width="5" stroke-linecap="round"/><circle cx="-14" cy="-12" r="4" fill="#374151"/><circle cx="2" cy="-12" r="4" fill="#374151"/>'
   '<ellipse cx="-6" cy="-3" rx="12" ry="10" fill="#f3f4f6" stroke="#4b5563"/><path d="M-12 -12q-2 8 2 14M0 -12q2 8 -2 14" stroke="#1f2937" stroke-width="4" fill="none"/>'
   '<circle cx="-10" cy="-4" r="2.2" fill="#fff"/><circle cx="-2" cy="-4" r="2.2" fill="#fff"/><circle cx="-10" cy="-4" r="1.4" fill="#111827"/><circle cx="-2" cy="-4" r="1.4" fill="#111827"/>'
   '<ellipse cx="-6" cy="3" rx="2.4" ry="1.6" fill="#111827"/><path d="M-8 6q2 2 4 0" stroke="#4b5563" fill="none"/><ellipse cx="-14" cy="2" rx="2" ry="1.2" fill="#fbcfe8"/><ellipse cx="2" cy="2" rx="2" ry="1.2" fill="#fbcfe8"/></g>')

def PIGEON(x,y,s=1):
  # นกพิราบอ้วนกลม สีเทาฟ้า คอเหลือบเขียวม่วง ตาส้มวาว แก้มชมพู
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="20" rx="15" ry="3" fill="#000" opacity=".12"/><path d="M-4 16l-2 5M4 16l2 5" stroke="#f472b6" stroke-width="2"/>'
   '<path d="M8 4q14 2 16 12q-10 0 -16 -6z" fill="#94a3b8" stroke="#475569"/><ellipse cy="6" rx="14" ry="12" fill="#cbd5e1" stroke="#475569"/><path d="M-6 2q6 10 16 4" stroke="#94a3b8" stroke-width="3" fill="none"/>'
   '<ellipse cx="-4" cy="-6" rx="8" ry="5" fill="#a78bfa" opacity=".55"/><ellipse cx="-2" cy="-4" rx="6" ry="3" fill="#34d399" opacity=".45"/>'
   '<circle cx="-6" cy="-14" r="8" fill="#cbd5e1" stroke="#475569"/><circle cx="-9" cy="-15" r="2.6" fill="#fb923c"/><circle cx="-9" cy="-15" r="1.3" fill="#1c1917"/><circle cx="-8.4" cy="-15.6" r=".5" fill="#fff"/>'
   '<path d="M-14 -13l-6 2 6 1z" fill="#f59e0b"/><ellipse cx="-11" cy="-10" rx="1.8" ry="1" fill="#fbcfe8"/></g>')

def REDPANDA(x,y,s=1):
  # แพนด้าแดง ขนส้มแดง หน้ากากขาว หางลายวง
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="22" rx="20" ry="3" fill="#000" opacity=".12"/>'
   '<path d="M10 10q22 -2 20 -22" stroke="#c2410c" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M18 8l6 -4M25 0l5 -5M28 -9l4 -4" stroke="#fde68a" stroke-width="3"/>'
   '<ellipse cy="8" rx="14" ry="12" fill="#ea580c" stroke="#7c2d12"/><path d="M-8 18v4M8 18v4" stroke="#292524" stroke-width="5" stroke-linecap="round"/>'
   '<path d="M-17 -18l-3 -9 9 4zM5 -18l3 -9 -9 4z" fill="#ea580c" stroke="#7c2d12"/><path d="M-16 -19l-2 -5 5 2zM4 -19l2 -5 -5 2z" fill="#fff"/>'
   '<circle cx="-6" cy="-12" r="11" fill="#ea580c" stroke="#7c2d12"/><path d="M-15 -10q2 -8 6 -6q3 4 -1 8zM3 -10q-2 -8 -6 -6q-3 4 1 8z" fill="#fff"/>'
   '<ellipse cx="-6" cy="-5" rx="5" ry="3.5" fill="#fff"/><circle cx="-10" cy="-12" r="1.8" fill="#1c1917"/><circle cx="-2" cy="-12" r="1.8" fill="#1c1917"/><circle cx="-9.5" cy="-12.6" r=".5" fill="#fff"/><circle cx="-1.5" cy="-12.6" r=".5" fill="#fff"/>'
   '<ellipse cx="-6" cy="-7" rx="1.6" ry="1.1" fill="#1c1917"/><path d="M-8 -4q2 1.5 4 0" stroke="#1c1917" fill="none"/></g>')

def CHAMELEON(x,y,s=1):
  # กิ้งก่าเปลี่ยนสี เขียวไล่ฟ้า หางม้วน ตาหมุน ยืนบนกิ่ง
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 18h52" stroke="#92400e" stroke-width="5" stroke-linecap="round"/><path d="M-20 18l-4 6M14 18l5 6" stroke="#78350f" stroke-width="2"/>'
   '<path d="M14 6q16 2 14 14q-2 8 -8 4q-4 -4 2 -6" stroke="#22c55e" stroke-width="6" fill="none" stroke-linecap="round"/>'
   '<path d="M-14 8q0 -16 16 -16q14 0 14 14q0 6 -6 6h-20q-4 0 -4 -4z" fill="#4ade80" stroke="#15803d" stroke-width="1.5"/>'
   '<path d="M-8 -4q6 4 14 0M-6 4q6 3 12 0" stroke="#38bdf8" stroke-width="2.4" fill="none"/><path d="M0 -8l3 -6 3 6" fill="#86efac" stroke="#15803d"/>'
   '<path d="M-10 14v4M8 14v4" stroke="#15803d" stroke-width="3"/>'
   '<path d="M-14 6q-14 -2 -14 -10q4 -8 14 -6z" fill="#4ade80" stroke="#15803d" stroke-width="1.5"/>'
   '<circle cx="-18" cy="-4" r="4.5" fill="#bbf7d0" stroke="#15803d"/><circle cx="-19" cy="-4.5" r="2" fill="#1c1917"/><circle cx="-18.4" cy="-5.2" r=".6" fill="#fff"/>'
   '<path d="M-27 0q3 2 6 0" stroke="#15803d" fill="none"/><ellipse cx="-22" cy="1" rx="1.6" ry="1" fill="#fda4af"/></g>')

def AXOLOTL(x,y,s=1):
  # แอกโซลอเติลชมพู เหงือกพู่ 3 คู่ ยิ้มกว้าง ลอยในแอ่งน้ำ
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="18" rx="26" ry="5" fill="#7dd3fc" opacity=".55"/>'
   '<path d="M10 6q18 -2 22 8q-12 6 -22 0z" fill="#f9a8d4" stroke="#db2777"/><ellipse cy="6" rx="16" ry="10" fill="#fbcfe8" stroke="#db2777" stroke-width="1.5"/>'
   '<path d="M-8 14l-3 5M6 14l3 5" stroke="#db2777" stroke-width="3" stroke-linecap="round"/>'
   '<ellipse cx="-10" cy="-6" rx="13" ry="10" fill="#fbcfe8" stroke="#db2777" stroke-width="1.5"/>'
   + ''.join(f'<path d="M{a} {b}q{c} -4 {d} -10" stroke="#ec4899" stroke-width="3" fill="none" stroke-linecap="round"/>' for a,b,c,d in [(-20,-10,-6,-10),(-18,-14,-2,-6),(-14,-15,2,-2),(-4,-15,4,4),(0,-13,8,8),(2,-9,10,10)]) +
   '<circle cx="-15" cy="-7" r="1.8" fill="#1c1917"/><circle cx="-5" cy="-7" r="1.8" fill="#1c1917"/><path d="M-14 -1q4 3 8 0" stroke="#be185d" fill="none" stroke-width="1.3"/>'
   '<ellipse cx="-17" cy="-3" rx="2" ry="1.2" fill="#f472b6"/><ellipse cx="-3" cy="-3" rx="2" ry="1.2" fill="#f472b6"/></g>')

def PUFFIN(x,y,s=1):
  # นกพัฟฟิน ตัวดำหน้าขาว จะงอยปากลายส้มแดงเหลือง เท้าส้ม
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="22" rx="16" ry="3" fill="#000" opacity=".12"/><path d="M-6 18l-4 4h8zM6 18l-2 4h8z" fill="#f97316"/>'
   '<ellipse cy="6" rx="13" ry="15" fill="#1f2937"/><ellipse cx="-3" cy="9" rx="8" ry="11" fill="#f8fafc"/><path d="M10 0q8 6 4 16" stroke="#111827" stroke-width="5" fill="none" stroke-linecap="round"/>'
   '<circle cx="-2" cy="-14" r="10" fill="#1f2937"/><ellipse cx="-5" cy="-13" rx="6.5" ry="6" fill="#f1f5f9"/>'
   '<path d="M-10 -16l-12 3 12 5z" fill="#f97316" stroke="#9a3412" stroke-width=".8"/><path d="M-12 -15.5l-4 1 4 2z" fill="#facc15"/><path d="M-10 -16v8" stroke="#475569" stroke-width="1.4"/>'
   '<circle cx="-5" cy="-15" r="1.8" fill="#111827"/><circle cx="-4.4" cy="-15.6" r=".5" fill="#fff"/><path d="M-7 -12.5l4 1" stroke="#ef4444" stroke-width=".8"/><ellipse cx="-6" cy="-10" rx="1.6" ry=".9" fill="#fda4af"/></g>')

def HERON(x,y,s=1):
  # นกกระสาเทาฟ้า ขายาว คอโค้ง หงอนดำ ยืนขาเดียว
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="26" rx="14" ry="3" fill="#000" opacity=".12"/>'
   '<path d="M0 6v20M0 26l-5 0M0 26l5 0" stroke="#d97706" stroke-width="2"/><path d="M4 6l4 10 -6 2" stroke="#d97706" stroke-width="2" fill="none"/>'
   '<path d="M-12 -2q8 -12 22 -4q8 6 4 14q-12 4 -26 -10z" fill="#cbd5e1" stroke="#475569" stroke-width="1.4"/><path d="M8 -4q10 2 14 10" stroke="#94a3b8" stroke-width="3" fill="none"/>'
   '<path d="M-10 -2q-6 -10 0 -18q6 -8 0 -16" stroke="#e2e8f0" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-10 -2q-6 -10 0 -18q6 -8 0 -16" stroke="#475569" stroke-width="7.4" fill="none" stroke-linecap="round" opacity=".25"/>'
   '<ellipse cx="0" cy="-38" rx="6" ry="5" fill="#f1f5f9" stroke="#475569"/><path d="M2 -42q8 -4 12 2" stroke="#1e293b" stroke-width="1.6" fill="none"/>'
   '<path d="M-5 -38l-16 2 16 2z" fill="#f59e0b" stroke="#b45309" stroke-width=".8"/><circle cx="-1" cy="-39" r="1.6" fill="#facc15"/><circle cx="-1" cy="-39" r=".8" fill="#1c1917"/><ellipse cx="-2" cy="-35.5" rx="1.4" ry=".8" fill="#fda4af"/></g>')

def OCTOPUS(x,y,s=1):
  # หมึกยักษ์สีพีช หนวดม้วน 6 เส้น ปุ่มดูด ตาโต
  t=''.join(f'<path d="M{a} 6q{b} 12 {c} 18q-4 2 -6 -2" stroke="#fb923c" stroke-width="4.5" fill="none" stroke-linecap="round"/>' for a,b,c in [(-12,-8,-14),(-7,-4,-8),(-2,0,-3),(3,2,3),(8,6,9),(12,10,15)])
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="26" rx="20" ry="3" fill="#000" opacity=".12"/>'+t+
   '<ellipse cy="-6" rx="16" ry="15" fill="#fdba74" stroke="#c2410c" stroke-width="1.5"/><ellipse cx="-5" cy="-14" rx="5" ry="3" fill="#fff" opacity=".45"/>'
   '<circle cx="-6" cy="-4" r="4" fill="#fff"/><circle cx="6" cy="-4" r="4" fill="#fff"/><circle cx="-5.5" cy="-3.5" r="2.2" fill="#1c1917"/><circle cx="6.5" cy="-3.5" r="2.2" fill="#1c1917"/>'
   '<path d="M-3 4q3 2 6 0" stroke="#9a3412" fill="none" stroke-width="1.4"/><ellipse cx="-11" cy="2" rx="2" ry="1.2" fill="#f472b6"/><ellipse cx="11" cy="2" rx="2" ry="1.2" fill="#f472b6"/></g>')

def SWAN(x,y,s=1):
  # หงส์ขาวคู่หันหน้าเข้าหากันเป็นรูปหัวใจ ลอยบนน้ำ
  def one(fl):
    return (f'<g transform="scale({fl} 1)"><path d="M2 10q-2 -12 10 -14q14 0 14 12q-6 8 -24 2z" fill="#fff" stroke="#94a3b8" stroke-width="1.4"/>'
      '<path d="M6 0q-4 -10 2 -18q6 -6 2 -12" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M6 0q-4 -10 2 -18q6 -6 2 -12" stroke="#94a3b8" stroke-width="6.4" fill="none" stroke-linecap="round" opacity=".3"/>'
      '<circle cx="10" cy="-30" r="4" fill="#fff" stroke="#94a3b8"/><path d="M6 -30l-6 2 6 1z" fill="#f97316"/><circle cx="9" cy="-31" r="1" fill="#1c1917"/><ellipse cx="9" cy="-27.5" rx="1.3" ry=".8" fill="#fda4af"/></g>')
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="14" rx="30" ry="5" fill="#7dd3fc" opacity=".5"/>'+one(1)+one(-1)+'<path d="M0 -22c-2 -4 -8 -2 -6 2l6 6 6 -6c2 -4 -4 -6 -6 -2z" fill="#f472b6"/></g>')

def KANGAROO(x,y,s=1):
  # จิงโจ้แม่ลูก สีน้ำตาลอ่อน ลูกโผล่จากกระเป๋าหน้าท้อง หางยาว
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="24" rx="20" ry="3" fill="#000" opacity=".12"/>'
   '<path d="M8 16q22 4 26 -6" stroke="#c2956b" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-6 22h14M4 18l6 6" stroke="#a0522d" stroke-width="4" stroke-linecap="round"/>'
   '<ellipse cx="2" cy="6" rx="13" ry="17" fill="#d4a373" stroke="#8b5e34" stroke-width="1.4"/><ellipse cx="-2" cy="10" rx="8" ry="9" fill="#e9c9a0"/>'
   '<circle cx="-2" cy="4" r="5" fill="#d4a373" stroke="#8b5e34"/><circle cx="-4" cy="3" r="1" fill="#1c1917"/><circle cx="0" cy="3" r="1" fill="#1c1917"/><path d="M-5 -1l-2 -5M1 -1l2 -5" stroke="#8b5e34" stroke-width="2"/>'
   '<path d="M-10 0q-6 4 -4 10M6 -2q4 6 0 10" stroke="#8b5e34" stroke-width="3" fill="none" stroke-linecap="round"/>'
   '<ellipse cx="-2" cy="-16" rx="8" ry="9" fill="#d4a373" stroke="#8b5e34" stroke-width="1.4"/><path d="M-8 -22l-4 -12 6 6zM4 -22l4 -12 -6 6z" fill="#d4a373" stroke="#8b5e34"/>'
   '<circle cx="-5" cy="-17" r="1.7" fill="#1c1917"/><circle cx="1" cy="-17" r="1.7" fill="#1c1917"/><ellipse cx="-2" cy="-12" rx="2" ry="1.3" fill="#3f2a1d"/><ellipse cx="-8" cy="-13" rx="1.6" ry="1" fill="#fda4af"/><ellipse cx="4" cy="-13" rx="1.6" ry="1" fill="#fda4af"/></g>')

def PELICAN(x,y,s=1):
  # นกกระทุงขาว ปากยาวสีส้มมีถุงใต้คอ ถือกระเป๋าเดินทางใบจิ๋ว
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="24" rx="16" ry="3" fill="#000" opacity=".12"/><path d="M-4 16v8M4 16v8" stroke="#f97316" stroke-width="2.4"/>'
   '<ellipse cy="6" rx="14" ry="13" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.4"/><path d="M8 0q10 4 8 14q-8 -2 -10 -8z" fill="#e2e8f0" stroke="#94a3b8"/>'
   '<path d="M-4 -6q-2 -10 2 -16" stroke="#f8fafc" stroke-width="7" stroke-linecap="round"/><circle cx="-2" cy="-24" r="7" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.4"/>'
   '<path d="M-8 -24h-22l2 3h18z" fill="#fb923c" stroke="#c2410c" stroke-width=".8"/><path d="M-10 -21q-10 10 -18 0z" fill="#fdba74" stroke="#c2410c" stroke-width=".8"/>'
   '<circle cx="-3" cy="-26" r="1.6" fill="#1c1917"/><circle cx="-2.5" cy="-26.6" r=".5" fill="#fff"/><ellipse cx="0" cy="-21" rx="1.6" ry=".9" fill="#fda4af"/>'
   '<rect x="12" y="10" width="12" height="9" rx="2" fill="#0284c7"/><path d="M15 10v-2h6v2" stroke="#0369a1" fill="none"/></g>')

def PORCUPINE(x,y,s=1):
  # เม่นใหญ่ขนแหลมลายขาวดำ หน้าชมพู จมูกกลม
  q=''.join(f'<path d="M{-14+i*3.2} {-2-abs(i-5)*0.6}l{-6+i*1.2} {-16+abs(i-5)*1.4}" stroke="{"#1f2937" if i%2 else "#f5f5f4"}" stroke-width="2.2" stroke-linecap="round"/>' for i in range(11))
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="20" rx="20" ry="3" fill="#000" opacity=".12"/>'+q+
   '<ellipse cy="6" rx="18" ry="13" fill="#57534e" stroke="#292524" stroke-width="1.4"/><path d="M-6 16v5M8 16v5" stroke="#292524" stroke-width="3" stroke-linecap="round"/>'
   '<ellipse cx="-14" cy="6" rx="9" ry="8" fill="#fbcfe8" stroke="#be185d" stroke-width="1"/><circle cx="-16" cy="3" r="1.8" fill="#1c1917"/><circle cx="-15.5" cy="2.4" r=".5" fill="#fff"/>'
   '<ellipse cx="-22" cy="7" rx="2.6" ry="2" fill="#831843"/><path d="M-19 10q2 1.5 4 0" stroke="#831843" fill="none"/><ellipse cx="-10" cy="9" rx="1.8" ry="1" fill="#f472b6"/></g>')

def CAMEL(x,y,s=1):
  # อูฐสองโหนกสีทราย แบกกล่องย้ายบ้าน ขนตายาว
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="24" rx="22" ry="3" fill="#000" opacity=".12"/>'
   '<path d="M-12 10v14M-4 10v14M8 10v14M16 10v14" stroke="#b08354" stroke-width="3.4" stroke-linecap="round"/>'
   '<path d="M-18 10q-2 -14 8 -14q4 -10 10 0q6 -10 10 0q8 0 8 14z" fill="#d9b48a" stroke="#8b6a45" stroke-width="1.4"/>'
   '<rect x="-6" y="-18" width="14" height="10" fill="#d6a06a" stroke="#92400e"/><path d="M-6 -13h14M1 -18v10" stroke="#92400e" stroke-width=".8"/>'
   '<path d="M-18 4q-8 -6 -8 -18" stroke="#d9b48a" stroke-width="6" fill="none" stroke-linecap="round"/>'
   '<ellipse cx="-28" cy="-16" rx="7" ry="5" fill="#d9b48a" stroke="#8b6a45" stroke-width="1.2"/><path d="M-26 -21l2 -4" stroke="#8b6a45" stroke-width="2"/>'
   '<circle cx="-29" cy="-17" r="1.5" fill="#1c1917"/><path d="M-31 -19l-1 -1M-29 -19.5v-1.2M-27 -19l1 -1" stroke="#1c1917" stroke-width=".7"/><ellipse cx="-34" cy="-15" rx="1" ry="1.4" fill="#5b4632"/><ellipse cx="-27" cy="-13" rx="1.4" ry=".8" fill="#fda4af"/></g>')

def LADYBUG(x,y,s=1):
  # เต่าทองแดงจุดดำ หัวดำตาโต หนวดม้วน บนใบไม้
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 16q24 -12 48 0q-24 10 -48 0z" fill="#4ade80" stroke="#15803d"/><path d="M-20 16h40" stroke="#15803d" stroke-width="1"/>'
   '<ellipse cy="2" rx="16" ry="13" fill="#ef4444" stroke="#7f1d1d" stroke-width="1.4"/><path d="M0 -11v26" stroke="#1c1917" stroke-width="1.4"/>'
   + ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#1c1917"/>' for a,b,r in [(-8,-2,3),(8,-2,3),(-9,8,2.4),(9,8,2.4),(-4,-7,1.8),(4,-7,1.8)]) +
   '<ellipse cx="-4" cy="-4" rx="4" ry="2" fill="#fff" opacity=".4"/>'
   '<circle cx="-15" cy="-6" r="7" fill="#1c1917"/><circle cx="-18" cy="-8" r="2.2" fill="#fff"/><circle cx="-18" cy="-8" r="1.1" fill="#1c1917"/><circle cx="-13" cy="-8" r="2.2" fill="#fff"/><circle cx="-13" cy="-8" r="1.1" fill="#1c1917"/>'
   '<path d="M-18 -12q-4 -8 -8 -6M-13 -12q0 -8 4 -8" stroke="#1c1917" stroke-width="1.2" fill="none"/><circle cx="-26" cy="-18" r="1.4" fill="#1c1917"/><circle cx="-9" cy="-20" r="1.4" fill="#1c1917"/><ellipse cx="-19" cy="-3" rx="1.4" ry=".8" fill="#fda4af"/></g>')

def BEE(x,y,s=1):
  # ผึ้งกลมลายเหลืองดำ ปีกใส บนดอกไม้
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 30v-14" stroke="#16a34a" stroke-width="2.4"/><path d="M0 24q-10 -4 -12 2q8 4 12 -2z" fill="#4ade80"/>'
   + ''.join(f'<ellipse cx="{a}" cy="{b}" rx="5" ry="3.4" fill="#f9a8d4" transform="rotate({r} {a} {b})"/>' for a,b,r in [(0,10,0),(-5,14,60),(5,14,-60),(-3,19,120),(3,19,-120)]) + '<circle cy="15" r="3" fill="#facc15"/>'
   '<ellipse cx="-6" cy="-12" rx="8" ry="11" fill="#e0f2fe" opacity=".85" stroke="#7dd3fc" transform="rotate(-25 -6 -12)"/><ellipse cx="6" cy="-12" rx="8" ry="11" fill="#e0f2fe" opacity=".85" stroke="#7dd3fc" transform="rotate(25 6 -12)"/>'
   '<ellipse cy="-2" rx="14" ry="11" fill="#facc15" stroke="#a16207" stroke-width="1.4"/><path d="M-6 -12q-2 10 0 20M4 -12q2 10 0 20" stroke="#1c1917" stroke-width="4" fill="none"/><path d="M14 -2l5 1-5 1" fill="#1c1917"/>'
   '<circle cx="-10" cy="-4" r="2.2" fill="#fff"/><circle cx="-10" cy="-4" r="1.1" fill="#1c1917"/><circle cx="-4" cy="-5" r="2.2" fill="#fff"/><circle cx="-4" cy="-5" r="1.1" fill="#1c1917"/><path d="M-9 2q2 2 4 0" stroke="#1c1917" stroke-width="1" fill="none"/><ellipse cx="-12" cy="0" rx="1.6" ry=".9" fill="#fb7185"/>'
   '<path d="M-9 -12q-3 -8 -7 -8M-5 -12q0 -8 3 -9" stroke="#1c1917" stroke-width="1.2" fill="none"/><circle cx="-16" cy="-20" r="1.5" fill="#1c1917"/><circle cx="-2" cy="-21" r="1.5" fill="#1c1917"/></g>')

def BAT(x,y,s=1):
  # ค้างคาวผลไม้ตัวกลม ห้อยหัวจากกิ่ง กอดลูกท้อ
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 -30h52" stroke="#78350f" stroke-width="3.4" stroke-linecap="round"/><path d="M-4 -30v6M4 -30v6" stroke="#44403c" stroke-width="2"/>'
   '<path d="M-6 -20q-22 -6 -26 10q8 -4 10 4q6 -6 12 0z" fill="#7c3aed" stroke="#4c1d95" stroke-width="1.2"/><path d="M6 -20q22 -6 26 10q-8 -4 -10 4q-6 -6 -12 0z" fill="#7c3aed" stroke="#4c1d95" stroke-width="1.2"/>'
   '<ellipse cy="-6" rx="11" ry="15" fill="#8b5cf6"/><ellipse cy="-4" rx="7" ry="10" fill="#c4b5fd"/><circle cy="12" r="10" fill="#8b5cf6"/>'
   '<path d="M-8 18l-3 8 6 -4zM8 18l3 8 -6 -4z" fill="#6d28d9"/>'
   '<circle cx="-4" cy="10" r="2.6" fill="#fff"/><circle cx="-4" cy="10.5" r="1.4" fill="#1c1917"/><circle cx="4" cy="10" r="2.6" fill="#fff"/><circle cx="4" cy="10.5" r="1.4" fill="#1c1917"/>'
   '<path d="M-2 15q2 2 4 0" stroke="#1c1917" stroke-width="1" fill="none"/><path d="M-1 15.5l.6 1.6M1 15.5l-.6 1.6" stroke="#fff" stroke-width=".8"/><ellipse cx="-7" cy="14" rx="1.6" ry=".9" fill="#f9a8d4"/><ellipse cx="7" cy="14" rx="1.6" ry=".9" fill="#f9a8d4"/>'
   '<circle cx="0" cy="-8" r="5" fill="#fdba74"/><path d="M0 -13q2 -3 4 -2" stroke="#16a34a" stroke-width="1.4" fill="none"/></g>')

def SEAHORSE(x,y,s=1):
  # ม้าน้ำสีส้มพาสเทล หางม้วน ครีบหลังโปร่ง มีฟองอากาศ
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M2 -26q14 2 12 16q-2 12 -10 18q-6 6 -2 14q4 6 -2 10q-8 2 -8 -6q0 -6 6 -8" fill="none" stroke="#fb923c" stroke-width="9" stroke-linecap="round"/>'
   '<path d="M2 -26q14 2 12 16q-2 12 -10 18q-6 6 -2 14q4 6 -2 10q-8 2 -8 -6q0 -6 6 -8" fill="none" stroke="#fed7aa" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 4"/>'
   '<path d="M12 -8q10 -2 10 8q-6 0 -10 -2z" fill="#bae6fd" opacity=".8" stroke="#38bdf8"/>'
   '<circle cx="0" cy="-26" r="9" fill="#fb923c"/><path d="M-8 -26q-12 0 -14 4q4 2 14 0z" fill="#fb923c"/><path d="M-2 -35l2 -6 3 5 3 -5 1 6" fill="#fdba74"/>'
   '<circle cx="1" cy="-28" r="3" fill="#fff"/><circle cx="1.6" cy="-28" r="1.6" fill="#1c1917"/><ellipse cx="-2" cy="-22" rx="2" ry="1" fill="#f9a8d4"/>'
   + ''.join(f'<circle cx="{-16+i*4}" cy="{-40-i*7}" r="{2+i%2}" fill="none" stroke="#7dd3fc" stroke-width="1.2"/>' for i in range(3)) + '</g>')

def DOLPHIN(x,y,s=1):
  # โลมาฟ้าพาสเทลกระโดดเหนือคลื่น ยิ้ม มีละอองน้ำ
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 22q8 -6 15 0t15 0t15 0t15 0" stroke="#38bdf8" stroke-width="3" fill="none"/><path d="M-30 28q8 -6 15 0t15 0t15 0t15 0" stroke="#7dd3fc" stroke-width="2" fill="none"/>'
   '<path d="M-22 14q4 -30 30 -32q12 0 18 6q-6 2 -8 6q-14 -4 -24 10q-6 8 -8 16z" fill="#60a5fa" stroke="#1d4ed8" stroke-width="1.4"/>'
   '<path d="M-20 14q6 -18 22 -22q-10 10 -12 26z" fill="#bfdbfe"/><path d="M26 -12q8 0 10 3q-6 2 -10 1z" fill="#60a5fa" stroke="#1d4ed8" stroke-width="1.2"/>'
   '<path d="M0 -24l6 -10 4 9z" fill="#3b82f6"/><path d="M-22 14l-8 4 4 -10M-22 14l-2 9 -4 -6" fill="#3b82f6"/><path d="M2 -2l-6 8 8 -3z" fill="#3b82f6"/>'
   '<circle cx="20" cy="-14" r="2.4" fill="#fff"/><circle cx="20.6" cy="-14" r="1.3" fill="#1c1917"/><path d="M26 -9q4 2 8 -1" stroke="#1e3a8a" stroke-width="1" fill="none"/><ellipse cx="22" cy="-8" rx="1.8" ry="1" fill="#f9a8d4"/>'
   + ''.join(f'<circle cx="{-28+i*7}" cy="{10-i*4}" r="1.6" fill="#bae6fd"/>' for i in range(3)) + '</g>')

def CAPYBARA(x,y,s=1):
  # คาปิบาราตัวกลมนั่งแช่น้ำ มีส้มบนหัว ใบหน้านิ่งสบาย
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="18" rx="30" ry="6" fill="#7dd3fc" opacity=".7"/><path d="M-26 16q6 -3 12 0t12 0t12 0t12 0" stroke="#fff" stroke-width="1.6" fill="none"/>'
   '<ellipse cx="-2" cy="4" rx="24" ry="15" fill="#b08055" stroke="#7c5230" stroke-width="1.4"/><ellipse cx="16" cy="-6" rx="13" ry="11" fill="#b08055" stroke="#7c5230" stroke-width="1.4"/>'
   '<rect x="18" y="-10" width="12" height="12" rx="5" fill="#9a6b43"/><ellipse cx="9" cy="-15" rx="3.4" ry="2.6" fill="#9a6b43"/><ellipse cx="22" cy="-16" rx="3" ry="2.4" fill="#9a6b43"/>'
   '<path d="M10 -7q2 -1.6 4 0" stroke="#2b1a0e" stroke-width="1.4" fill="none"/><path d="M19 -8q2 -1.6 4 0" stroke="#2b1a0e" stroke-width="1.4" fill="none"/><ellipse cx="27" cy="-5" rx="1.2" ry=".8" fill="#2b1a0e"/><ellipse cx="9" cy="-2" rx="2" ry="1" fill="#f9a8d4"/>'
   '<circle cx="15" cy="-21" r="6" fill="#fb923c"/><path d="M15 -27q2 -3 5 -2" stroke="#16a34a" stroke-width="1.6" fill="none"/><ellipse cx="13" cy="-23" rx="1.6" ry=".8" fill="#fed7aa"/></g>')

def ELEPHANT(x,y,s=1):
  # ลูกช้างสีเทาอมฟ้า หูใหญ่ งวงชูถือดอกไม้ ผ้าคลุมหลังลายจุด
  return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="2" cy="6" rx="22" ry="16" fill="#a5b4c8" stroke="#64748b" stroke-width="1.4"/>'
   '<path d="M-6 -6q10 -6 22 0v10q-10 6 -22 0z" fill="#f9a8d4" stroke="#db2777" stroke-width="1"/>' + ''.join(f'<circle cx="{-2+i*6}" cy="0" r="1.4" fill="#fff"/>' for i in range(3)) +
   '<rect x="-14" y="16" width="8" height="10" rx="3" fill="#94a3b8"/><rect x="10" y="16" width="8" height="10" rx="3" fill="#94a3b8"/>'
   '<ellipse cx="-20" cy="-8" rx="10" ry="12" fill="#cbd5e1" stroke="#64748b" stroke-width="1.2"/><ellipse cx="-20" cy="-8" rx="6" ry="8" fill="#fbcfe8"/>'
   '<circle cx="-24" cy="-4" r="12" fill="#a5b4c8" stroke="#64748b" stroke-width="1.2"/><path d="M-34 0q-8 4 -8 -10q0 -8 4 -12" stroke="#a5b4c8" stroke-width="6" fill="none" stroke-linecap="round"/>'
   '<g transform="translate(-38 -24)"><circle r="3" fill="#facc15"/>' + ''.join(f'<ellipse cx="{a}" cy="{b}" rx="2.6" ry="1.8" fill="#f472b6"/>' for a,b in [(0,-4),(4,0),(0,4),(-4,0)]) + '</g>'
   '<circle cx="-28" cy="-7" r="2.4" fill="#fff"/><circle cx="-28.4" cy="-7" r="1.3" fill="#1c1917"/><ellipse cx="-22" cy="0" rx="2.2" ry="1.2" fill="#f9a8d4"/><path d="M-16 10l4 6" stroke="#fff" stroke-width="2"/></g>')

def PEACOCK(x,y,s=1):
  # นกยูงน้อยรำแพน หางพัดลายตา สีฟ้าเขียวพาสเทล
  return (f'<g transform="translate({x} {y}) scale({s})">'
   + ''.join(f'<g transform="rotate({a})"><path d="M0 0q-5 -18 0 -34q5 16 0 34z" fill="#5eead4" stroke="#0f766e" stroke-width=".8"/><circle cy="-28" r="4" fill="#2563eb"/><circle cy="-28" r="2" fill="#facc15"/></g>' for a in range(-70,71,20)) +
   '<ellipse cy="6" rx="10" ry="12" fill="#3b82f6" stroke="#1e3a8a" stroke-width="1.2"/><path d="M-3 18l-2 8M3 18l2 8" stroke="#a16207" stroke-width="1.6"/>'
   '<path d="M0 -4q-2 -10 2 -14" stroke="#3b82f6" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="2" cy="-18" r="5.5" fill="#3b82f6" stroke="#1e3a8a"/>'
   '<path d="M7 -18l5 1 -5 2z" fill="#f59e0b"/><circle cx="3.5" cy="-19" r="1.7" fill="#fff"/><circle cx="3.8" cy="-19" r=".9" fill="#1c1917"/><ellipse cx="1" cy="-15.5" rx="1.4" ry=".8" fill="#f9a8d4"/>'
   + ''.join(f'<path d="M{-1+i*2} -23v-5" stroke="#1e3a8a" stroke-width=".8"/><circle cx="{-1+i*2}" cy="-28.5" r="1" fill="#5eead4"/>' for i in range(3)) + '</g>')

def WALRUS(x,y,s=1):
  # วอลรัสอ้วนกลมนั่งบนก้อนน้ำแข็ง เขี้ยวขาว หนวดฟู พัดลมมือ
  return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 22l6 -8h40l6 8z" fill="#e0f2fe" stroke="#7dd3fc" stroke-width="1.4"/>'
   '<ellipse cy="4" rx="22" ry="16" fill="#c4a484" stroke="#8b6b4a" stroke-width="1.4"/><ellipse cx="-2" cy="-10" rx="14" ry="11" fill="#c4a484" stroke="#8b6b4a" stroke-width="1.4"/>'
   '<ellipse cx="-2" cy="-5" rx="8" ry="5" fill="#e7cfb4"/>' + ''.join(f'<circle cx="{-7+i*3.5}" cy="{-5+(i%2)}" r=".7" fill="#8b6b4a"/>' for i in range(4)) +
   '<path d="M-5 -1v9M1 -1v9" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/><path d="M-5 -1v9M1 -1v9" stroke="#e5e7eb" stroke-width=".6"/>'
   '<circle cx="-7" cy="-14" r="1.8" fill="#1c1917"/><circle cx="3" cy="-14" r="1.8" fill="#1c1917"/><circle cx="-6.4" cy="-14.6" r=".6" fill="#fff"/><circle cx="3.6" cy="-14.6" r=".6" fill="#fff"/>'
   '<ellipse cx="-12" cy="-8" rx="2" ry="1.2" fill="#f9a8d4"/><ellipse cx="8" cy="-8" rx="2" ry="1.2" fill="#f9a8d4"/>'
   '<path d="M14 0q8 -6 8 -14" stroke="#8b6b4a" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M18 -16l8 -10 4 10z" fill="#60a5fa" stroke="#1d4ed8"/><path d="M20 -18l8 -6M22 -16l7 -3" stroke="#bfdbfe" stroke-width=".8"/></g>')
