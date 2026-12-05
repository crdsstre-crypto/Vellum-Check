import re,os,glob,sys,json
sys.path.insert(0,'.')
from seg import split_top
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','public','guide-panels'); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fast'))
res=[]
for p in glob.glob(ROOT+'/*.panels.js'):
  slug=os.path.basename(p)[:-10]; s=open(p).read()
  for m in re.finditer(r'\n ([A-Za-z0-9_]+):function\(k\)',s):
    name=m.group(1); i=m.start(); n=re.search(r'\n [A-Za-z0-9_]+:function\(k\)',s[i+5:]); j=i+5+n.start() if n else len(s)
    b=s[i:j]
    if 'data-restage' in b or name.startswith('card'): continue
    r=b.find("return '<defs>")
    if r<0: continue
    seg=b[r+8:]; e=seg.find("';}"); L0=re.sub(r"'\+\s*\n\s*'",'',seg[:e])
    cnt=0; size=0
    for c in split_top(L0):
      if not c.startswith('<') or re.search(r"'\+(?:B|W|M)\(",c) or 'width="360"' in c or c.startswith('<defs'): continue
      mm=re.search(r'translate\((-?[\d.]+)|(?:x|cx|x1)="(-?[\d.]+)"|d="M(-?[\d.]+)',c)
      if mm:
        x=float([g for g in mm.groups() if g][0])
        if 92<=x<=288: cnt+=1; size+=len(c)
    res.append((size,cnt,slug,name))
res.sort()
json.dump(res,open('/tmp/scores.json','w'))
print(len(res)); [print(r) for r in res[:40]]
