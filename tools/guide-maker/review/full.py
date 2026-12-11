import json,sys
for s in sys.argv[1:]:
  g=json.load(open(f'/home/claude/vellum-check/server/library/guides/{s}.json'))
  print('####',s,'|',g['title']); print('CARD',g['cardText'])
  for i,se in enumerate(g['sections']):
    for j,it in enumerate(se['items']):
      cs=' '.join((c.get('law','')[:6]+c['sec']) if c.get('sec') else 'L:'+c.get('label','')[:30] for c in it['cite'])
      print(f'[{i}.{j}] Q:{it["q"]} A:{it["a"]} || {cs}')
  print('RF',' / '.join(r['text']+'|'+r['note'] for r in g['redFlags']))
