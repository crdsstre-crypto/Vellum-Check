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
print('scenes', len(jobs), file=sys.stderr)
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
def inter(r1, r2):
    w = min(r1[0]+r1[2], r2[0]+r2[2]) - max(r1[0], r2[0]); h = min(r1[1]+r1[3], r2[1]+r2[3]) - max(r1[1], r2[1])
    return max(0, w) * max(0, h)
dry = '--dry' in sys.argv
st = {'moved': 0, 'deleted': 0, 'notfound': 0, 'files': 0}; per = {}; log = []
for slug, name, cs in jobs:
    tables = []
    for nm, a, k, out in cs:
        if nm == 'teaktable':
            x = a[0]; y = a[1] if len(a) > 1 else k.get('y', 146); w = a[2] if len(a) > 2 else k.get('w', 60)
            tables.append((x - w/2, x + w/2, y - 30))
        elif nm == 'counter':
            x0, w = a[0], a[1]; y = a[4] if len(a) > 4 else k.get('y', 112)
            tables.append((x0, x0 + w, y))
    hassign = any(nm in ('sign2', 'signpost') for nm, a, k, out in cs)
    objs = [(nm, out, bb.get(out)) for nm, a, k, out in cs if nm not in ('BG', 'big', 'shadow') and bb.get(out) and bb[out][2] > 0]
    for nm, out, r in objs:
        x0, y0, w, h = r; cx = x0 + w/2; bot = y0 + h
        if nm == 'label':
            if not hassign: continue
            ov = sum(inter(r, r2) for n2, o2, r2 in objs if o2 != out and n2 not in ('sign2', 'signpost', 'label'))
            if ov < 0.25 * w * h: per.setdefault((slug, name), []).append((out, None, nm))
            continue
        if nm in SKIP: continue
        done_ = False
        for tx0, tx1, top in tables:
            if tx0 - 4 <= cx <= tx1 + 4 and top - 34 <= bot <= top - 2.5 and h < 80 and y0 > 30:
                per.setdefault((slug, name), []).append((out, top - bot + 0.6, nm)); done_ = True; break
        if done_ or WALL.search(nm) or STAND_OFF: continue
        over = [top for tx0, tx1, top in tables if tx0 - 4 <= cx <= tx1 + 4]
        if any(top <= bot + 3 for top in over): continue   # วางบน/อยู่หน้าโต๊ะแล้ว
        floor = min(over) if over else 146
        if floor - bot > 6 and h < 90 and w < 120 and y0 > 30 and bot < 140:
            # ของชิ้นอื่นรองรับอยู่แล้วไหม (เช่น วางบนกล่อง)
            sup = any(o2 != out and r2[1] - 3 <= bot <= r2[1] + 8 and r2[0] <= cx <= r2[0] + r2[2] for n2, o2, r2 in objs if n2 not in ('label', 'sign2', 'signpost'))
            if not sup: per.setdefault((slug, name), []).append((out, ('stand', cx, bot, w, floor), nm))
for (slug, name), lst in per.items():
    p = os.path.join(ROOT, slug + '.panels.js'); s = open(p).read(); o = s
    i = s.find('\n ' + name + ':function(k)')
    m = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+m.start() if m else len(s)
    blk = s[i:j]
    if 'data-ff' in blk: continue
    for out, d, nm in lst:
        e = R.esc(out)
        if blk.count(e) != 1: st['notfound'] += 1; continue
        if isinstance(d, tuple):
            _, cx, bot, w, fl = d; pw_ = max(12, min(30, w * .6))
            stand = (f'<ellipse cx="{cx:.1f}" cy="{fl+.5:.1f}" rx="{pw_*.55:.1f}" ry="2.4" fill="#000" opacity=".14"/>'
                     f'<rect x="{cx-pw_*.35:.1f}" y="{fl-3:.1f}" width="{pw_*.7:.1f}" height="3" rx="1.5" fill="#5a6270"/>'
                     f'<rect x="{cx-1.6:.1f}" y="{bot:.1f}" width="3.2" height="{fl-bot-2:.1f}" fill="#7a828e"/>'
                     f'<rect x="{cx-pw_/2:.1f}" y="{bot-.5:.1f}" width="{pw_:.1f}" height="3" rx="1.2" fill="#5a6270"/>')
            blk = blk.replace(e, f'<g data-ff="2">{stand}{e}</g>'); st['stand'] = st.get('stand', 0) + 1; log.append(f'{slug}:{name} {nm} stand'); continue
        if d is None: blk = blk.replace(e, '<g data-ff="0"></g>'); st['deleted'] += 1; log.append(f'{slug}:{name} label-del'); continue
        blk = blk.replace(e, f'<g data-ff="1" transform="translate(0 {d:.1f})">{e}</g>'); st['moved'] += 1; log.append(f'{slug}:{name} {nm} +{d:.1f}')
    s = s[:i] + blk + s[j:]
    if s != o:
        st['files'] += 1
        if not dry: open(p, 'w').write(s)
open('/tmp/float_fix.log', 'w').write('\n'.join(log))
print(st)
