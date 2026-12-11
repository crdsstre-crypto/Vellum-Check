cd /home/claude/vellum-check && python3 -c "
import json;V=json.load(open('server/library/guides-verified.json'))['verified'];ok=set(open('/tmp/rv/ok.txt').read().split())
L=[s for s in open('/tmp/labor.txt').read().split() if s not in V and s not in ok];print(len(L));print(' '.join(L[:${1:-6}]))"
