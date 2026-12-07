import json,urllib.parse
exec(open('paper1.py').read().split("P={}")[0])
A={}
A['shop']=ppr(f'<path d="M15 14 C15 5 29 5 29 14" fill="none" stroke="{BR}" stroke-width="2.4"/><path d="M8 14 H36 L39 42 H5 Z" fill="{CO}"/><path d="M30 26 h11 l3 5 -3 5 h-11 z" fill="{MU}"/>',
 f'<circle cx="15" cy="18" r="1.6" fill="{C}"/><circle cx="29" cy="18" r="1.6" fill="{C}"/><path d="M12 32 q10 5 16 0" fill="none" stroke="{C}" stroke-width="1.4" stroke-dasharray="2 2"/><circle cx="40.5" cy="31" r="1.2" fill="{BR}"/>',-5)
A['hist']=ppr(f'<rect x="11" y="5" width="26" height="5" rx="2" fill="{TE}"/><rect x="11" y="38" width="26" height="5" rx="2" fill="{TE}"/><path d="M14 10 C14 19 21 21 21 24 C21 27 14 29 14 38 H34 C34 29 27 27 27 24 C27 21 34 19 34 10 Z" fill="{CR}"/><path d="M17 13 C18 18 23 19 24 22 C25 19 30 18 31 13 Z M16 37 C18 32 22 30 24 29 C26 30 30 32 32 37 Z" fill="{MU}"/>',
 f'<path d="M24 23v6" stroke="{MU}" stroke-width="1.3"/>',7)
A['bell']=ppr(f'<path d="M9 36 C11 32 11 26 12 21 C13 14 18 10 24 10 C30 10 35 14 36 21 C37 26 37 32 39 36 Z" fill="{MU}"/><circle cx="24" cy="40" r="4" fill="{CO}"/><circle cx="24" cy="8" r="3" fill="{CO}"/>',
 f'<path d="M15 30 C15 22 18 16 23 15" fill="none" stroke="{C}" stroke-width="1.8" opacity=".8"/><path d="M11 36h26" stroke="{BR}" stroke-width="1.2" opacity=".5"/><path d="M40 10 l3-3 M43 16h4" stroke="{CO}" stroke-width="2"/>',-8)
A['flag']=ppr(f'<rect x="9" y="5" width="4" height="38" rx="2" fill="{BR}"/><path d="M13 7 C21 3 27 11 35 7 L41 7 L36 15 L41 23 C33 20 27 27 19 23 L13 23 Z" fill="{CO}"/><ellipse cx="11" cy="43" rx="7" ry="2.5" fill="{TE}"/>',
 f'<path d="M17 12 C22 9 26 15 31 12" fill="none" stroke="{C}" stroke-width="1.4" stroke-dasharray="2 2"/><circle cx="11" cy="5" r="2.4" fill="{MU}"/>',4)
A['contact']=ppr(f'<path d="M5 9 H37 V30 H18 L10 37 V30 H5 Z" fill="{TE}"/><path d="M20 20 H43 V38 H39 V43 L33 38 H20 Z" fill="{MU}"/>',
 f'<g stroke="{C}" stroke-width="1.6"><path d="M10 16h20M10 22h12"/></g><circle cx="26" cy="29" r="1.6" fill="{BR}"/><circle cx="31.5" cy="29" r="1.6" fill="{BR}"/><circle cx="37" cy="29" r="1.6" fill="{BR}"/>',-4)
A['idcard']=ppr(f'<rect x="5" y="11" width="38" height="28" rx="3" fill="{CR}"/><rect x="5" y="11" width="38" height="7" rx="3" fill="{CO}"/><rect x="9" y="21" width="12" height="14" rx="2" fill="{MU}"/><rect x="19" y="6" width="10" height="8" rx="2" fill="{TE}"/>',
 f'<circle cx="15" cy="26" r="2.6" fill="{C}"/><path d="M11 34 c0-4 8-4 8 0" fill="{C}"/><g stroke="{BR}" stroke-width="1.4" opacity=".6"><path d="M25 24h13M25 29h13M25 34h8"/></g>',-5)
