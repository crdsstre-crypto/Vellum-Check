# เปลี่ยนรถแบบเก่าจาก pk (usedcar/pickup/van/carsale) ทุกไฟล์ panels เป็นรถแบบใหม่ใน vehicles.py — รันซ้ำได้
import re, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pk, vehicles as V
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'guide-panels')
def pat(sample, colorfill=None):
    s = sample.replace(pk.K, "'+k+'")
    cols = re.findall(r'#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3}\b', s)
    for i, c in enumerate(cols): s = s.replace(c, 'QCOL%dQ' % i, 1)
    s = re.escape(s)
    s = re.sub(r'(?<![\d.Q])-?\d+(?:\\\.\d+)?(?!Q)', lambda m: r'-?[\d.]+', s)
    for i, c in enumerate(cols): s = s.replace('QCOL%dQ' % i, re.escape(c), 1)
    s = s.replace(re.escape('#123456'), '(#[0-9a-fA-F]{3,6})')
    # จับ cx/cy ของเงา (ตัวแรก)
    s = s.replace(r'<ellipse\ cx="-?[\d.]+"\ cy="-?[\d.]+"', r'<ellipse\ cx="(-?[\d.]+)"\ cy="(-?[\d.]+)"', 1)
    return re.compile(s)
P = [
 ('usedcar', pat(pk.usedcar(150, 146, '#123456')), lambda x, y, c: V.sedan(x, y, c)),
 ('pickup', pat(pk.pickup(150, 146)), lambda x, y, c: V.pickup(x, y)),
 ('van', pat(pk.van(150, 146)), lambda x, y, c: V.van(x, y)),
 ('carsale', pat(pk.carsale(150, 146)), lambda x, y, c: V.sedan(x, y, '#d84a4a') + '<g transform="rotate(-6 %s %s)"><rect x="%s" y="%s" width="22" height="10" rx="1.5" fill="#fff" stroke="#c0392b"/><text x="%s" y="%s" font-size="6" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">ขาย</text></g>' % (x-2, y-20, x-13, y-25, x-2, y-17.6)),
]
st = {}
for p in sorted(glob.glob(ROOT + '/*.panels.js')):
    s = open(p).read(); o = s
    for name, rx, fn in P:
        def rep(m):
            st[name] = st.get(name, 0) + 1
            g = m.groups(); x, y = float(g[0]), float(g[1]); c = g[2] if len(g) > 2 else None
            return fn(x, y, c)
        s = rx.sub(rep, s)
    if s != o: open(p, 'w').write(s)
print(st)
