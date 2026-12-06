"""ฉากรุ่นเก่า (ไม่มี data-restage): ของชิ้นเล็กลอยกลางอากาศ → ใส่ขาตั้งเล็กลงถึงพื้น/โต๊ะ
ตรวจอัตโนมัติผิดได้ (ต้นไม้ หน้าต่าง เมฆ) จึงต้องดูภาพก่อนทุกครั้ง:
  python3 old_float.py list                → /tmp/old_float.json (ผู้สมัครทุกชิ้น มี id)
  python3 old_float.py apply id1 id2 ...   → ใส่ขาตั้งเฉพาะ id ที่ดูแล้วว่าลอยจริง (data-ff="3" รันซ้ำได้)"""
import os, sys, re, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seg import split_top
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'guide-panels')
def blocks():
    for p in sorted(glob.glob(ROOT + '/*.panels.js')):
        s = open(p).read()
        for m in re.finditer(r'\n ([A-Za-z0-9_]+):function\(k\)', s):
            i = m.start(); n = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+n.start() if n else len(s)
            yield p, m.group(1), s[i:j]
def stand(cx, bot, w, fl):
    pw_ = max(12, min(30, w * .6))
    return (f'<ellipse cx="{cx:.1f}" cy="{fl+.5:.1f}" rx="{pw_*.55:.1f}" ry="2.4" fill="#000" opacity=".14"/>'
            f'<rect x="{cx-pw_*.35:.1f}" y="{fl-3:.1f}" width="{pw_*.7:.1f}" height="3" rx="1.5" fill="#5a6270"/>'
            f'<rect x="{cx-1.6:.1f}" y="{bot:.1f}" width="3.2" height="{fl-bot-2:.1f}" fill="#7a828e"/>'
            f'<rect x="{cx-pw_/2:.1f}" y="{bot-.5:.1f}" width="{pw_:.1f}" height="3" rx="1.2" fill="#5a6270"/>')
if sys.argv[1] == 'list':
    scenes = []
    for p, name, b in blocks():
        if 'data-restage' in b: continue
        r = b.find("return '<defs>")
        if r < 0: continue
        L0 = b[r+8:b.find('\n', r)]
        ppl = [float(x) for x in re.findall(r"(?:\bB|\bW|\bM|PR)\((-?[\d.]+),", b)]
        st = [c for c in split_top(L0) if c.startswith('<') and "'+" not in c and not c.startswith('<defs') and 'width="360"' not in c and 'data-ff' not in c]
        scenes.append((os.path.basename(p)[:-10], name, ppl, st))
    uniq = sorted({c for *_, st in scenes for c in st})
    from playwright.sync_api import sync_playwright
    bb = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page()
        pg.set_content('<svg id="s" xmlns="http://www.w3.org/2000/svg" width="360" height="180"></svg>')
        for i in range(0, len(uniq), 400):
            ch = uniq[i:i+400]
            res = pg.evaluate("""(arr)=>{const s=document.getElementById('s');return arr.map(t=>{s.innerHTML='<g>'+t.replace(/'\\+k\\+'/g,'').replace(/\\\\'/g,"'")+'</g>';try{const r=s.firstChild.getBBox();return [r.x,r.y,r.width,r.height]}catch(e){return null}})}""", ch)
            for t, r in zip(ch, res): bb[t] = r
        br.close()
    cands = []
    for sl, name, ppl, st in scenes:
        objs = [(c, bb[c]) for c in st if bb.get(c) and bb[c][2] > 0]
        for c, (x0, y0, w, h) in objs:
            bot = y0 + h; cx = x0 + w/2
            if not (12 <= w <= 120 and 12 <= h <= 95 and y0 >= 36 and bot <= 136): continue
            if 'data-tape' in c or 'data-board' in c or 'data-shelfbrk' in c: continue
            if any(abs(cx - px) < 40 for px in ppl) and bot > 90: continue
            sup = False; floor = 146
            for c2, (a0, b0, w2, h2) in objs:
                if c2 is c: continue
                if a0 - 2 <= cx <= a0 + w2 + 2 and (bot - 4 <= b0 <= bot + 8 or (b0 < bot - 2 and b0 + h2 > bot + 4)) and w2 > 6: sup = True; break
                if a0 <= cx <= a0 + w2 and b0 > bot and w2 >= 40 and h2 < 60 and b0 < floor: floor = b0
                if a0 <= x0 and x0 + w <= a0 + w2 and b0 <= y0 and b0 + h2 >= bot and w2 * h2 > w * h * 2.5: sup = True; break
            if sup or floor - bot < 6: continue
            cands.append({'id': len(cands), 'slug': sl, 'scene': name, 'box': [round(x0), round(y0), round(w), round(h)], 'floor': floor, 'c': c})
    json.dump(cands, open('/tmp/old_float.json', 'w'), ensure_ascii=False)
    print('scenes', len(scenes), 'cands', len(cands), 'in', len({(c['slug'], c['scene']) for c in cands}))
elif sys.argv[1] == 'apply':
    C = {c['id']: c for c in json.load(open('/tmp/old_float.json'))}
    n = 0
    for i in map(int, sys.argv[2:]):
        c = C[i]; p = os.path.join(ROOT, c['slug'] + '.panels.js'); s = open(p).read()
        a = s.find('\n ' + c['scene'] + ':function(k)'); m = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[a+5:]); b = a+5+m.start() if m else len(s)
        blk = s[a:b]
        if blk.count(c['c']) != 1: continue
        x0, y0, w, h = c['box']
        blk = blk.replace(c['c'], f'<g data-ff="3">{stand(x0 + w/2, y0 + h, w, c["floor"])}{c["c"]}</g>')
        open(p, 'w').write(s[:a] + blk + s[b:]); n += 1
    print('applied', n)
