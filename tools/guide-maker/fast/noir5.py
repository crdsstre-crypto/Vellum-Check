import json,urllib.parse
exec(open('noir.py').read().split("S={}")[0])
R='#c0302a'; P='#efe0bd'; P2='#e3d2ad'; L='#8a7458'; B='#b8874a'; G='#c99a4a'; W='#7a5232'
V={}
V['head']=wrap(f'<rect x="8" y="8" width="28" height="35" rx="2" fill="{W}"/><rect x="11" y="12" width="22" height="28" rx="1" fill="{P}"/><rect x="16" y="5" width="12" height="6" rx="2" fill="{G}"/><path d="M44 14 L28 38 L24 41 L25 36 L41 12 Z" fill="{R}"/>',-4,
 f'<g stroke="{L}" stroke-width="1.3"><path d="M15 19h12M15 24h10M15 29h8"/></g><path d="M25 36 l3 2" stroke="{O}" stroke-width="1"/><path d="M39 15 l3 2" stroke="{O}" stroke-width="1.2"/><path d="M15 35 c2-2 4 1 6-1" fill="none" stroke="{O}" stroke-width="1.2"/>')
V['mail']=wrap(f'<rect x="5" y="12" width="36" height="25" rx="2" fill="{P}"/><path d="M5 13 L23 27 L41 13" fill="{P2}"/>',-6,
 f'<circle cx="23" cy="27" r="5" fill="{R}" stroke="{O}" stroke-width="1"/><path d="M21 27 l1.5 1.5 3-3" fill="none" stroke="#f3e6c8" stroke-width="1.4"/><g transform="rotate(10 37 34)"><rect x="30" y="29" width="15" height="9" rx="1" fill="none" stroke="{R}" stroke-width="1.6"/><text x="37.5" y="36.4" text-anchor="middle" font-size="6.5" font-weight="900" fill="{R}" font-family="serif" stroke="none">7</text></g>')
V['wrong']=wrap(f'<path d="M9 6 H29 L36 13 V42 H9 Z" fill="{P}"/><path d="M29 6 V13 H36" fill="{P2}"/>',-5,
 f'<g stroke="{L}" stroke-width="1.3"><path d="M13 18h16M13 23h16M13 28h10"/></g><path d="M24 30 l10 10 M34 30 l-10 10" stroke="{R}" stroke-width="3"/>')
V['bug']=wrap('<path d="M24 5 l4 1 1 5 4 2 4-3 3 3-3 4 2 4 5 1 1 4-1 4-5 1-2 4 3 4-3 3-4-3-4 2-1 5-4 1-4-1-1-5-4-2-4 3-3-3 3-4-2-4-5-1-1-4 1-4 5-1 2-4-3-4 3-3 4 3 4-2 1-5z" fill="#c99a4a"/><circle cx="24" cy="24" r="7" fill="#3a2a1a"/>',10,
 f'<circle cx="24" cy="24" r="12" fill="none" stroke="#a87a32" stroke-width="1.2"/><path d="M14 17 q3-5 8-6" fill="none" stroke="#fff3cf" stroke-width="1.6" opacity=".8"/><path d="M35 8 l-3 4 3 1-3 4" fill="none" stroke="{R}" stroke-width="1.8"/>')
V['refund']=wrap(f'<circle cx="24" cy="24" r="15" fill="#e2b45a"/>',0,
 f'<circle cx="24" cy="24" r="11" fill="none" stroke="#a87a32" stroke-width="1.3"/><text x="24" y="30" text-anchor="middle" font-size="16" font-weight="900" fill="#7a5420" font-family="serif" stroke="none">฿</text><path d="M41 15 A19 19 0 0 0 10 10" fill="none" stroke="{R}" stroke-width="2.4"/><path d="M8 5 l2 6 6-1" fill="none" stroke="{R}" stroke-width="2.4"/><path d="M15 18 q2-5 7-6" fill="none" stroke="#fff3cf" stroke-width="1.6" opacity=".85"/>')
V['privacy']=wrap(f'<path d="M15 21 V15 C15 7 33 7 33 15 V21" fill="none" stroke-width="4"/><rect x="10" y="20" width="28" height="22" rx="3" fill="#c99a4a"/>',-6,
 f'<path d="M15 21 V15 C15 7 33 7 33 15 V21" fill="none" stroke="#8a8a8a" stroke-width="2.2"/><circle cx="24" cy="29" r="3" fill="#3a2a1a" stroke="none"/><path d="M24 31 v5" stroke="#3a2a1a" stroke-width="2.4"/><path d="M13 24 h8" stroke="#fff3cf" stroke-width="1.4" opacity=".8"/>')
V['other']=wrap(f'<rect x="8" y="10" width="30" height="30" rx="2" fill="{P}" transform="rotate(4 23 25)"/><path d="M33 4 C28 4 27 8 27 12 V30 C27 34 33 34 33 30 V12" fill="none" stroke-width="2"/>',-3,
 f'<path d="M33 4 C28 4 27 8 27 12 V30 C27 34 33 34 33 30 V12" fill="none" stroke="#8a8a8a" stroke-width="1.8"/><text x="18" y="33" text-anchor="middle" font-size="20" font-weight="900" fill="{R}" font-family="serif" stroke="none">?</text>')
V['lock']=V['privacy']
json.dump(V,open('noir5.json','w'))
open('n5.html','w').write('<body style="background:#3a2b20;display:flex;flex-wrap:wrap;gap:14px;padding:14px;width:700px">'+''.join(f'<img src="data:image/svg+xml,{urllib.parse.quote(v)}" width="64">' for v in V.values())+'</body>')
