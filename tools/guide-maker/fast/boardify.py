# ของ/การ์ดที่ลอยกลางฉาก → วางบน "บอร์ดตั้งพื้น" (กรอบไม้ ขาตั้ง เงา) เก็บเนื้อหาเดิมไว้ทั้งหมด
# ใช้: python3 boardify.py [--dry] [slug ...]   รันซ้ำได้ (ข้ามฉากที่มี data-board / data-restage)
import re, sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seg import split_top
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'guide-panels')
NUM = re.compile(r'\b(x|y|cx|cy|x1|y1|x2|y2|width|height|r|rx|ry)="(-?[\d.]+)"')

def bbox(c):
    """กรอบโดยประมาณของชิ้น (ไม่รองรับ transform ซ้อนลึก — ใช้ translate ชั้นนอกสุด)"""
    tx = ty = 0
    m = re.match(r'<g[^>]*transform="translate\((-?[\d.]+)[ ,]+(-?[\d.]+)\)', c)
    if m: tx, ty = float(m.group(1)), float(m.group(2))
    xs, ys = [], []
    for el in re.finditer(r'<(rect|circle|ellipse|text|path|line)\b([^>]*)>', c):
        tag, a = el.group(1), el.group(2)
        d = {k: float(v) for k, v in NUM.findall(a)}
        if 'scale(' in a or 'rotate(' in a and tag == 'text': pass
        if tag == 'rect':
            x, y = d.get('x', 0), d.get('y', 0); xs += [x, x+d.get('width', 0)]; ys += [y, y+d.get('height', 0)]
        elif tag in ('circle', 'ellipse'):
            r1 = d.get('r', d.get('rx', 0)); r2 = d.get('r', d.get('ry', 0))
            xs += [d.get('cx', 0)-r1, d.get('cx', 0)+r1]; ys += [d.get('cy', 0)-r2, d.get('cy', 0)+r2]
        elif tag == 'text':
            xs += [d.get('x', 0)-12, d.get('x', 0)+12]; ys += [d.get('y', 0)-7, d.get('y', 0)]
        elif tag == 'path':
            pm = re.search(r'd="M(-?[\d.]+)[ ,](-?[\d.]+)', a)
            if pm: xs.append(float(pm.group(1))); ys.append(float(pm.group(2)))
        elif tag == 'line':
            xs += [d.get('x1', 0), d.get('x2', 0)]; ys += [d.get('y1', 0), d.get('y2', 0)]
    if not xs: return None
    return (min(xs)+tx, min(ys)+ty, max(xs)+tx, max(ys)+ty)

def card(c):
    return '<text' in c or bool(re.search(r'<rect[^>]*fill="#(?:f[0-9a-f]{5}|fff|e[89a-f][0-9a-f]{4})"', c))

