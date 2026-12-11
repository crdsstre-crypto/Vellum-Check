import json,sys,re,glob,os,subprocess
os.chdir('/home/claude/vellum-check')
exec(open('/tmp/rv/pinscan.py').read().split('for s in sys.argv[1:]:')[0])
B='ปัจจุบันความผิดที่มีโทษปรับสถานเดียวในมาตราที่อ้างเป็น'
fix='--fix' in sys.argv
for f in sorted(glob.glob('server/library/guides/*.json')):
  g=json.load(open(f)); ch=False
  for i,se in enumerate(g['sections']):
    for j,it in enumerate(se['items']):
      if B in it['a']:
        ok=False
        for c in it['cite']:
          if c.get('sec') and c.get('law'):
            lf=lawfile(c['law'])
            if lf and re.search(r'พินัย(?!กรรม)',body(lf,c['sec'])): ok=True
        if not ok:
          print(g['slug'],i,j,[c.get('sec') for c in it['cite']])
