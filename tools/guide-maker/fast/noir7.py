import json
exec(open('noir.py').read().split("S={}")[0])
R='#c0302a'; P='#efe0bd'; G='#c99a4a'; W='#7a5232'; B='#b8874a'
D={}
D['compact']=wrap(f'<rect x="6" y="28" width="36" height="12" rx="1.5" fill="{B}"/><rect x="8" y="18" width="34" height="11" rx="1.5" fill="#c8975a"/><rect x="10" y="8" width="32" height="11" rx="1.5" fill="#d9ad6e"/>',-4,
 f'<g stroke="#7a5420" stroke-width="1.2"><path d="M10 34h10M12 23h10M14 13h10"/></g><rect x="30" y="31" width="8" height="5" rx="1" fill="{P}" stroke="{O}" stroke-width=".9"/><rect x="31" y="21" width="8" height="5" rx="1" fill="{P}" stroke="{O}" stroke-width=".9"/><rect x="32" y="11" width="8" height="5" rx="1" fill="{R}" stroke="{O}" stroke-width=".9"/>')
D['calm']=wrap(f'<path d="M24 4 C21 4 20 7 22 9" fill="none" stroke-width="2.4"/><rect x="21" y="7" width="6" height="5" rx="1.5" fill="#a87a32"/><circle cx="24" cy="27" r="16" fill="{G}"/><circle cx="24" cy="27" r="12" fill="#f3e6c8"/>',8,
 f'<g stroke="{O}" stroke-width="1.2"><path d="M24 17v2M24 35v2M14 27h2M32 27h2"/></g><path d="M24 27 V20 M24 27 l5 3" stroke="{O}" stroke-width="1.8"/><circle cx="24" cy="27" r="1.6" fill="{R}" stroke="none"/><path d="M13 18 q3-5 8-6" fill="none" stroke="#fff3cf" stroke-width="1.6" opacity=".8"/><text x="38" y="12" font-size="8" font-weight="900" fill="{R}" font-family="serif" stroke="none">z</text>')
D['sfx']=wrap(f'<rect x="6" y="32" width="22" height="11" rx="1.5" fill="{W}"/><path d="M17 32 V26" fill="none" stroke="#a87a32" stroke-width="2.6"/><path d="M15 27 L30 6 C36 6 44 12 44 20 Z" fill="{G}"/>',-6,
 f'<path d="M20 22 L33 9 M22 24 L39 14" stroke="#a87a32" stroke-width="1.2"/><ellipse cx="17" cy="37" rx="7" ry="2.4" fill="#2a1d14" stroke="none"/><circle cx="17" cy="37" r="1" fill="{R}" stroke="none"/><path d="M40 28 q4 2 3 6 M38 33 q3 1 2 4" fill="none" stroke="{R}" stroke-width="1.6"/>')
json.dump(D,open('noir7.json','w'))
import urllib.parse
open('n7.html','w').write('<body style="background:#3a2b20;display:flex;gap:14px;padding:14px">'+''.join(f'<img src="data:image/svg+xml,{urllib.parse.quote(v)}" width="72">' for v in D.values())+'</body>')
