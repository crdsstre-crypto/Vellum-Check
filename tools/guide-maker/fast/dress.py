# แต่งฉากโล่ง: เติมหน้าต่าง/ต้นไม้/กรอบรูป/นาฬิกาไว้ "หลังของเดิม" (แทรกต่อจากพื้น) เลี่ยงกรอบคำพูด คน และน้องม้วนตาม layout
# ใช้: python3 dress.py slug:ฉาก ...   (ข้ามฉากที่มี data-dress)
import re, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import restage as RS
from restage import *
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'server', 'library', 'guides')
def layout_of(slug, name):
    try:
        g = json.load(open(os.path.join(G, slug + '.json')))
        for s in g.get('sections', []):
            p = s.get('panel') or {}
            if p.get('scene') == name: return p.get('layout', 'left')
    except Exception: pass
    return 'left'
def free(x, ppl, mz):
    return all(abs(x - p) > 34 for p in ppl) and not (mz[0] - 14 <= x <= mz[1] + 14)
def deco(lay, ppl, seed, outdoor=False):
    mz = {'left': (15, 85), 'right': (275, 345), 'center': (150, 210)}[lay]
    win = {'left': [(98, 88), (232, 92)], 'right': [(226, 64), (96, 90)], 'center': [(22, 70), (290, 70)]}[lay]
    pl = {'left': [128, 252, 104], 'right': [252, 120, 206], 'center': [104, 258, 40, 330]}[lay]
    s = ''; used = []
    for (x, y) in ([] if outdoor else win):
        if free(x + 26, ppl, mz) and free(x + 4, ppl, mz) and free(x + 48, ppl, mz):
            s += window(x, y, 52, 40)
            used.append(x + 26); break
    for x in pl:
        if free(x, ppl, mz) and all(abs(x - u) > 10 for u in used):
            s += plant(x, 146, 0.9 + (seed % 3) * .1); used.append(x); break
    fx = {'left': [232, 150], 'right': [150, 110], 'center': [70, 300]}[lay]
    for x in ([] if outdoor else fx):
        if free(x, ppl, mz) and all(abs(x - u) > 40 for u in used):
            s += (wallframe(x, 90) if seed % 3 else wallclock(x, 96)); break
    return s
def run(items):
    n = 0
    for it in items:
        slug, name = it.split(':')
        p = os.path.join(RS.ROOT, slug + '.panels.js'); s = open(p).read()
        i = s.find('\n ' + name + ':function(k)'); m = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+m.start() if m else len(s)
        b = s[i:j]
        if 'data-dress' in b: continue
        r = b.rfind("return '<defs>"); t = b[r:]
        ppl = [float(x) for x in re.findall(r"'\+\s*(?:B|W)\(\s*([\d.]+)", t)]
        pc = re.search(r"'\+\s*(?:B|W|M)\(", t); lim = pc.start() if pc else len(t)
        fl = [mm for mm in re.finditer(r'<rect[^>]*width="360"[^>]*/>', t[:lim])]
        fl2 = [mm for mm in fl if re.search(r'\by="(\d+)', mm.group(0)) and 100 <= int(re.search(r'\by="(\d+)', mm.group(0)).group(1)) <= 160]
        pos = (fl2 or fl)[-1].end() if (fl2 or fl) else None
        if pos is None: print('skip', it); continue
        lay = layout_of(slug, name)
        fc = re.search(r'fill="#([0-9a-fA-F]{6})"', (fl2 or fl)[-1].group(0))
        outdoor = False
        if fc:
            rr, gg, bb = (int(fc.group(1)[k:k+2], 16) for k in (0, 2, 4)); outdoor = gg > rr + 12 and gg > bb
        g = deco(lay, ppl, len(name), outdoor)
        if not g: print('nothing', it); continue
        b2 = b[:r] + t[:pos] + '<g data-dress="1">' + RS.esc(g) + '</g>' + t[pos:]
        open(p, 'w').write(s[:i] + b2 + s[j:]); n += 1
    print('dressed', n)
if __name__ == '__main__':
    run(sys.argv[1:])
