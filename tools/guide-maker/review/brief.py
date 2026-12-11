import json,sys
for s in sys.argv[1:]:
  g=json.load(open(f'/home/claude/vellum-check/server/library/guides/{s}.json'))
  print('####',s,'|',g['title'][:80])
  for i,se in enumerate(g['sections']):
    for j,it in enumerate(se['items']):
      cs=','.join((c['sec'] if c.get('sec') else 'L') for c in it['cite'])
      print(f' {i}.{j} {it["a"][:230]} ||{cs}')
