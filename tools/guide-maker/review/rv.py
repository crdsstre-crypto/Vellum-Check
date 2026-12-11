# usage: rv.py slug [slug...]  — compact review: Q/A + cite + statute text (first time only)
import json,sys,re,os,glob,pickle,io,contextlib,runpy
os.chdir('/home/claude/vellum-check')
SEEN='/tmp/rv/seen.pkl'
seen=pickle.load(open(SEEN,'rb')) if os.path.exists(SEEN) else set()
with contextlib.redirect_stdout(io.StringIO()):
  A=runpy.run_path('tools/guide-maker/audit.py')
law_of=A['law_of']; TH=A['TH']
W=int(os.environ.get('W','420'))
for slug in sys.argv[1:]:
  g=json.load(open(f'server/library/guides/{slug}.json'))
  print(f'#### {slug} | {g["title"]}'); print('CARD',g['cardText'][:W]); print('SUM',' / '.join(g['summary'])[:W*2])
  n=0
  for si,s in enumerate(g['sections']):
    for ii,it in enumerate(s['items']):
      n+=1; print(f'[{si}.{ii}] Q',it['q']); print('  A',it['a'][:W])
      for c in it['cite']:
        if c.get('label'): print('  L',c['label'][:80]); continue
        L=law_of(c.get('law','')); sec=c.get('sec','').translate(TH).strip(); key=(c.get('law','')[:40],sec)
        print('  C',c.get('law','')[:22],sec,'|',c.get('easy',''))
        if L and key not in seen:
          seen.add(key); t=' ‖ '.join(L['secs'].get(sec,['??']))
          print('   >>',t[:int(os.environ.get('S','650'))])
        elif not L: print('   >> (ไม่มีในคลัง)')
  print('RF',json.dumps(g['redFlags'],ensure_ascii=False)[:W])
pickle.dump(seen,open(SEEN,'wb'))
