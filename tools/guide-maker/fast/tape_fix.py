import re,glob,sys,collections
SRC=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','public','guide-panels')
G=re.compile(r'''<g filter="url\(#wsh'\+k\+'\)">(<rect x="(-?[\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"(?: rx="[\d.]+")?(?: ry="[\d.]+")? fill="(#[0-9a-fA-F]{3,6})"[^>]*/>|<path d="M(-?[\d.]+) ([\d.]+)h([\d.]+)l7 7v([\d.]+)h-[\d.]+z" fill="(#[0-9a-fA-F]{3,6})"/>)</g>''')
RECT=re.compile(r'<rect x="(-?[\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"')
PH=re.compile(r'd="M(-?[\d.]+) ([\d.]+)[hH]([\d.]+)')
def lum(h):
    h=h[1:]; h=''.join(ch*2 for ch in h) if len(h)==3 else h
    r,g,b=(int(h[i:i+2],16)/255 for i in (0,2,4)); return .3*r+.59*g+.11*b
TAPES=['#f6e3a0','#cfe6f5','#f7cfd8','#d6efd0']
st=collections.Counter()
dry='--dry' in sys.argv
for p in sorted(glob.glob(SRC+'/*.panels.js')):
    s=open(p).read(); o=s
    parts=re.split(r'(\n [A-Za-z0-9_]+:function\(k\))',s)
    for pi in range(2,len(parts),2):
        body=parts[pi]
        if 'data-tape' in body: continue
        surf=[(float(a),float(b),float(w)) for a,b,w,h in RECT.findall(body)]+[(float(a),float(b),float(w)) for a,b,w in PH.findall(body)]
        n=[0]
        def rep(m):
            if m.group(2) is not None:
                x,y,w,h,f=float(m.group(2)),float(m.group(3)),float(m.group(4)),float(m.group(5)),m.group(6)
            else:
                x,y,w,f=float(m.group(7)),float(m.group(8)),float(m.group(9))+7,m.group(11); h=float(m.group(10))+7
            st['cand']+=1
            if lum(f)<.86 or not(22<=w<=170 and 12<=h<=110) or y<14 or y+h>138: return m.group(0)
            bt=y+h; cx=x+w/2
            if any(sx<=cx<=sx+sw and bt-3<=sy<=bt+6 and sw<w*3+60 for sx,sy,sw in surf if (sx,sy,sw)!=(x,y,w)): st['onsurf']+=1; return m.group(0)
            n[0]+=1; st['tape']+=1
            t=TAPES[(int(x)+int(y))%4]; r=-5 if int(x)%2 else 4
            tw=min(16,w*.36)
            return m.group(0)+'<rect data-tape="1" x="%.1f" y="%.1f" width="%.1f" height="6" rx="1" fill="%s" opacity=".9" transform="rotate(%d %.1f %.1f)"/>'%(cx-tw/2,y-3,tw,t,r,cx,y)
        body=G.sub(rep,body); parts[pi]=body
    s=''.join(parts)
    if s!=o:
        st['files']+=1
        if not dry: open(p,'w').write(s)
print(st)