A['display']=ppr(f'<path d="M24 5 C36 5 44 13 43 23 C42 30 35 28 32 31 C29 34 33 40 27 42 C14 45 5 35 5 24 C5 13 13 5 24 5 Z" fill="{CR}"/>',
 f'<circle cx="15" cy="17" r="3.6" fill="{CO}"/><circle cx="25" cy="12" r="3.6" fill="{MU}"/><circle cx="34" cy="17" r="3.6" fill="{TE}"/><circle cx="13" cy="28" r="3.6" fill="{PI}"/><circle cx="21" cy="35" r="3" fill="{BR}" opacity=".7"/>',8)
A['shield']=ppr(f'<path d="M24 4 L40 10 V24 C40 34 32 40 24 44 C16 40 8 34 8 24 V10 Z" fill="{TE}"/><path d="M24 9 L35 13 V24 C35 31 30 36 24 39 Z" fill="#5aa79a"/>',
 f'<path d="M17 24 l5 5 9-10" fill="none" stroke="{C}" stroke-width="3"/>',0)
A['lock']=ppr(f'<path d="M15 21 V15 C15 6 33 6 33 15 V21" fill="none" stroke="{BR}" stroke-width="3.6"/><rect x="9" y="20" width="30" height="23" rx="4" fill="{MU}"/>',
 f'<circle cx="24" cy="29" r="3.2" fill="{BR}"/><path d="M24 31v5" stroke="{BR}" stroke-width="2.6"/><path d="M13 25h8" stroke="{C}" stroke-width="1.6" opacity=".8"/><path d="M12 39h24" stroke="{C}" stroke-width="1" stroke-dasharray="2 2"/>',-6)
A['terms']=ppr(f'<rect x="6" y="9" width="26" height="33" rx="2" fill="{CR}" transform="rotate(-5 19 25)"/><path d="M44 4 C35 9 30 17 28 30 L31 31 C34 20 39 12 46 7 Z" fill="{PI}"/>',
 f'<g stroke="{BR}" stroke-width="1.4" opacity=".6" transform="rotate(-5 19 25)"><path d="M11 17h16M11 22h16M11 27h11"/></g><path d="M11 34 c3-3 5 2 8-1 s4-2 6 0" fill="none" stroke="{CO}" stroke-width="1.6" transform="rotate(-5 19 25)"/><path d="M28 30 l1 5 2-4" fill="{BR}"/>',0)
A['key']=ppr(f'<circle cx="15" cy="16" r="10" fill="{MU}"/><path d="M21 22 L39 40 L42 37 L39.5 34.5 L41.5 32.5 L39 30 L37 32 L28 23 Z" fill="{MU}"/><rect x="5" y="30" width="11" height="12" rx="2" fill="{CO}" transform="rotate(-8 10 36)"/>',
 f'<circle cx="15" cy="16" r="3.8" fill="{C}"/><path d="M9 11 q3-4 8-4" fill="none" stroke="{C}" stroke-width="1.6" opacity=".8"/><circle cx="10" cy="33" r="1.2" fill="{C}"/>',-8)
A['door']=ppr(f'<rect x="8" y="5" width="26" height="38" rx="2" fill="{BR}"/><path d="M8 5 L26 9 V45 L8 43 Z" fill="{CO}"/><path d="M30 24 h12 m-4-4 4 4-4 4" fill="none" stroke="{TE}" stroke-width="3.4"/>',
 f'<circle cx="22" cy="27" r="1.8" fill="{MU}"/><path d="M12 13 L22 15 V23 L12 22 Z M12 28 L22 29 V38 L12 38 Z" fill="none" stroke="{C}" stroke-width="1.1" opacity=".7"/>',3)
json.dump(A,open('paper2.json','w'))
open('p2.html','w').write('<body style="background:#e9d9b4;display:flex;flex-wrap:wrap;gap:14px;padding:14px;width:560px">'+''.join(f'<img src="data:image/svg+xml,{urllib.parse.quote(v)}" width="64">' for v in A.values())+'</body>')
