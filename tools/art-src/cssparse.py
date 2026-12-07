import re,sys,json
def rules(s):
    """top-level chunks: (prelude, full_text). comments kept as separate chunks."""
    out=[];i=0;n=len(s)
    while i<n:
        if s.startswith('/*',i):
            j=s.index('*/',i)+2;out.append(('/*',s[i:j]));i=j;continue
        if s[i].isspace():
            j=i
            while j<n and s[j].isspace(): j+=1
            out.append(('ws',s[i:j]));i=j;continue
        # read prelude to { or ;
        j=i;q=None
        while j<n:
            c=s[j]
            if q:
                if c=='\\': j+=2;continue
                if c==q: q=None
            elif c in '"\'': q=c
            elif c=='{' or c==';': break
            j+=1
        pre=s[i:j]
        if j<n and s[j]==';':
            out.append((pre.strip(),s[i:j+1]));i=j+1;continue
        d=0;k=j;q=None
        while k<n:
            c=s[k]
            if q:
                if c=='\\': k+=2;continue
                if c==q: q=None
            elif c in '"\'': q=c
            elif s.startswith('/*',k): k=s.index('*/',k)+2;continue
            elif c=='{': d+=1
            elif c=='}':
                d-=1
                if d==0: break
            k+=1
        out.append((pre.strip(),s[i:k+1]));i=k+1
    return out
TH=re.compile(r'html(?:\.[\w-]+)*\[data-htheme=(?:"|\\")?(\w+)')
def theme_of(pre,full):
    if pre.startswith('@media') or pre.startswith('@supports'):
        inner=full[full.index('{')+1:-1]
        ts=set()
        for p,f in rules(inner):
            if p in('ws','/*'): continue
            t=theme_of(p,f)
            if t is None: return None
            ts.add(t)
        return ts.pop() if len(ts)==1 else None
    if pre.startswith('@'): return None
    sels=[x for x in re.split(r',(?![^()]*\))',pre) if x.strip()]
    ts=set()
    for sel in sels:
        m=TH.findall(sel)
        if not m or ':not([data-htheme' in sel: return None
        if len(set(m))!=1: return None
        ts.add(m[0])
    return ts.pop() if len(ts)==1 else None
if __name__=='__main__':
    s=open(sys.argv[1]).read()
    R=rules(s);tot={}
    for p,f in R:
        if p in('ws','/*'): continue
        t=theme_of(p,f) or '_shared'
        tot[t]=tot.get(t,0)+len(f.encode())
    for k,v in sorted(tot.items(),key=lambda x:-x[1]): print(k, v//1024,'KB')
