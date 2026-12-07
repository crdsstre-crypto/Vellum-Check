import json
exec(open('noir.py').read().split("S={}")[0])
R='#c0302a'; P='#efe0bd'; P2='#e3d2ad'; L='#8a7458'
X={}
X['redact']=wrap(f'<path d="M9 5 H29 L37 13 V43 H9 Z" fill="{P}"/><path d="M29 5 V13 H37" fill="{P2}"/>',-5,
 f'<rect x="13" y="17" width="18" height="4" fill="#1b140f" stroke="none"/><path d="M13 25h7" stroke="{L}" stroke-width="1.3"/><rect x="22" y="23.5" width="10" height="4" fill="#1b140f" stroke="none"/><rect x="13" y="30" width="14" height="4" fill="#1b140f" stroke="none"/><g transform="rotate(-14 30 38)"><rect x="20" y="34" width="20" height="8" rx="1" fill="none" stroke="{R}" stroke-width="1.8"/><path d="M23 38h14" stroke="{R}" stroke-width="1.4"/></g>')
json.dump(X,open('noir9.json','w'))
