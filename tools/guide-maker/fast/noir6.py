import json,urllib.parse
exec(open('noir.py').read().split("S={}")[0])
R='#c0302a'; P='#efe0bd'; G='#c99a4a'; W='#7a5232'
M={}
M['mic']=wrap(f'<path d="M24 34 V42" fill="none" stroke="#5c5c5c" stroke-width="3"/><rect x="13" y="41" width="22" height="4" rx="2" fill="#4a4a4a"/><path d="M10 22 C10 33 38 33 38 22" fill="none" stroke="#8a8a8a" stroke-width="2.6"/><rect x="15" y="4" width="18" height="27" rx="9" fill="#c0c0c0"/>',-8,
 f'<g stroke="#6b6b6b" stroke-width="1.1"><path d="M17 11h14M16 15h16M16 19h16M16 23h16M17 27h14"/></g><rect x="15" y="17" width="18" height="4" fill="{R}" stroke="{O}" stroke-width="1"/><path d="M19 8 q3-3 6-3" fill="none" stroke="#fff" stroke-width="1.6" opacity=".8"/><path d="M40 8 q4 3 3 8 M43 4 q7 5 5 13" fill="none" stroke="{G}" stroke-width="1.6"/>')
json.dump(M,open('noir6.json','w'))
