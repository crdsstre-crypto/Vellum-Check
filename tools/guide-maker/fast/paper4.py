import json
exec(open('paper1.py').read().split("P={}")[0])
R={}
R['scan']=ppr(f'<path d="M7 5 H25 L32 12 V40 H7 Z" fill="{CR}"/><path d="M25 5 V12 H32 Z" fill="#e9d3a6"/><path d="M33 34 L42 43" fill="none" stroke="{BR}" stroke-width="5"/><circle cx="27" cy="28" r="9" fill="#cfe5e0"/>',
 f'<g stroke="{BR}" stroke-width="1.4" opacity=".6"><path d="M11 16h14M11 21h10"/></g><path d="M11 26h8" stroke="{MU}" stroke-width="3"/><circle cx="27" cy="28" r="9" fill="none" stroke="{TE}" stroke-width="2.6"/><path d="M23 24 q3-3 6-2" fill="none" stroke="{C}" stroke-width="1.6"/>',-4)
R['calok']=ppr(f'<rect x="6" y="9" width="36" height="33" rx="3" fill="{CR}"/><rect x="6" y="9" width="36" height="10" rx="3" fill="{CO}"/><rect x="13" y="5" width="4" height="9" rx="2" fill="{BR}"/><rect x="31" y="5" width="4" height="9" rx="2" fill="{BR}"/>',
 f'<path d="M15 30 l6 6 12-12" fill="none" stroke="{TE}" stroke-width="3.6"/>',5)
json.dump(R,open('paper4.json','w'))
