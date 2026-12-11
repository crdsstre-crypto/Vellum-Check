import sys,re,json,os
sys.path.insert(0,'/tmp/rv')
from fx import G
PAT=re.compile(r'ปรับ(?=\s*(?:≤|ไม่เกิน|\+|วันละ|รายวัน|\d))')
def fixclause(t):
  parts=re.split(r'(·|\||;|\n)',t)
  out=[]
  for p in parts:
    if 'คุก' in p or 'พินัย' in p: out.append(p)
    else: out.append(PAT.sub('พินัย',p.replace('ปรับไม่เกิน','ค่าปรับเป็นพินัยไม่เกิน')))
  return ''.join(out)
dry='-n' in sys.argv
for s in [a for a in sys.argv[1:] if not a.startswith('-')]:
  g=G(s); d=g.g; ch=[]
  def f(t):
    n=fixclause(t)
    if n!=t: ch.append((t[:90],n[:90]))
    return n
  d['cardText']=f(d['cardText'])
  d['summary']=[f(x) for x in d['summary']]
  for r in d['redFlags']: r['text']=f(r['text']); r['note']=f(r['note'])
  for se in d['sections']:
    if se.get('panel',{}).get('say'): se['panel']['say']=f(se['panel']['say'])
    if '--items' in sys.argv:
      for it in se['items']:
        if 'พินัย' not in it['a']: it['a']=f(it['a'])
  pf=f'/home/claude/vellum-check/public/guide-panels/{s}.panels.js'
  if os.path.exists(pf):
    t=open(pf).read()
    n=re.sub(r'>([^<>]*)<',lambda m:'>'+(PAT.sub('พินัย',m.group(1)) if 'คุก' not in m.group(1) and 'พินัย' not in m.group(1) else m.group(1))+'<',t)
    if n!=t:
      for a,b in zip(re.findall(r'>([^<>]*)<',t),re.findall(r'>([^<>]*)<',n)):
        if a!=b: ch.append(('SVG '+a,b))
      if not dry: open(pf,'w').write(n)
  for a,b in ch: print(s,'|',a,'=>',b)
  if not dry: g.save()
