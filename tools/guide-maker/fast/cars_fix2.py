# รถที่วาดเองในแต่ละฉาก (ตัวถัง + ล้อดำสองวง) → รถแบบใหม่จาก vehicles.py ขนาดเท่าเดิม (ล้อตรงตำแหน่งเดิม) — รันซ้ำได้
import re, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vehicles as V
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'guide-panels')
WH = re.compile(r'<circle cx="(-?[\d.]+)" cy="(-?[\d.]+)" r="([\d.]+)" fill="(#[0-9a-fA-F]{3,6})"/>')
BODY = re.compile(r'''(<ellipse cx="(-?[\d.]+)" cy="(-?[\d.]+)" rx="[\d.]+" ry="[\d.]+" fill="#000" opacity="[\d.]+"/>)?<g filter="url\(#wsh'\+k\+'\)">((?:<(?:path|rect)[^>]*/>){1,3})</g>''')
SIMPLE = re.compile(r'<(path|circle|rect|ellipse)\b[^>]*/>')
def dark(h):
    h = h[1:]
    if len(h) == 3: h = ''.join(c*2 for c in h)
    return sum(int(h[i:i+2], 16) for i in (0, 2, 4)) < 210 and h.lower() not in ('000000', '24242c', '25252d')
def first_xy(el):
    m = re.search(r'(?:cx|x)="(-?[\d.]+)"[^>]*?(?:cy|y)="(-?[\d.]+)"|d="M\s*(-?[\d.]+)[ ,](-?[\d.]+)', el)
    if not m: return None
    g = [v for v in m.groups() if v is not None]
    return float(g[0]), float(g[1])
st = {'sedan': 0, 'pickup': 0, 'skip': 0}
for p in sorted(glob.glob(ROOT + '/*.panels.js')):
    s = open(p).read(); o = s
    while True:
        done = False
        ws = [m for m in WH.finditer(s) if 4.5 <= float(m.group(3)) <= 11 and float(m.group(2)) > 100 and dark(m.group(4))]
        for i, a in enumerate(ws):
            for b in ws[i+1:i+4]:
                if b.start() - a.end() > 120: break
                ax, ay, ar = float(a.group(1)), float(a.group(2)), float(a.group(3))
                bx, by, br = float(b.group(1)), float(b.group(2)), float(b.group(3))
                if abs(ay-by) > .6 or abs(ar-br) > 1 or not (22 <= bx-ax <= 80): continue
                # หาตัวถังก่อน (≤900 ตัวอักษร) หรือหลัง (≤200)
                cand = []
                for m in BODY.finditer(s, max(0, a.start()-900), b.end()+260):
                    xs_ = [first_xy(e) for e in re.findall(r'<[^>]+>', m.group(4))]
                    xs_ = [v for v in xs_ if v]
                    if not xs_: continue
                    mx = min(v[0] for v in xs_); my = max(v[1] for v in xs_)
                    if ax-26 <= mx <= ax+8 and ay-40 <= my <= ay+14: cand.append(m)
                if not cand: continue
                body = min(cand, key=lambda m: abs(m.start()-a.start()))
                st0, en0 = min(body.start(), a.start()), max(body.end(), b.end())
                # กินฮับล้อ/กระจก/ไฟ ที่อยู่ติดกันและอยู่ในกรอบรถ
                ground = ay + ar; x0, x1 = ax-26, bx+26
                while True:
                    m = SIMPLE.match(s, en0)
                    if not m: break
                    xy = first_xy(m.group(0))
                    if not xy or not (x0 <= xy[0] <= x1 and ground-48 <= xy[1] <= ground+4) or 'width="360"' in m.group(0): break
                    en0 = m.end()
                seg = s[st0:en0]
                if "'+" in seg.replace("url(#wsh'+k+')", '') or '\n' in seg: st['skip'] += 1; continue
                # ลบชิ้นในช่วงที่ไม่อยู่ในกรอบรถ? เก็บไว้: ชิ้นนอกกรอบคงไว้ตามลำดับ
                keep = ''
                for m in re.finditer(r'<[^>]+>', seg):
                    el = m.group(0)
                    if el.startswith('<g') or el.startswith('</g'): continue
                    xy = first_xy(el)
                    if xy and not (x0 <= xy[0] <= x1 and ground-48 <= xy[1] <= ground+4) and not el.startswith('<text'):
                        if not (BODY.search(el) or WH.match(el)): keep += el
                fm = re.search(r'fill="(#[0-9a-fA-F]{3,6}|url\([^)]*\))"', body.group(4)); col = fm.group(1) if fm else '#4a8ac8'
                tall = any(float(h) >= 28 for h in re.findall(r'<rect[^>]*height="([\d.]+)"', body.group(4)))
                if not col.startswith('#') or not dark(col) and False: pass
                if not col.startswith('#'): col = '#4a8ac8'
                dx = bx-ax; cx = (ax+bx)/2
                if tall:
                    sc = dx/50; car = V.van(0, 0, col if col != '#4a8ac8' else '#f2f0ea'); kind = 'pickup'
                elif dx > 52 and 'v-22h44' in body.group(4):
                    sc = dx/52; car = V.pickup(0, 0, col); kind = 'pickup'
                else:
                    sc = dx/44; car = V.sedan(0, 0, col); kind = 'sedan'
                cx += 1*sc if kind == 'sedan' else 0
                new = '<g data-car="1" transform="translate(%s %s) scale(%s)">%s</g>' % (V._f(cx), V._f(ground), V._f(sc), car)
                s = s[:st0] + new + keep + s[en0:]
                st[kind] += 1; done = True; break
            if done: break
        if not done: break
    if s != o: open(p, 'w').write(s)
print(st)
