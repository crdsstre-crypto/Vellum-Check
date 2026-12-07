"""พิมพ์ตัวบทมาตรา: python3 -I tools/guide-maker/sec_text.py 'ชื่อกฎหมาย' 118/1 120 ... [--n 1500]"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'audit.py'), encoding='utf-8').read().split('# ---------- ตัวเลข')[0]
ns = {'__file__': os.path.join(HERE, 'audit.py')}; exec(src, ns)
a = sys.argv[1:]; N = 1500
if '--n' in a: i = a.index('--n'); N = int(a[i + 1]); del a[i:i + 2]
L = ns['law_of'](a[0])
for k in a[1:]:
    v = L['secs'].get(k) if L else None
    print(f'ม.{k}:', re.sub(r'\s+', ' ', v[0])[:N] if v else '!! ไม่พบ'); print()
