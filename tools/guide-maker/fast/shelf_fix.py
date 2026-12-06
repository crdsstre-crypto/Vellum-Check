"""ชั้นติดผนังลอย → ใส่ขายึด (bracket) ใต้แผ่นชั้น · รันซ้ำได้ (มี data-shelfbrk กันซ้ำ)
ครอบคลุม: _jars (ไม้ 60 ที่ y96) · _wallshelf (ไม้ 52) · _bottleshelf (ชมพู) · _utensils (ราวเหล็ก 60 ที่ y72)"""
import re, glob, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else 'public/guide-panels'
def brk(x, y, c):
    return f'<path data-shelfbrk="1" d="M{x:g} {y:g}h5v2l-5 7z" fill="{c}"/>'
def mount(x, y):
    return f'<rect data-shelfbrk="1" x="{x-2:g}" y="{y-3:g}" width="4" height="9" rx="1.5" fill="#6a707a"/>'
def fix(s):
    n = 0
    def rep(m, color, mk):
        nonlocal n
        tail = s_[m.end():m.end() + 60]
        if 'data-shelfbrk' in tail: return m.group(0)
        x, y, w, h = (float(m.group(i)) for i in (1, 2, 3, 4)); n += 1
        return m.group(0) + mk(x, y, w, h)
    pats = [
        (r'<rect x="(-?[\d.]+)" y="([\d.]+)" width="(60|52)" height="(3)" fill="#a0683a"/>', lambda x, y, w, h: brk(x + 6, y + h, '#7a4a24') + brk(x + w - 11, y + h, '#7a4a24')),
        (r'<rect x="(-?[\d.]+)" y="([\d.]+)" width="([\d.]+)" height="(3)" fill="#e8c8d4"/>', lambda x, y, w, h: brk(x + 6, y + h, '#c8a0b0') + brk(x + w - 11, y + h, '#c8a0b0')),
        (r'<rect x="(-?[\d.]+)" y="(72)" width="(60)" height="(3)" fill="#8a8f9a"/>', lambda x, y, w, h: mount(x + 2, y) + mount(x + w - 2, y)),
    ]
    for p, mk in pats:
        global s_
        s_ = s
        s = re.sub(p, lambda m: rep(m, None, mk), s)
    return s, n
tot = 0
for f in sorted(glob.glob(ROOT + '/*.js')):
    t = open(f, encoding='utf-8').read()
    u, n = fix(t)
    if n: open(f, 'w', encoding='utf-8').write(u); tot += n
print('brackets added on', tot, 'shelves')
