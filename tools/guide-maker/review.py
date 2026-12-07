"""พิมพ์คำถาม-คำตอบของคู่มือคู่กับตัวบทมาตราที่อ้าง เพื่อตรวจความถูกต้องทีละข้อ (ใช้กับการตรวจด้วยคน/AI)
ใช้: python3 -I tools/guide-maker/review.py slug [slug ...] [--n 700]"""
import os, sys, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'audit.py'), encoding='utf-8').read().split('# ---------- ตัวเลข')[0]
ns = {'__file__': os.path.join(HERE, 'audit.py')}; exec(src, ns)
law_of, TH = ns['law_of'], ns['TH']
N = 700
args = [a for a in sys.argv[1:]]
if '--n' in args: i = args.index('--n'); N = int(args[i + 1]); del args[i:i + 2]
def clean(t): return re.sub(r'\s+', ' ', t).strip()
for slug in args:
    g = json.load(open(os.path.join(ns['ROOT'], 'server/library/guides', slug + '.json')))
    print(f'=== {slug} :: {g["title"]}')
    seen = {}
    for si, s in enumerate(g['sections']):
        for qi, it in enumerate(s.get('items', [])):
            print(f'[{si}.{qi}] Q: {it.get("q")}\n      A: {re.sub(r"[*]", "", it.get("a",""))}')
            for r in it.get('cite') or it.get('ref') or []:
                L = law_of(r.get('law', '')); k = str(r.get('sec', '')).translate(TH).strip()
                key = (r.get('law'), k)
                if key in seen: print(f'      ↳ {r.get("law")} ม.{k} (ดูข้างบน)'); continue
                seen[key] = 1
                txt = clean(L['secs'][k][0])[:N] if L and L['secs'].get(k) else '!! ไม่พบตัวบท'
                print(f'      ↳ {r.get("law")} ม.{k}: {txt}')
    print()
