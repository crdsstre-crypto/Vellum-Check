import re
def split_top(s):
    """split SVG/JS string content into top-level chunks: JS expr '+...+' and balanced elements"""
    out=[];i=0;n=len(s)
    while i<n:
        if s.startswith("'+",i):
            j=s.find("+'",i+2)
            if j<0: out.append(s[i:]);break
            out.append(s[i:j+2]);i=j+2;continue
        if s[i]=='<':
            m=re.match(r'<(\w+)',s[i:])
            if not m: out.append(s[i]);i+=1;continue
            tag=m.group(1); end=s.find('>',i)
            if s[end-1]=='/': out.append(s[i:end+1]);i=end+1;continue
            depth=0;j=i
            while j<n:
                mo=re.compile(r'<(/?)'+tag+r'\b[^>]*?(/?)>').search(s,j)
                if not mo: j=n;break
                if mo.group(1): depth-=1
                elif not mo.group(2): depth+=1
                j=mo.end()
                if depth==0: break
            out.append(s[i:j]);i=j;continue
        j=s.find('<',i); j=n if j<0 else j
        k=s.find("'+",i); 
        if 0<=k<j: j=k
        out.append(s[i:j]);i=j
    return out
def scene(path,name):
    s=open(path).read()
    i=s.find('\n '+name+':function(k)'); j=s.find('\n ',i+5)
    m=re.search(r'\n [A-Za-z0-9_]+:function\(k\)',s[i+5:]); j=i+5+m.start() if m else len(s)
    return s,i,j
