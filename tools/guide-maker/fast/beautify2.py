# ฉากหลังสวยขึ้นสำหรับฉากที่ไม่มีพื้น 360 (beautify.py ข้าม): แทรกหลังสี่เหลี่ยมพื้นหลังเต็มภาพชุดแรก ของเดิมทับด้านบนหมด
# ใช้: python3 beautify2.py room|out slug:ฉาก ...
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art_bfy import INDOORBG, INDEFS, FIELDBG, ROOM2
from beautify import lit, ROOT
mode = sys.argv[1]; n = 0
for it in sys.argv[2:]:
    slug, name = it.split(':'); p = os.path.join(ROOT, slug + '.panels.js'); s = open(p).read()
    i = s.find('\n ' + name + ':function(k)'); m = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+m.start() if m else len(s)
    b = s[i:j]
    if 'data-bfy' in b: continue
    r = b.rfind("return '<defs>"); t = b[r:]; d = t.find('</defs>') + 7
    run = re.match(r"(?:'\+\s*'|'\+\n\s*'|<rect width=\"360\" height=\"180\"[^>]*/>)+", t[d:])
    if not run or 'rect' not in run.group(0): print('skip', it); continue
    at = d + run.end()
    if mode == 'room':  # ข้ามลายวอลเปเปอร์/พื้นเต็มกว้าง/ตัวแปรที่วาดด้วยลูป เพื่อให้ห้องไม่ถูกทับ
        body = b[:r]; pos = at
        while True:
            mm = re.match(r"\s*(?:'\+\s*'|'\+\s*//[^\n]*\n\s*'|<rect[^>]*width=\"360\"[^>]*/>|'\+([A-Za-z_]\w*)\+')", t[pos:])
            if not mm: break
            v = mm.group(1)
            if v and not re.search(r'var ' + v + r"\s*=\s*''[^;]*;\s*for\b|" + v + r'\s*\+=', body): break
            pos += mm.end()
        at = pos
    if mode == 'room':
        f0 = re.search(r'<rect width="360" height="180" fill="(#[0-9a-fA-F]{6}|url\(#(\w+))', t[d:])
        wall = f0.group(1) if f0 and f0.group(1).startswith('#') else None
        if not wall and f0:
            g = re.search(r'id="' + f0.group(2) + r'[^>]*>\s*<stop[^>]*stop-color="(#[0-9a-fA-F]{6})', t)
            wall = g.group(1) if g else '#f3e7d3'
        add = lit(ROOM2(wall or '#f3e7d3'))
        t = t[:at] + '<g data-bfy="1">' + add + '</g>' + t[at:]; t = t.replace('</defs>', INDEFS + '</defs>', 1)
    else:
        bg, paddy = FIELDBG(146); t = t[:at] + '<g data-bfy="1">' + lit(bg) + '</g>' + t[at:]
    open(p, 'w').write(s[:i] + b[:r] + t + s[j:]); n += 1
print('done', n)
