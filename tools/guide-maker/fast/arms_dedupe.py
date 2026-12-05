# กันคน "4 แขน": ถ้าฉากวาดแขนเอง (เส้นสีเสื้อ หนา 5–9 ใกล้ตัวคน) ให้ปิดแขนห้อยข้างนั้นของ B(...)
import re, glob, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'guide-panels')
BC = re.compile(r"B\(([\d.]+),'(#[0-9a-fA-F]{3,6})','(#[0-9a-fA-F]{3,6})',(\d)\)")
P = re.compile(r'<path d="([^"]+)" stroke="(#[0-9a-fA-F]{3,6})" stroke-width="([\d.]+)"')
st = {'files': 0, 'off': 0}
for p in sorted(glob.glob(ROOT + '/*.panels.js')):
    s = open(p).read(); o = s
    parts = re.split(r'(\n [A-Za-z0-9_]+:function\(k\))', s)
    for pi in range(2, len(parts), 2):
        b = parts[pi]
        calls = list(BC.finditer(b))
        if not calls: continue
        arms = []
        for m in P.finditer(b):
            if not (5 <= float(m.group(3)) <= 9.6): continue
            for mm in re.finditer(r'M\s*(-?[\d.]+)[ ,]+(-?[\d.]+)', m.group(1)):
                arms.append((m.group(2).lower(), float(mm.group(1)), float(mm.group(2))))
        def rep(m):
            x, c, a = float(m.group(1)), m.group(2).lower(), int(m.group(4))
            for ac, ax, ay in arms:
                if ac == c and abs(ax - x) <= 45 and 100 <= ay <= 180:
                    bit = 1 if ax < x else 2
                    if abs(ax - x) < 3: continue
                    if a & bit: a &= ~bit; st['off'] += 1
            return "B(%s,'%s','%s',%d)" % (m.group(1), m.group(2), m.group(3), a)
        parts[pi] = BC.sub(rep, b)
    s = ''.join(parts)
    if s != o:
        st['files'] += 1; open(p, 'w').write(s)
print(st)
