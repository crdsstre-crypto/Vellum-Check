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

def board(x0, y0, x1, y1, k):
    w, h = x1-x0, y1-y0
    legs = ''
    if y1 < 140:
        legs = (f'<path d="M{x0+14:.0f} {y1:.0f}l-5 {146-y1:.0f}M{x1-14:.0f} {y1:.0f}l5 {146-y1:.0f}" stroke="#9a6a3e" stroke-width="3.4" stroke-linecap="round"/>'
                f'<ellipse cx="{(x0+x1)/2:.0f}" cy="147" rx="{w*.5:.0f}" ry="3.2" fill="#000" opacity=".12"/>')
    return (f'<g data-board="1">{legs}<g filter="url(#wsh\'+k+\')"><rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" rx="4" fill="#b8865a"/></g>'
            f'<rect x="{x0+3:.0f}" y="{y0+3:.0f}" width="{w-6:.0f}" height="{h-6:.0f}" rx="2.4" fill="#fbf6ec"/>'
            f'<rect x="{x0+3:.0f}" y="{y0+3:.0f}" width="{w-6:.0f}" height="{h-6:.0f}" rx="2.4" fill="none" stroke="#000" stroke-opacity=".06" stroke-width="2"/>'
            f'<circle cx="{x0+9:.0f}" cy="{y0+8:.0f}" r="1.6" fill="#d9363e"/><circle cx="{x1-9:.0f}" cy="{y0+8:.0f}" r="1.6" fill="#3d7ea6"/></g>')

def run(dry, only):
    st = {'scene': 0, 'board': 0}
    for p in sorted(glob.glob(ROOT+'/*.panels.js')):
        sl = os.path.basename(p)[:-10]
        if only and sl not in only: continue
        s = open(p).read(); o = s
        for m in list(re.finditer(r'\n ([A-Za-z0-9_]+):function\(k\)', s))[::-1]:
            i = m.start(); n = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+n.start() if n else len(s)
            b = s[i:j]
            if 'data-restage' in b or 'data-board' in b: continue
            r = b.find("return '<defs>")
            if r < 0: continue
            le = b.find('\n', r); L0 = b[r+8:le]
            xs = [float(x) for x in re.findall(r"B\(([\d.]+),", b)]
            if len(xs) != 1: continue
            px = xs[0]
            if px >= 290: z = (100, 286)
            elif px <= 72: z = (94, 262)
            else: continue
            st['scene'] += 1
            ch = split_top(L0); fl = []
            for idx, c in enumerate(ch):
                if not c.startswith('<') or 'width="360"' in c or 'height="180"' in c or c.startswith('<defs') or '.05"' in c: continue
                if re.match(r'<g (class="[^"]*blink|opacity="0?\.0|filter="url\(#wbl)', c): continue
                bb = bbox(c)
                if not bb: continue
                cx = (bb[0]+bb[2])/2
                if not (z[0] <= cx <= z[1]): continue
                if bb[3] >= 136 or bb[2]-bb[0] > 150 or bb[3]-bb[1] > 80: continue   # ของตั้งพื้น/ชิ้นใหญ่ ไม่ต้อง
                if bb[1] < 40: continue
                fl.append((idx, bb))
            if len(fl) < 2: continue
            x0 = max(z[0], min(b_[0] for _, b_ in fl)-9); x1 = min(z[1], max(b_[2] for _, b_ in fl)+9)
            y0 = max(58, min(b_[1] for _, b_ in fl)-9); y1 = min(132, max(b_[3] for _, b_ in fl)+9)
            if x1-x0 < 50 or y1-y0 < 30 or x1-x0 > 186: continue
            ch.insert(fl[0][0], board(x0, y0, x1, y1, 'k'))
            b2 = b[:r+8] + ''.join(ch) + b[le:]
            s = s[:i] + b2 + s[j:]; st['board'] += 1
        if s != o and not dry: open(p, 'w').write(s)
    print(st)

if __name__ == '__main__':
    a = sys.argv[1:]
    run('--dry' in a, [x for x in a if not x.startswith('--')])
