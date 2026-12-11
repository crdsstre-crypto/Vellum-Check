# หาคู่มือที่อ้างมาตราที่ "(ยกเลิก)" แล้วในตัวบทฉบับปัจจุบัน (tools/guide-maker/laws) · ✔ = อยู่ใน guides-verified แล้ว · รัน: python3 -I tools/guide-maker/check_repealed.py
import runpy,json,glob,re,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
  A=runpy.run_path('tools/guide-maker/audit.py')
law_of=A['law_of']; TH=A['TH']
V=json.load(open('server/library/guides-verified.json'))['verified']
hits={}
for f in sorted(glob.glob('server/library/guides/*.json')):
  g=json.load(open(f))
  for s in g['sections']:
    for it in s['items']:
      for c in it.get('cite',[]):
        if not c.get('law'): continue
        L=law_of(c['law'])
        if not L or not L.get('current'): continue
        sec=c['sec'].translate(TH).strip()
        for t in L['secs'].get(sec,[]):
          if t.strip().startswith('(ยกเลิก)') or re.match(r'^\[\d+\]\s*\(ยกเลิก\)',t.strip()):
            hits.setdefault(g['slug'],set()).add(f"{c['law'][:30]} ม.{sec}")
for k,v in hits.items(): print(('✔ ' if k in V else '  ')+k, sorted(v))
print(len(hits))
