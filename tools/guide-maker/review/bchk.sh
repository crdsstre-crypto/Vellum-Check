cd /home/claude/vellum-check && python3 -I tools/guide-maker/audit.py >/dev/null 2>&1; python3 -c "
import json
G=json.load(open('server/library/guides-audit.json')); G=G.get('guides',G)
for s in open('/tmp/rv/cur.txt').read().split():
  if G[s]['lv']!='green': print(s,G[s]['issues'])
  g=json.load(open(f'server/library/guides/{s}.json'))
  for i,se in enumerate(g['sections']):
    for j,it in enumerate(se['items']):
      if not it['cite'] and 'ของผม' not in it['a'] and 'คู่มือ' not in it['a']: print('NOLAB',s,i,j,it['a'][:80])"
