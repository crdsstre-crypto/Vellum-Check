"""ของบนโต๊ะที่ยื่นเลยขอบโต๊ะ (>6px) → เลื่อนเข้ามาอยู่บนโต๊ะ · รันซ้ำได้ (data-oh) · รันหลัง restage"""
"""ของบนโต๊ะที่ลอยเหนือโต๊ะ (ฉาก restage) → เลื่อนลงให้แตะโต๊ะพอดี
วิธี: รันสูตรใน restage.py ใหม่แบบดักการเรียกฟังก์ชันชั้นแรก (โต๊ะ teaktable/counter + ของ) วัดกรอบจริงด้วยเบราว์เซอร์ (getBBox)
แล้วห่อของชิ้นนั้นในไฟล์ panels ด้วย <g data-ff transform=translate(0 d)> · ไม่ redo ฉาก (พื้นหลังไม่เปลี่ยน) · รันซ้ำได้
ใช้: python3 float_fix.py [--dry]"""
import os, sys, re, json, glob, functools, types
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import restage as R
ROOT = R.ROOT
STAND_OFF = bool(os.environ.get('NOSTAND'))
WALL = re.compile(r'clock|wall|poster|frame|board|map|win|flag|lantern|rack|cctv|exit|shelf|cal|sign|banner|light|lamp|bulb|curtain|awning|neon|tv|screen|fan|arrow|cloud|sun|moon|star|bubble|ceiling|hang|bird|plane|drone|smoke|steam|spark|heart|tick|cross|check|question|bang|zz|note|speech|chat|icon|badge|logo|qr|bar|chart|graph|dial')
SKIP = {'BG', 'big', 'sign2', 'signpost', 'shadow', 'esc', 'run', 'teaktable', 'counter', 'BOTTLES'}
depth = [0]; calls = []
def wrap(name, f):
    @functools.wraps(f)
    def w(*a, **k):
        depth[0] += 1
        try: out = f(*a, **k)
        finally: depth[0] -= 1
        if depth[0] == 0 and isinstance(out, str): calls.append((name, a, k, out))
        return out
    return w
for n, v in list(vars(R).items()):
    if isinstance(v, types.FunctionType) and not n.startswith('__') and n not in ('esc', 'run', 'wrap'):
        setattr(R, n, wrap(n, v))
# สูตรใช้ชื่อฟังก์ชันจาก globals ของ restage → ห่อแล้วมีผล
jobs = []; seen = set()
for slug, name, z, fn in R.RECIPES:
    if (slug, name) in seen: continue
    seen.add((slug, name))
    p = os.path.join(ROOT, slug + '.panels.js')
    if not os.path.exists(p): continue
    calls.clear(); R.CUR = (slug, name)
    try: fn()
    except Exception: continue
    jobs.append((slug, name, list(calls)))

from playwright.sync_api import sync_playwright
uniq = sorted({out for _, _, cs in jobs for nm, a, k, out in cs if nm not in ('BG',)})
bb = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page()
    pg.set_content('<svg id="s" xmlns="http://www.w3.org/2000/svg" width="360" height="180"></svg>')
    for i in range(0, len(uniq), 300):
        ch = uniq[i:i+300]
        res = pg.evaluate("""(arr)=>{const s=document.getElementById('s');return arr.map(t=>{s.innerHTML='<g>'+t.replace(/'\\+k\\+'/g,'')+'</g>';try{const r=s.firstChild.getBBox();return [r.x,r.y,r.width,r.height]}catch(e){return null}})}""", ch)
        for t, r in zip(ch, res): bb[t] = r
    b.close()

out=[]
for slug, name, cs in jobs:
    tables=[]
    for nm,a,k,o in cs:
        if nm=='teaktable':
            x=a[0]; y=a[1] if len(a)>1 else k.get('y',146); w=a[2] if len(a)>2 else k.get('w',60)
            tables.append((x-w/2,x+w/2,y-30))
    if not tables: continue
    for nm,a,k,o in cs:
        if nm in SKIP or nm in ('label','sign2','signpost','shadow'): continue
        r=bb.get(o)
        if not r or r[2]<=0: continue
        x0,y0,w,h=r; bot=y0+h
        for tx0,tx1,top in tables:
            if abs(bot-top)<=4 and (x0<tx1 and x0+w>tx0):
                ov=max(tx0-x0,(x0+w)-tx1)
                if ov>6 and w<tx1-tx0+30:
                    dx = (tx0-x0+2) if (tx0-x0)>((x0+w)-tx1) else -((x0+w)-tx1+2)
                    out.append((slug,name,nm,round(ov),round(x0),round(w),tx0,tx1,o,dx))

from collections import defaultdict
per=defaultdict(list)
for r in out: per[(r[0],r[1])].append(r)
n=0
for (slug,name),lst in per.items():
    p=os.path.join(ROOT,slug+'.panels.js'); t=open(p).read()
    i=t.find('\n '+name+':function(k)'); m=re.search(r'\n [A-Za-z0-9_]+:function\(k\)',t[i+5:]); j=i+5+m.start() if m else len(t)
    blk=t[i:j]
    if 'data-oh' in blk: continue
    for r in lst:
        e=R.esc(r[8])
        if blk.count(e)!=1: continue
        blk=blk.replace(e,f'<g data-oh="1" transform="translate({r[9]:.1f} 0)">{e}</g>'); n+=1
    t=t[:i]+blk+t[j:]; open(p,'w').write(t)
print('shifted',n,'of',len(out))
