import json,urllib.parse
exec(open('noir.py').read().split("S={}")[0])
R='#c0302a'; P='#efe0bd'; P2='#e3d2ad'; L='#8a7458'; G='#c99a4a'; W='#7a5232'; B='#b8874a'
Q={}
Q['send']=wrap(f'<rect x="4" y="16" width="30" height="21" rx="2" fill="{P}"/><path d="M4 17 L19 28 L34 17" fill="{P2}"/><path d="M26 14 L46 4 L38 24 L33 18 Z" fill="#f6f0e2"/>',-6,
 f'<path d="M4 16 h4 l-4 4 M10 16 h4 l-8 8 M34 26 v4 l-4 4" fill="none" stroke="{R}" stroke-width="1.4"/><path d="M33 18 L46 4" stroke="#b0a68e" stroke-width="1"/><path d="M24 12 q-4 -2 -8 0" fill="none" stroke="{L}" stroke-width="1.2" stroke-dasharray="2 2"/>')
Q['store']=wrap(f'<rect x="9" y="4" width="30" height="40" rx="2" fill="#5c5c5c"/><rect x="12" y="8" width="24" height="10" rx="1" fill="#6e6e6e"/><rect x="12" y="20" width="24" height="10" rx="1" fill="#6e6e6e"/><rect x="12" y="32" width="24" height="10" rx="1" fill="#6e6e6e"/>',5,
 f'<rect x="20" y="11" width="8" height="4" rx="1" fill="{P}" stroke="{O}" stroke-width=".8"/><rect x="20" y="23" width="8" height="4" rx="1" fill="{P}" stroke="{O}" stroke-width=".8"/><rect x="20" y="35" width="8" height="4" rx="1" fill="{P}" stroke="{O}" stroke-width=".8"/><path d="M22 13h4M22 25h4M22 37h4" stroke="{R}" stroke-width="1"/><circle cx="24" cy="18" r=".9" fill="{G}" stroke="none"/><circle cx="24" cy="30" r=".9" fill="{G}" stroke="none"/>')
Q['log']=wrap(f'<rect x="8" y="6" width="32" height="37" rx="2" fill="#5a2b20"/><rect x="11" y="6" width="27" height="35" rx="1" fill="{P}"/><path d="M8 6 V43" fill="none" stroke-width="3"/>',-5,
 f'<path d="M15 14h18M15 19h18M15 24h18M15 29h12" stroke="{L}" stroke-width="1.2"/><path d="M15 34h6 l2-3 2 5 2-2h6" fill="none" stroke="{R}" stroke-width="1.3"/><path d="M33 4 v12 l2.5-2 2.5 2 V4" fill="{R}" stroke="{O}" stroke-width="1"/>')
Q['hist']=wrap(f'<path d="M5 12 h13 l3 3 h22 v26 H5 Z" fill="{B}"/><path d="M5 19 H43 V41 H5 Z" fill="#c8975a"/><circle cx="30" cy="27" r="9" fill="#d8ecf2"/><path d="M36 33 l8 8" fill="none" stroke="#6a4224" stroke-width="5"/>',4,
 f'<circle cx="30" cy="27" r="9" fill="none" stroke="{G}" stroke-width="2"/><path d="M26 25h8M26 29h5" stroke="{L}" stroke-width="1.2"/><path d="M24 22 q3-3 6-3" fill="none" stroke="#fff" stroke-width="1.4" opacity=".85"/><path d="M5 19 H43" stroke="#8a5f2c" stroke-width="1.1"/>')
Q['trash']=wrap(f'<path d="M10 16 H38 L35 44 H13 Z" fill="#6e6e6e"/><rect x="7" y="11" width="34" height="6" rx="2" fill="#8a8a8a"/><path d="M14 12 C12 6 20 3 22 8 C24 2 34 4 31 11 Z" fill="{P}"/>',-4,
 f'<path d="M17 21 L18 40 M24 21 V40 M31 21 L30 40" stroke="#4a4a4a" stroke-width="1.4"/><path d="M16 9 l4 2 M24 6 l1 4 M28 7 l-2 3" stroke="{L}" stroke-width="1"/><path d="M36 4 l3-3 M40 8 l4-1" stroke="{R}" stroke-width="1.8"/>')
json.dump(Q,open('noir8.json','w'))
T=json.load(open('noir2.json'))['T']
open('n8.html','w').write('<body style="background:#3a2b20;display:flex;gap:14px;padding:14px">'+''.join(f'<img src="data:image/svg+xml,{urllib.parse.quote(v)}" width="64">' for v in list(Q.values())+[T['explain']])+'</body>')
