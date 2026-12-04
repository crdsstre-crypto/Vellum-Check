# ใส่แบบหนังสือ (letters.py) ลงในข้อคำถามของคู่มือเป็นฟิลด์ letter · รันซ้ำได้
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from letters import L
D = os.path.join(os.path.dirname(__file__), '../../server/library/guides')
n = 0
for k, (frm, to, subj, ref, att, body, close) in L.items():
    slug, qn = k.split('#'); qn = int(qn)
    p = os.path.join(D, slug + '.json'); g = json.load(open(p)); i = 0
    for s in g['sections']:
        for it in s['items']:
            i += 1
            if i == qn:
                it['letter'] = {'from': frm, 'to': to, 'subj': subj, 'ref': ref, 'att': att, 'body': body, 'close': close}
                n += 1
    with open(p, 'w') as f: json.dump(g, f, ensure_ascii=False, indent=2); f.write('\n')
print('letters', n)
