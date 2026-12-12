# ตรวจว่าข้อความตัวหนาในคำตอบมีคำในตัวบทที่อ้างรองรับไหม (หาคำตอบที่เขียนจากความจำ) · python3 -I tools/guide-maker/support_check.py → /tmp/sup/flags.json
import sys, re, json, io, contextlib, collections, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): import audit as A
SKIP = re.compile(r'^(ได้|ไม่ได้|ต้อง|ไม่ต้อง|ผิด|ไม่ผิด|ไม่ควร|ควร|มี|ไม่มี|ถูก|ไม่|ใช่|ระวัง)$')
def g2(t):
    t = re.sub(r'[\s\d\W_]+', '', t); return {t[i:i+2] for i in range(len(t)-1)}
out = []; tot = 0
for g in A.guides:
    for i, s in enumerate(g['sections']):
        for j, it in enumerate(s['items']):
            cites = it.get('cite', [])
            body = ''
            for c in cites:
                if c.get('law') and c.get('sec'):
                    L = A.law_of(c['law']); sec = str(c['sec']).translate(A.TH).strip()
                    if L: body += ' '.join(L['secs'].get(sec) or L['secs'].get(sec.replace(' ', '')) or [])
                elif c.get('label'):
                    body += ' '.join(A.ann_of(c['label']))
            if not body: continue
            B = g2(body)
            a = it['a']
            for m in re.finditer(r'\*\*(.+?)\*\*', a):
                ph = m.group(1)
                if SKIP.match(ph.strip()) or len(re.sub(r'[\s\d\W_]', '', ph)) < 8: continue
                # ข้ามข้อความในส่วนที่เป็นคำแนะนำ/ตัวอย่าง
                after = a[m.end():m.end()+80]
                if re.search(r'ของผม|ตัวอย่าง', after.split('**')[0]) : continue
                G = g2(ph); tot += 1
                sc = len(G & B) / len(G)
                if sc < 0.6: out.append((round(sc, 2), g['slug'], i, j, ph))
print(tot, len(out), file=sys.stderr)
out.sort()
json.dump(out, open(os.makedirs('/tmp/sup', exist_ok=True) or '/tmp/sup/flags.json', 'w'), ensure_ascii=False)
c = collections.Counter(x[1] for x in out)
print(c.most_common(15), file=sys.stderr)
