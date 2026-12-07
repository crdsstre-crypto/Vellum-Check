import json,urllib.parse
C='#fff8ea'; SH='#173b36'; BR='#6b3a2a'
CR='#f6e7c8'; MU='#e8b84a'; CO='#e57a5a'; TE='#3f8f83'; PI='#f2a7a0'
def ppr(body,detail='',rot=0):
    # ชั้นเงากระดาษ + ขอบไดคัทครีม + ตัวกระดาษ + รายละเอียด
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><g transform="rotate(%d 24 24)" stroke-linejoin="round" stroke-linecap="round">'%rot
      +'<g transform="translate(1.6 2.2)" fill="%s" stroke="%s" stroke-width="4.6" opacity=".45">'%(SH,SH)+body+'</g>'
      +'<g fill="%s" stroke="%s" stroke-width="4.6">'%(C,C)+body+'</g>'
      +'<g stroke="none">'+body+'</g>'+detail+'</g></svg>')
P={}
P['check']=ppr(f'<path d="M10 5 H29 L37 13 V43 H10 Z" fill="{CR}"/><path d="M29 5 V13 H37 Z" fill="#e9d3a6"/><rect x="26" y="29" width="15" height="11" rx="2" fill="{CO}" transform="rotate(-12 33 34)"/>',
  f'<g stroke="{BR}" stroke-width="1.4" opacity=".7"><path d="M14 16h12M14 21h17"/></g><path d="M14 26h15" stroke="{MU}" stroke-width="3.2"/><path d="M28.5 33.5l2.5 2.5 5-5.5" fill="none" stroke="{C}" stroke-width="1.8" transform="rotate(-12 33 34)"/>',-4)
P['tools']=ppr(f'<rect x="6" y="30" width="36" height="9" rx="1.5" fill="{MU}" transform="rotate(-28 24 34)"/><circle cx="15" cy="12" r="6" fill="{CO}"/><circle cx="30" cy="10" r="6" fill="{CO}"/><path d="M17 16 L28 34 L31 32 Z M28 14 L20 33 L23 34 Z" fill="{TE}"/>',
  f'<circle cx="15" cy="12" r="2.6" fill="{C}"/><circle cx="30" cy="10" r="2.6" fill="{C}"/><g stroke="{BR}" stroke-width="1.2" opacity=".6" transform="rotate(-28 24 34)"><path d="M11 30v3M16 30v4M21 30v3M26 30v4M31 30v3M36 30v4"/></g><circle cx="24" cy="24" r="1.6" fill="{C}"/>',4)
P['hist']=ppr(f'<path d="M5 12 h13 l3 3 h22 v26 H5 Z" fill="{TE}"/><rect x="10" y="8" width="26" height="14" rx="1" fill="{CR}" transform="rotate(-5 23 15)"/><rect x="13" y="10" width="26" height="14" rx="1" fill="{PI}" transform="rotate(4 26 17)"/><path d="M5 20 H43 V41 H5 Z" fill="#5aa79a"/>',
  f'<rect x="16" y="26" width="16" height="7" rx="1.5" fill="{MU}"/><path d="M19 29.5h10" stroke="{BR}" stroke-width="1.2" opacity=".7"/>',-3)
P['acct']=ppr(f'<circle cx="24" cy="24" r="19" fill="{MU}"/><circle cx="24" cy="19" r="7" fill="{CR}"/><path d="M11 37 C12 28 36 28 37 37 C33 42 15 42 11 37 Z" fill="{CO}"/>',
  f'<circle cx="21.5" cy="18.5" r="1" fill="{BR}"/><circle cx="26.5" cy="18.5" r="1" fill="{BR}"/><path d="M21.5 22 q2.5 2 5 0" fill="none" stroke="{BR}" stroke-width="1.1"/><circle cx="19" cy="21" r="1.4" fill="{PI}"/><circle cx="29" cy="21" r="1.4" fill="{PI}"/>',0)
P['menu']=ppr(f'<rect x="7" y="9" width="34" height="8" rx="2" fill="{MU}" transform="rotate(-3 24 13)"/><rect x="7" y="20" width="34" height="8" rx="2" fill="{CO}" transform="rotate(2 24 24)"/><rect x="7" y="31" width="34" height="8" rx="2" fill="{TE}" transform="rotate(-2 24 35)"/>',
  f'<g stroke="{C}" stroke-width="1.1" stroke-dasharray="2 2" opacity=".8"><path d="M11 13h26" transform="rotate(-3 24 13)"/><path d="M11 24h26" transform="rotate(2 24 24)"/><path d="M11 35h26" transform="rotate(-2 24 35)"/></g>',0)
json.dump(P,open('paper1.json','w'))
open('p1.html','w').write('<body style="background:#1f4d47;display:flex;gap:14px;padding:14px">'+''.join(f'<img src="data:image/svg+xml,{urllib.parse.quote(v)}" width="72">' for v in P.values())+'</body>')