def board(x0, y0, x1, y1, k):
    x0, y0, x1, y1 = round(x0), round(y0), round(x1), round(y1)
    w, h, cx = x1-x0, y1-y0, (x0+x1)//2
    S = "'+k+'"
    hang = w < 72
    g = '<g data-board="2">'
    if hang:
        g += (f'<path d="M{x0+8} {y0+3}L{cx} {y0-9}L{x1-8} {y0+3}" stroke="#6e4426" stroke-width="1" fill="none"/>'
              f'<circle cx="{cx}" cy="{y0-9}" r="1.8" fill="#8a8f9a"/>')
    elif y1 < 140:
        mid = (y1+146)//2
        g += (f'<ellipse cx="{cx}" cy="147" rx="{w*.52:.0f}" ry="3.4" fill="#000" opacity=".13"/>'
              f'<path d="M{cx} {y0+8}V146" stroke="#6e4426" stroke-width="3" stroke-linecap="round"/>'
              f'<path d="M{x0+16} {y1-4}L{x0+8} 146M{x1-16} {y1-4}L{x1-8} 146" stroke="#a0683a" stroke-width="4.2" stroke-linecap="round"/>'
              f'<path d="M{x0+13} {mid}H{x1-13}" stroke="#8a5530" stroke-width="2"/>'
              f'<ellipse cx="{x0+8}" cy="146.6" rx="3.4" ry="1.3" fill="#5a381e"/><ellipse cx="{x1-8}" cy="146.6" rx="3.4" ry="1.3" fill="#5a381e"/>')
    g += (f'<g filter="url(#wsh{S})"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="5" fill="#8a5530"/></g>'
          f'<rect x="{x0+2}" y="{y0+2}" width="{w-4}" height="{h-4}" rx="4" fill="#b97a45"/>'
          f'<path d="M{x0+5} {y0+2.6}H{x1-5}" stroke="#e8b886" stroke-width="1" opacity=".8"/>'
          f'<rect x="{x0+5}" y="{y0+5}" width="{w-10}" height="{h-10}" rx="2.4" fill="#e9c896"/>'
          f'<rect x="{x0+5}" y="{y0+5}" width="{w-10}" height="{h-10}" rx="2.4" fill="none" stroke="#6e4426" stroke-opacity=".18" stroke-width="2"/>')
    for n in range(max(6, w*h//420)):
        sx = x0+8+((n*37+x0*7) % max(1, w-16)); sy = y0+8+((n*23+y0*5) % max(1, h-16))
        g += f'<circle cx="{sx}" cy="{sy}" r="{.7+(n%3)*.3:.1f}" fill="#b88a52" opacity=".45"/>'
    g += (f'<rect x="{x0+6}" y="{y1-3}" width="{w-12}" height="4" rx="1.4" fill="#8a5530"/>'
          f'<rect x="{x0+14}" y="{y1-5.6}" width="11" height="2.8" rx="1.4" fill="#d9363e"/><rect x="{x0+27}" y="{y1-5.6}" width="11" height="2.8" rx="1.4" fill="#3d7ea6"/>'
          f'<rect x="{x1-24}" y="{y1-6.4}" width="10" height="4" rx="1" fill="#f4f1ea"/><rect x="{x1-24}" y="{y1-6.4}" width="10" height="1.6" fill="#4a4f5a"/>'
          f'<circle cx="{x0+10}" cy="{y0+10}" r="2.3" fill="#e8833a"/><circle cx="{x0+9.3}" cy="{y0+9.3}" r=".8" fill="#fff" opacity=".7"/>'
          f'<circle cx="{x1-10}" cy="{y0+10}" r="2.3" fill="#3d9a6a"/><circle cx="{x1-10.7}" cy="{y0+9.3}" r=".8" fill="#fff" opacity=".7"/></g>')
    return g

OLD = re.compile(r'<g data-board="1">.*?<circle[^>]*/><circle[^>]*/></g>', re.S)
def layouts():
    import json
    m = {}
    G = os.path.join(ROOT, '..', '..', 'server', 'library', 'guides')
    for f in glob.glob(G+'/*.json'):
        try: d = json.load(open(f))
        except Exception: continue
        for st in (d.get('steps') or d.get('sections') or []):
            if isinstance(st, dict) and isinstance(st.get('panel'), dict) and st['panel'].get('scene'):
                m[(os.path.basename(f)[:-5], st['panel']['scene'])] = st['panel'].get('layout') or 'left'
    return m

def free(occ, lo=8, hi=352, minw=56):
    occ = sorted(occ); out = []; cur = lo
    for a, b in occ:
        if a > cur and a-cur >= minw: out.append((cur, min(a, hi)))
        cur = max(cur, b)
    if hi-cur >= minw: out.append((cur, hi))
    return out

def run(dry, only):
    st = {'scene': 0, 'board': 0, 'old': 0}
    LAY = layouts()
    for p in sorted(glob.glob(ROOT+'/*.panels.js')):
        sl = os.path.basename(p)[:-10]
        if only and sl not in only: continue
        s = open(p).read(); o = s
        for m in list(re.finditer(r'\n ([A-Za-z0-9_]+):function\(k\)', s))[::-1]:
            i = m.start(); n = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+n.start() if n else len(s)
            b = s[i:j]
            if 'data-board="1"' in b:
                nb = OLD.sub('', b); st['old'] += b.count('data-board="1"'); s = s[:i]+nb+s[j:]; j = i+len(nb); b = nb
            if 'data-restage' in b or 'data-board' in b: continue
            r = b.find("return '<defs>")
            if r < 0: continue
            le = b.find('\n', r); L0 = b[r+8:le]
            xs = [float(x) for x in re.findall(r"B\(([\d.]+),", b)]
            lay = LAY.get((sl, m.group(1)), 'left')
            occ = [(x-36, x+36) for x in xs] + [{'left': (0, 102), 'right': (258, 360), 'center': (128, 232)}.get(lay, (0, 102))]
            st['scene'] += 1
            ch = split_top(L0); cand = []
            for idx, c in enumerate(ch):
                if not c.startswith('<') or 'width="360"' in c or 'height="180"' in c or c.startswith('<defs') or '.05"' in c: continue
                if re.match(r'<g (class="[^"]*blink|opacity="0?\.0|filter="url\(#wbl)', c): continue
                bb = bbox(c)
                if not bb: continue
                if bb[3] >= 150 and bb[3]-bb[1] > 40: occ.append((bb[0], bb[2]))   # คนแบบอื่น/ของใหญ่ตั้งพื้น
                cand.append((idx, bb))
            ins = []
            for z in free(occ):
                fl = [(idx, bb) for idx, bb in cand if z[0] <= (bb[0]+bb[2])/2 <= z[1] and bb[3] < 136 and bb[1] >= 40 and bb[2]-bb[0] <= 150 and bb[3]-bb[1] <= 80 and bb[2]-bb[0] >= 10]
                if not fl or not any(card(ch[idx]) for idx, _ in fl): continue
                x0 = max(z[0]+2, min(b_[0] for _, b_ in fl)-9); x1 = min(z[1]-2, max(b_[2] for _, b_ in fl)+9)
                y0 = max(58, min(b_[1] for _, b_ in fl)-9); y1 = min(132, max(b_[3] for _, b_ in fl)+10)
                if len(fl) == 1 and (fl[0][1][2]-fl[0][1][0] < 22 or fl[0][1][3]-fl[0][1][1] < 14): continue
                if x1-x0 < 44: cxx = (x0+x1)/2; x0, x1 = max(z[0]+2, cxx-24), min(z[1]-2, cxx+24)
                if y1-y0 < 30: y0 = max(58, y1-32)
                if x1-x0 < 44 or x1-x0 > 190: continue
                ins.append((fl[0][0], board(x0, y0, x1, y1, 'k')))
            if not ins: continue
            for idx, g in sorted(ins, reverse=True): ch.insert(idx, g)
            b2 = b[:r+8] + ''.join(ch) + b[le:]
            s = s[:i] + b2 + s[j:]; st['board'] += len(ins)
        if s != o and not dry: open(p, 'w').write(s)
    print(st)

def rehang():
    B2 = re.compile(r'<g data-board="2">.*?fill="#3d9a6a"/><circle[^>]*/></g>', re.S)
    R = re.compile(r'<rect x="(-?\d+)" y="(-?\d+)" width="(\d+)" height="(\d+)" rx="5" fill="#8a5530"/>')
    n = 0
    for p in sorted(glob.glob(ROOT+'/*.panels.js')):
        s = open(p).read()
        def rep(m):
            global_n = 0
            r = R.search(m.group(0))
            x, y, w, h = map(int, r.groups())
            if w >= 72: return m.group(0)
            return board(x, y, x+w, y+h, 'k')
        s2 = B2.sub(rep, s)
        if s2 != s: open(p, 'w').write(s2); n += 1
    print('rehang files', n)

if __name__ == '__main__':
    if '--rehang' in sys.argv: rehang(); sys.exit()
    a = sys.argv[1:]
    run('--dry' in a, [x for x in a if not x.startswith('--')])
