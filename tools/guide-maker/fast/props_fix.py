import re,glob,sys,collections,os
SRC=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('-') else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','public','guide-panels')
dry='--dry' in sys.argv
st=collections.Counter()
PAWN=re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)" fill="(#[0-9a-fA-F]{3,6})"/><path d="M([\d.]+) ([\d.]+)q([\d.]+)-([\d.]+) ([\d.]+) 0z" fill="(#[0-9a-fA-F]{3,6})"/>')
HAIR=['#3a2a20','#2a2028','#5a3a24','#1e1a1c']
def f(v): return ('%.1f'%v).rstrip('0').rstrip('.')
def pawn(m):
    hx,hy,r=map(float,m.group(1,2,3)); sk=m.group(4)
    bx,by,_,bh,bw=map(float,m.group(5,6,7,8,9)); c=m.group(10)
    s=r/6; cx=bx+bw/2; hw=bw/2; top=hy+r*.9
    hair=HAIR[int(hx+hy)%4]
    g='<g data-mini="1">'
    g+='<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#000" opacity=".13"/>'%(f(cx),f(by),f(hw*1.15),f(1.8*s))
    # arms
    g+='<path d="M%s %sq%s %s %s %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"/>'%(f(cx-hw*.62),f(top+3*s),f(-3*s),f(4*s),f(-2.6*s),f(9*s),c,f(3.2*s))
    g+='<path d="M%s %sq%s %s %s %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"/>'%(f(cx+hw*.62),f(top+3*s),f(3*s),f(4*s),f(2.6*s),f(9*s),c,f(3.2*s))
    g+='<circle cx="%s" cy="%s" r="%s" fill="%s"/><circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(f(cx-hw*.62-2.6*s),f(top+12.4*s),f(1.7*s),sk,f(cx+hw*.62+2.6*s),f(top+12.4*s),f(1.7*s),sk)
    # body (rounded torso + legs)
    g+='<path d="M%s %sv%sq0-%s %s-%sq%s 0 %s %sv%sz" fill="%s"/>'%(f(cx-hw*.7),f(by-2.4*s),f(-(by-2.4*s-top-4*s)),f(4*s),f(hw*.7),f(4*s),f(hw*.7),f(hw*.7),f(4*s),f(by-2.4*s-top-4*s),c)
    g+='<path d="M%s %sv%sM%s %sv%s" stroke="#4a3a34" stroke-width="%s" stroke-linecap="round"/>'%(f(cx-hw*.3),f(by-2.6*s),f(2.2*s),f(cx+hw*.3),f(by-2.6*s),f(2.2*s),f(2.2*s))
    # head
    g+='<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(f(hx),f(hy),f(r),sk)
    g+='<path d="M%s %sq%s-%s %s 0q-%s-%s-%s-%sq-%s 0-%s %sz" fill="%s"/>'%(f(hx-r),f(hy-.6*s),f(r),f(r*1.25),f(2*r),f(1.4*s),f(2.2*s),f(r*.9),f(1.6*s),f(r*.5),f(r*.7),f(2.4*s),hair)
    g+='<circle cx="%s" cy="%s" r="%s" fill="#3a2a20"/><circle cx="%s" cy="%s" r="%s" fill="#3a2a20"/>'%(f(hx-2.2*s),f(hy+.8*s),f(.75*s),f(hx+2.2*s),f(hy+.8*s),f(.75*s))
    g+='<path d="M%s %sq%s %s %s 0" stroke="#b0503a" stroke-width="%s" fill="none" stroke-linecap="round"/>'%(f(hx-1.4*s),f(hy+3*s),f(1.4*s),f(1.3*s),f(2.8*s),f(.7*s))
    g+='<circle cx="%s" cy="%s" r="%s" fill="#f2a0a0" opacity=".5"/><circle cx="%s" cy="%s" r="%s" fill="#f2a0a0" opacity=".5"/>'%(f(hx-3.6*s),f(hy+2.4*s),f(1.1*s),f(hx+3.6*s),f(hy+2.4*s),f(1.1*s))
    st['pawn']+=1
    return g+'</g>'
G=re.compile(r'''(<g filter="url\(#wsh'\+k\+'\)"><rect x="(-?[\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"((?: rx="[\d.]+")?(?: ry="[\d.]+")?) fill="(#[0-9a-fA-F]{3,6})"/></g>)''')
NUM=re.compile(r'(?:x|cx|x1)="(-?[\d.]+)" (?:y|cy|y1)="(-?[\d.]+)"|d="M(-?[\d.]+) (-?[\d.]+)')
def lum(h):
    h=h[1:]; h=''.join(ch*2 for ch in h) if len(h)==3 else h
    r,g,b=(int(h[i:i+2],16)/255 for i in (0,2,4)); return .3*r+.59*g+.11*b
HEADS=['#e07a5f','#3d7ea6','#5a9e6f','#c9a03a','#8a6abf']
def blanks(body):
    out=[];last=0
    for m in G.finditer(body):
        x,y,w,h=map(float,m.group(2,3,4,5)); col=m.group(7)
        if lum(col)<.86 or not(26<=w<=130 and 16<=h<=90) or w/h>5.5: continue
        tail=body[m.end():m.end()+900]
        inside=False
        for n in NUM.finditer(tail):
            a=n.group(1) or n.group(3); b=n.group(2) or n.group(4)
            px,py=float(a),float(b)
            if x-1<=px<=x+w+1 and y-1<=py<=y+h+1: inside=True;break
        if inside or '<text' in tail[:200] and False: continue
        hc=HEADS[int(x+y)%5]; pad=max(4,w*.1)
        add='<rect data-fill="1" x="%s" y="%s" width="%s" height="%s" rx="1.5" fill="%s"/>'%(f(x+pad),f(y+pad*.8),f(w*.45),f(max(3.4,h*.11)),hc)
        ly=y+pad*.8+max(3.4,h*.11)+4.5; i=0
        while ly+2<y+h-pad*.5 and i<5:
            add+='<rect x="%s" y="%s" width="%s" height="1.8" rx=".9" fill="#c8bfae"/>'%(f(x+pad),f(ly),f((w-2*pad)*(1,.82,.62,.9,.5)[i])); ly+=max(4.6,h*.13); i+=1
        out.append((m.end(),add)); st['blank']+=1
    for pos,add in reversed(out): body=body[:pos]+add+body[pos:]
    return body
for p in sorted(glob.glob(SRC+'/*.panels.js')):
    s=open(p).read(); o=s
    parts=re.split(r'(\n [A-Za-z0-9_]+:function\(k\))',s)
    for pi in range(2,len(parts),2):
        b=parts[pi]
        if 'data-fill' not in b: b=blanks(b)
        b=PAWN.sub(pawn,b); parts[pi]=b
    s=''.join(parts)
    if s!=o:
        st['files']+=1
        if not dry: open(p,'w').write(s)
print(st)
