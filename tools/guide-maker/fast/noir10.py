import json,urllib.parse
O='#2a1a10';R='#c0302a';P='#efe0bd';P2='#e3d2ad';L='#8a7458';G='#c99a4a'
def body():
    return (f'<g transform="rotate(-7 50 50)"><rect x="18" y="12" width="52" height="68" rx="2" fill="{P2}" transform="rotate(8 44 46)"/>'
     f'<path d="M14 10 H54 L66 22 V84 H14 Z" fill="{P}"/><path d="M54 10 V22 H66" fill="#d9c79c"/></g>')
def detail():
    return (f'<g transform="rotate(-7 50 50)" stroke-linecap="round"><path d="M20 22 h22" stroke="{O}" stroke-width="2.6"/>'
     f'<g stroke="{L}" stroke-width="1.6"><path d="M20 32h38M20 39h38M20 46h30M20 53h38M20 60h24"/></g>'
     f'<ellipse cx="46" cy="72" rx="14" ry="5" fill="none" stroke="{R}" stroke-width="1.6"/>'
     f'<path d="M22 74 c3-4 6 2 9-1 s5-3 8 0" fill="none" stroke="{O}" stroke-width="1.4"/>'
     f'<circle cx="60" cy="30" r="9" fill="none" stroke="#a0522d" stroke-width="2" opacity=".35"/></g>')
def glass():
    return (f'<path d="M74 70 L92 90" stroke-width="9" stroke-linecap="round"/><circle cx="64" cy="58" r="17" fill="#d8ecf2" fill-opacity=".55"/>')
s=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><g stroke-linejoin="round">'
   '<ellipse cx="52" cy="94" rx="36" ry="4" fill="#000" opacity=".35"/>'
   f'<g stroke="#f3e6c8" stroke-width="7" fill="#f3e6c8">{body()}{glass()}</g>'
   f'<g stroke="{O}" stroke-width="2">{body()}</g>{detail()}'
   f'<path d="M74 70 L92 90" stroke="{O}" stroke-width="10" stroke-linecap="round"/><path d="M74 70 L92 90" stroke="#7a4a26" stroke-width="7" stroke-linecap="round"/>'
   f'<circle cx="64" cy="58" r="17" fill="#d8ecf2" fill-opacity=".55" stroke="{O}" stroke-width="2"/>'
   f'<g fill="none" stroke="{R}" stroke-width="1.3" stroke-linecap="round"><path d="M57 61 c0-5 3-8 7-8 s7 3 7 7"/><path d="M59.5 63.5 c0-4 2-6 4.5-6 s4.5 2 4.5 5"/><path d="M62 66 c0-3 1-4 2-4 s2 1.5 2 3.5"/><path d="M55 57 c2-5 5-7 9-7"/></g>'
   f'<circle cx="64" cy="58" r="17" fill="none" stroke="{G}" stroke-width="3.2"/><path d="M53 50 q4-5 10-6" fill="none" stroke="#fff" stroke-width="2" opacity=".85"/>'
   f'<line x1="33" y1="12" x2="35" y2="20" stroke="#555" stroke-width="1.6"/><circle cx="33" cy="10" r="6" fill="{R}" stroke="{O}" stroke-width="1.4"/><circle cx="31" cy="8" r="1.8" fill="#fff" opacity=".7"/>'
   '</g></svg>')
json.dump({'scene':s},open('noir10.json','w'))
open('n10.html','w').write('<body style="background:#e9dcbc;padding:14px"><img src="data:image/svg+xml,'+urllib.parse.quote(s)+'" width="160"></body>')
