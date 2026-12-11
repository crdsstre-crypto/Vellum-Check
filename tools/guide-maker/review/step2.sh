cd /tmp/rv
L=$(bash left.sh $1 | tail -1); echo "$L" > /tmp/rv/cur.txt
for s in $L; do python3 -c "
import json;g=json.load(open('/home/claude/vellum-check/server/library/guides/$s.json'));print('##',g['slug'],'|',g['title'][:60])"; done
python3 autoadv.py $L | grep -v "\[\]$"
python3 nolab.py $L | cut -c1-150
python3 notin.py $L | cut -c1-150
cd /home/claude/vellum-check && python3 /tmp/rv/pinscan.py $L 2>/dev/null | grep -v " item |" | cut -c1-170
python3 -c "
import json
G=json.load(open('server/library/guides-audit.json')); G=G.get('guides',G)
for s in open('/tmp/rv/cur.txt').read().split():
  if G[s]['lv']!='green': print('YEL',s,[(i.get('k'),i.get('q')) for i in G[s]['issues']])"
