import json,urllib.parse
exec(open('paper1.py').read().split("P={}")[0])
H={}
H['scis']=ppr(f'<path d="M14 9 L34 33 L31 35 Z M34 9 L14 33 L17 35 Z" fill="#9fb8b3"/><circle cx="13" cy="37" r="6.5" fill="{CO}"/><circle cx="35" cy="37" r="6.5" fill="{CO}"/>',
 f'<circle cx="13" cy="37" r="2.8" fill="{C}"/><circle cx="35" cy="37" r="2.8" fill="{C}"/><circle cx="24" cy="21" r="1.8" fill="{BR}"/><path d="M4 12 h6 M38 12h6" stroke="{MU}" stroke-width="1.6" stroke-dasharray="2 2"/>',-10)
H['cal']=ppr(f'<rect x="6" y="9" width="36" height="33" rx="3" fill="{CR}"/><rect x="6" y="9" width="36" height="10" rx="3" fill="{CO}"/><rect x="13" y="5" width="4" height="9" rx="2" fill="{BR}"/><rect x="31" y="5" width="4" height="9" rx="2" fill="{BR}"/>',
 f'<g fill="{TE}"><rect x="11" y="23" width="6" height="5" rx="1"/><rect x="21" y="23" width="6" height="5" rx="1"/><rect x="11" y="32" width="6" height="5" rx="1"/></g><rect x="31" y="23" width="6" height="5" rx="1" fill="{MU}"/><circle cx="34" cy="34.5" r="3.4" fill="none" stroke="{CO}" stroke-width="1.6"/>',-4)
H['all']=ppr(f'<rect x="13" y="7" width="24" height="31" rx="2" fill="{PI}" transform="rotate(9 25 22)"/><rect x="11" y="8" width="24" height="31" rx="2" fill="{MU}" transform="rotate(3 23 23)"/><path d="M9 7 H27 L34 14 V42 H9 Z" fill="{CR}"/><path d="M27 7 V14 H34 Z" fill="#e9d3a6"/>',
 f'<g stroke="{BR}" stroke-width="1.4" opacity=".6"><path d="M13 20h16M13 25h16M13 30h10"/></g><path d="M13 36h12" stroke="{TE}" stroke-width="2.6"/>',-4)
H['done']=ppr(f'<path d="M24 4 l4.5 3.5 5.5-.5 1.5 5.5 5 2.5-1.5 5.5 3 4.5-4 4 .5 5.5-5.5 1.5-2.5 5-5.5-1.5-4.5 3-4-4-5.5.5-1.5-5.5-5-2.5 1.5-5.5-3-4.5 4-4-.5-5.5 5.5-1.5 2.5-5 5.5 1.5z" fill="{TE}"/>',
 f'<circle cx="24" cy="24" r="12" fill="none" stroke="{C}" stroke-width="1.2" stroke-dasharray="2 2"/><path d="M17.5 24.5 l4.5 4.5 9-10" fill="none" stroke="{C}" stroke-width="3.2"/>',6)
H['pin']=ppr(f'<rect x="8" y="18" width="28" height="24" rx="2" fill="{CR}" transform="rotate(-8 22 30)"/><path d="M24 24 L16 41" fill="none" stroke="{BR}" stroke-width="2.4"/><circle cx="28" cy="16" r="10" fill="{CO}"/>',
 f'<path d="M22 12 q3-4 8-3" fill="none" stroke="{C}" stroke-width="2" opacity=".85"/><g stroke="{BR}" stroke-width="1.2" opacity=".5" transform="rotate(-8 22 30)"><path d="M12 31h10M13 36h7"/></g>',0)
TH=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 84"><g stroke-linejoin="round" stroke-linecap="round">'
 f'<rect x="10" y="8" width="46" height="70" rx="3" fill="{SH}" opacity=".35" transform="rotate(5 33 43)"/>'
 f'<rect x="9" y="6" width="46" height="70" rx="3" fill="{PI}" stroke="{C}" stroke-width="3" transform="rotate(4 32 41)"/>'
 f'<g transform="rotate(-3 32 42)"><rect x="7" y="7" width="46" height="70" rx="3" fill="{CR}" stroke="{C}" stroke-width="4"/>'
 f'<rect x="7" y="7" width="46" height="14" rx="3" fill="{TE}"/><path d="M13 14h20" stroke="{C}" stroke-width="2.6"/>'
 f'<g stroke="{BR}" stroke-width="1.6" opacity=".55"><path d="M13 30h34M13 36h34M13 42h26M13 48h34M13 54h20"/></g>'
 f'<path d="M13 36h22" stroke="{MU}" stroke-width="4" opacity=".75"/>'
 f'<g transform="rotate(-12 38 65)"><rect x="25" y="59" width="26" height="12" rx="3" fill="{CO}"/><path d="M31 65 l3 3 6-6" fill="none" stroke="{C}" stroke-width="2"/></g></g>'
 f'<rect x="24" y="1" width="18" height="9" rx="1" fill="{MU}" opacity=".85" transform="rotate(-6 33 5)"/>'
 '</g></svg>')
H['thumb']=TH
json.dump(H,open('paper3.json','w'))
open('p3.html','w').write('<body style="background:#d9c08f;display:flex;gap:14px;padding:14px;align-items:center">'+''.join(f'<img src="data:image/svg+xml,{urllib.parse.quote(v)}" width="{80 if k=="thumb" else 64}">' for k,v in H.items())+'</body>')
