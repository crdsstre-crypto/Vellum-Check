#!/usr/bin/env python3
"""ตรวจเนื้อหาคู่มือทั้งหมดอัตโนมัติ (ช่วยหาจุดน่าสงสัย ไม่ใช่การตรวจโดยนักกฎหมาย)
ใช้: python3 -I tools/guide-maker/audit.py   → เขียน server/library/guides-audit.json และพิมพ์สรุป
ตรวจ: (1) มาตราที่อ้างมีจริง + เนื้อหาเกี่ยวกัน (2) ตัวเลขในคำตอบตรงกับตัวบท (3) คำตอบไม่มีมาตรารองรับ
      (4) เรื่องซ้ำ/ตอบขัดกัน (5) ตัวบทในสำเนาไม่ครบ
ระดับ: red = ห้ามเผยแพร่จนกว่าจะแก้ · yellow = ควรดู · green = ไม่พบปัญหาจากการตรวจอัตโนมัติ"""
import json, glob, re, os, sys, collections, datetime, hashlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SEED = os.path.join(ROOT, 'server/library/seed/krisdika-core-2021.json')
OUT = os.path.join(ROOT, 'server/library/guides-audit.json')
TH = str.maketrans('๐๑๒๓๔๕๖๗๘๙', '0123456789')

# ---------- ตัวบท ----------
def norm_title(t):
    t = t.translate(TH)
    t = re.sub(r'\(.*?\)', '', t)
    t = re.sub(r'พุทธศักราช', 'พ.ศ.', t)
    t = re.sub(r'พ\.ศ\.\s*', 'พ.ศ. ', t)
    return re.sub(r'\s+', ' ', t).strip()
def base_title(t): return re.sub(r'\s*พ\.ศ\.\s*\d{4}.*$', '', norm_title(t)).strip()

SEC_RE = r'\nมาตรา\s+(\d+(?:/\d+)?)(?:\s*(ทวิ|ตรี|จัตวา|เบญจ|ฉ|สัตต|อัฏฐ|นว|ทศ|เอกาทศ|ทวาทศ|เตรส|จตุทศ|ปัณรส|โสฬส|สัตตรส|อัฏฐารส|เอกูนวีสติ|วีสติ|เอกวีสติ))?(?=[\s\[])(?![\s\xa0]*(?:(?:และ|หรือ|ถึง)[\s\xa0]*(?:มาตรา|\d)|วรรค|แห่ง|ประกอบ|,|มาตรา))'
seed = json.load(open(SEED))
LAWS = {}
for L in seed['laws']:
    text = L['text'].translate(TH)
    secs = collections.defaultdict(list)
    ms = list(re.finditer(r'\nมาตรา\s+(\d+(?:/\d+)?)(?:\s*(ทวิ|ตรี|จัตวา|เบญจ|ฉ|สัตต|อัฏฐ|นว|ทศ|เอกาทศ|ทวาทศ|เตรส|จตุทศ|ปัณรส|โสฬส|สัตตรส|อัฏฐารส|เอกูนวีสติ|วีสติ|เอกวีสติ))?(?=[\s\[])(?![\s\xa0]*(?:(?:และ|หรือ|ถึง)[\s\xa0]*(?:มาตรา|\d)|วรรค|แห่ง|ประกอบ|,|มาตรา))', text))
    for i, m in enumerate(ms):
        key = m.group(1) + (' ' + m.group(2) if m.group(2) else '')
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        secs[key].append(text[m.end():end][:6000])
    LAWS[base_title(L['title'])] = {'title': L['title'], 'secs': secs}

# ตัวบทฉบับปัจจุบันจากกฤษฎีกา (tools/guide-maker/laws/*.txt) ใช้ก่อน · ไม่มีค่อยใช้สำเนาปี 2564
def parse_secs(text):
    secs = collections.defaultdict(list)
    ms = list(re.finditer(SEC_RE.replace(r'\nมาตรา', r'\n[ \t\xa0]*\n[ \t\xa0]*มาตรา', 1), text))   # ฉบับกฤษฎีกา: หัวมาตราขึ้นย่อหน้าใหม่ (มีบรรทัดว่างก่อน) กันบรรทัดที่ตัดคำมาขึ้นต้นด้วย "มาตรา"
    for i, m in enumerate(ms):
        key = m.group(1) + (' ' + m.group(2) if m.group(2) else '')
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        secs[key].append(text[m.end():end][:6000])
    return secs
CUR = []
for fp in sorted(glob.glob(os.path.join(ROOT, 'tools/guide-maker/laws/*.txt'))):
    name = os.path.basename(fp)
    key = re.sub(r'\d+$', '', re.sub(r'^(พรบ\.|พรก\.)', '', name.split('-')[0]).replace('ฯ', '')).strip()
    if any(k == key for k, _ in CUR): continue
    CUR.append((key, {'title': name, 'secs': parse_secs('\n' + open(fp, encoding='utf-8', errors='ignore').read().translate(TH)), 'current': True}))
LAW_ALIAS = {'ความรับผิดต่อความเสียหายที่เกิดขึ้นจากสินค้าที่ไม่ปลอดภัย': 'ความรับผิดสินค้าไม่ปลอดภัย'}   # ชื่อเต็มกับชื่อไฟล์ในคลังไม่ตรงกัน
# ประกาศ/กฎกระทรวงในคลัง (อ้างเป็น label "ชื่อ ... ข้อ N") — ใช้ตรวจตัวเลขในคำตอบ
ANN = []
for fp in sorted(glob.glob(os.path.join(ROOT, 'tools/guide-maker/laws/*.txt'))):
    if not re.match(r'(ประกาศ|กฎกระทรวง|ระเบียบ|ข้อกำหนด|พระราชกฤษฎีกา)', os.path.basename(fp)): continue
    txt = open(fp, encoding='utf-8', errors='ignore').read().translate(TH)
    head = txt.split('\nที่มา:')[0]
    t = re.sub(r'\s+', '', re.sub(r'พ\.ศ\.\s*\d{4}', '', head)).replace('(', '').replace(')', '')
    if len(t) > 15: ANN.append((t, txt))
def ann_of(label):
    l = re.sub(r'\s+', '', re.sub(r'พ\.ศ\.\s*\d{4}', '', label.translate(TH))).replace('(', '').replace(')', '')
    out = [txt for t, txt in ANN if t in l]
    m = re.search(r'ตาราง(\d+)ท้าย(ประมวลกฎหมาย[^\s(]+)', l)   # ตารางท้ายประมวลกฎหมาย เช่น ค่าขึ้นศาล
    if m:
        for fp in glob.glob(os.path.join(ROOT, 'tools/guide-maker/laws', m.group(2)[:30] + '*.txt')):
            txt = open(fp, encoding='utf-8', errors='ignore').read().translate(TH)
            n = int(m.group(1)); a = txt.rfind(f'\nตาราง {n}\n'); b = txt.find(f'\nตาราง {n + 1}\n', a)
            if a > 0: out.append(txt[a:b if b > a else a + 20000])
    return out
def law_of(name):
    b = base_title(name)
    for k, v in LAW_ALIAS.items(): b = b.replace(k, v)
    hit = sorted([(len(k), v) for k, v in CUR if k in b], key=lambda x: -x[0])
    if hit: return hit[0][1]
    if b in LAWS: return LAWS[b]
    for k, v in LAWS.items():
        if k.startswith(b) or b.startswith(k): return v
    return None

# ---------- ตัวเลข ----------
D = {'หนึ่ง': 1, 'เอ็ด': 1, 'สอง': 2, 'ยี่': 2, 'สาม': 3, 'สี่': 4, 'ห้า': 5, 'หก': 6, 'เจ็ด': 7, 'แปด': 8, 'เก้า': 9}
U = {'สิบ': 10, 'ร้อย': 100, 'พัน': 1000, 'หมื่น': 10000, 'แสน': 100000}
WORD = re.compile(r'(?:หนึ่ง|เอ็ด|สอง|ยี่|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ|ร้อย|พัน|หมื่น|แสน|ล้าน)+')
def th_words(s):
    total, cur, digit = 0, 0, None
    for tok in re.findall(r'หนึ่ง|เอ็ด|สอง|ยี่|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ|ร้อย|พัน|หมื่น|แสน|ล้าน', s):
        if tok in D: digit = D[tok]
        elif tok == 'ล้าน': total = (total + cur + (digit or 0)) * 1000000; cur, digit = 0, None
        else: cur += (digit if digit is not None else 1) * U[tok]; digit = None
    return total + cur + (digit or 0)
def nums_in(text):
    text = text.replace('หมี่น', 'หมื่น')
    text = re.sub(r'(?<=[ก-๙])\[\d+\]\s*(?=[ก-๙])', '', text)   # เชิงอรรถกลางคำ เช่น "หก[218] หมื่น"
    text = re.sub(r'(?<=[ก-๙])[ \t\n]+(?=(?:หนึ่ง|สอง|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ|ร้อย|พัน|หมื่น|แสน|ล้าน|ยี่|เอ็ด|บาท|วัน|เดือน|ปี))', '', text)
    out = set()
    for m in re.finditer(r'\d[\d,]*(?:\.\d+)?', text):
        try: out.add(float(m.group().replace(',', '')))
        except ValueError: pass
    for m in WORD.finditer(text):
        v = th_words(m.group())
        if v: out.add(float(v))
    # "หนึ่งเท่าครึ่ง" = 1.5 · "ศูนย์จุดหนึ่งห้า" = 0.15 (ทศนิยมเขียนเป็นคำ)
    for m in re.finditer('(' + WORD.pattern + r')?\s*เท่าครึ่ง', text):
        out.add((th_words(m.group(1)) if m.group(1) else 1) + 0.5)
    DG = {'ศูนย์': '0', 'หนึ่ง': '1', 'เอ็ด': '1', 'สอง': '2', 'สาม': '3', 'สี่': '4', 'ห้า': '5', 'หก': '6', 'เจ็ด': '7', 'แปด': '8', 'เก้า': '9'}
    for m in re.finditer('(ศูนย์|' + WORD.pattern + ')จุด((?:ศูนย์|หนึ่ง|สอง|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า)+)', text):
        ip = 0 if m.group(1) == 'ศูนย์' else th_words(m.group(1))
        fr = ''.join(DG[t] for t in re.findall('ศูนย์|หนึ่ง|สอง|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า', m.group(2)))
        try: out.add(float(f'{ip}.{fr}'))
        except ValueError: pass
    return out
UNIT = r'(วัน|เดือน|ปี|บาท|เท่า|ชั่วโมง|ครั้ง|คน|%|ร้อยละ|เปอร์เซ็นต์)'
def claims(ans, q=''):
    qnums = nums_in(q.translate(TH))
    """ตัวเลขที่ผูกกับหน่วยในคำตอบ (ไม่นับเลขมาตรา วรรค อนุมาตรา ปี พ.ศ.)"""
    a = ans.replace('**', '').translate(TH)
    a = re.sub(r'(มาตรา|ม\.|วรรค|อนุมาตรา|ข้อ|ฉบับที่|พ\.ศ\.|ค\.ศ\.)\s*\d[\d/]*(\s*\(\d+\))?', ' ', a)
    a = re.sub(r'\(\d+\)', ' ', a)
    out = []
    for m in re.finditer(r'(ภายใน|ไม่เกิน|ไม่น้อยกว่า|ไม่ต่ำกว่า|เกิน|อย่างน้อย|อัตรา|ร้อยละ|ปรับ|จำคุก|อายุความ|กำหนด|ทุก|นับแต่|ตั้งแต่|ถึง)\s*(\d[\d,]*(?:\.\d+)?)\s*' + UNIT, a):
        v = float(m.group(2).replace(',', ''))
        if 2400 <= v <= 2700 and m.group(3) == 'ปี': continue
        if v in qnums: continue
        out.append((v, m.group(3), m.group(0).strip()))
    for m in re.finditer(r'(ภายใน|ไม่เกิน|ไม่น้อยกว่า|ไม่ต่ำกว่า|อย่างน้อย|อายุความ|นับแต่)\s*(' + WORD.pattern + r')\s*' + UNIT, a):   # ตัวเลขที่เขียนเป็นคำ เช่น "ภายในหกสิบวัน"
        v = float(th_words(m.group(2)))
        if not v or v in qnums: continue
        out.append((v, m.group(3), m.group(0).strip()))
    for m in re.finditer(r'ร้อยละ\s*(\d+(?:\.\d+)?)', a):
        if float(m.group(1)) not in qnums and not re.search(r'(เท่ากับ|คิดเป็น|รวมเป็น)\s*$', a[max(0, m.start() - 15):m.start()]): out.append((float(m.group(1)), '%', m.group(0)))
    return out
EQUIV = {7: [1], 30: [1], 365: [1], 12: [1]}   # สัปดาห์/เดือน/ปี เขียนได้หลายแบบ — ใช้ลดสัญญาณหลอก

# ---------- ความเกี่ยวกัน (คำสองตัวอักษร) ----------
def grams(t):
    t = re.sub(r'[\s\d\W_]+', '', t.replace('**', ''))
    return {t[i:i + 2] for i in range(len(t) - 1)}
def overlap(a, b):
    A, B = grams(a), grams(b)
    return len(A & B) / max(1, len(A)) if A else 0

OPINION = re.compile(r'(ความเห็น|ผมเห็นว่า|ผมว่า|น่าจะ|ตีความ|คำแนะนำ|แนะนำ|ควร|ไม่มีบทบัญญัติ|ไม่ได้กำหนด|แนวคำพิพากษา|ฎีกา)')

# ---------- อ่านคู่มือ ----------
guides = []
for f in sorted(glob.glob(os.path.join(ROOT, 'server/library/guides/*.json'))):
    try: guides.append(json.load(open(f)))
    except Exception as e: print('อ่านไม่ได้', f, e, file=sys.stderr)

report, stats = {}, collections.Counter()
LAWHASH = collections.defaultdict(dict)   # ลายนิ้วมือของตัวบทที่แต่ละเรื่องอ้าง ใช้จับว่ากฎหมายเปลี่ยนหลังเขียน
# มาตราที่ทราบว่าแก้ไขหลังสำเนาปี 2564 — ตัวเลขไม่ตรงสำเนาไม่ได้แปลว่าผิด แต่ต้องเทียบฉบับปัจจุบัน
KNOWN_NEW = {('คุ้มครองแรงงาน', '41'), ('คุ้มครองแรงงาน', '23/1'), ('ประมวลกฎหมายอาญา', '73'), ('คุ้มครองแรงงาน', '57/1'), ('แพ่งและพาณิชย์', '1099')}
KNOWN_SHORT = {('ประมวลกฎหมายแพ่งและพาณิชย์', '1506'), ('ประมวลกฎหมายแพ่งและพาณิชย์', '1521'), ('ว่าด้วยธุรกรรมทางอิเล็กทรอนิกส์', '16')}

for g in guides:
    issues = []
    n = 0
    for s in g.get('sections', []):
        for it in s.get('items', []):
            n += 1; qid = f'q{n}'
            q, a = it.get('q', ''), it.get('a', '')
            cites = it.get('cite', [])
            law_cites = [c for c in cites if c.get('law') and c.get('sec')]
            bodies, unknown = [], []
            for c in law_cites:
                L = law_of(c['law'])
                sec = str(c['sec']).translate(TH).strip()
                if not L: unknown.append(c['law']); continue
                cand = L['secs'].get(sec) or L['secs'].get(sec.replace(' ', ''))
                if not cand:
                    issues.append({'lv': 'yellow', 'k': 'cite', 'q': qid, 'm': f'ไม่พบ {c["law"]} มาตรา {c["sec"]} ในตัวบท{"ฉบับปัจจุบัน" if L.get("current") else "สำเนาปี 2564"} (อาจอ้างเลขผิด) ควรตรวจ'}); continue
                body = ' '.join(cand)
                bodies.append((c, body))
                if not L.get('current') and (any(k[1] == sec and k[0] in c['law'] for k in KNOWN_SHORT) or all(len(re.sub(r'\s+', '', b)) < 60 for b in cand)):
                    issues.append({'lv': 'yellow', 'k': 'seed', 'q': qid, 'm': f'ตัวบท {c["law"][:30]} มาตรา {c["sec"]} ในสำเนาอาจไม่ครบ ควรเทียบกับฉบับกฤษฎีกา'})
            # (6) ตัวบทเปลี่ยนเป็นความผิดทางพินัย (พ.ร.บ.ว่าด้วยการปรับเป็นพินัย 2565) แต่คำตอบยังเรียกโทษปรับ
            if any(re.search(r'พินัย(?!กรรม)', bd) for _, bd in bodies) and not re.search(r'พินัย(?!กรรม)', a) and re.search(r'ปรับ(?!ปรุง|ตัว|ใช้|เปลี่ยน|เข้า|โครงสร้าง)|โทษ', a):
                issues.append({'lv': 'yellow', 'k': 'pinai', 'q': qid, 'm': 'มาตราที่อ้างเปลี่ยนเป็นความผิดทางพินัยแล้ว (ค่าปรับเป็นพินัย ไม่ใช่โทษอาญา) แต่คำตอบยังไม่ได้บอก'})
            for c, bd in bodies:
                LAWHASH[g['slug']][f"{c['law']}|{str(c['sec']).translate(TH).strip()}"] = hashlib.sha1(re.sub(r'\[[^\]]{0,300}\]|\*|\s+', '', bd).encode()).hexdigest()[:12]
            # (1) ความเกี่ยวกัน
            if bodies:
                best = max(overlap(a + ' ' + ' '.join(c.get('easy', '') for c, _ in bodies), b) for _, b in bodies)
                if best < 0.18:
                    issues.append({'lv': 'yellow', 'k': 'rel', 'q': qid, 'm': f'คำตอบกับมาตราที่อ้างคล้ายกันน้อย ({best:.0%}) อาจอ้างผิดมาตรา'})
            # (2) ตัวเลข
            if bodies:
                have = set()
                for _, b in bodies: have |= nums_in(b)
                for c in cites:
                    if c.get('label'):
                        for txt in ann_of(c['label']): have |= nums_in(txt)
                plain_a = a.replace('**', '')
                quoted = [m.span() for m in re.finditer(r'["“][^"”]{8,}["”]', plain_a)]
                mine = re.search(r'(ของผม|คำแนะนำ|ตัวอย่าง|ความเห็น|ตีความ)', plain_a)
                pool = sorted({x for x in (have | nums_in(plain_a.translate(TH))) if 0 < x < 1e9})[:80]
                def derived(v):   # ตัวเลขที่คำนวณจากตัวบท/ตัวเลขในคำตอบ เช่น 10% ของ 12,000 = 1,200 → ตรวจเลขคณิตแล้วผ่าน
                    for x in pool:
                        for y in pool:
                            for z in (x * y, x * y / 100, x / y, x + y, x - y):
                                if abs(z - v) < 0.01: return True
                    return False
                for v, unit, raw in claims(a, q):
                    if v in have or (unit in ('วัน', 'เดือน', 'ปี') and v <= 1): continue
                    seg_at = plain_a.translate(TH).find(raw)
                    seg = re.split(r'[☐☑·→]', plain_a.translate(TH)[max(0, seg_at - 200):seg_at + 200])
                    own_seg = any(raw in x and re.search(r'ของผม|คำแนะนำ|ตัวอย่าง', x[max(0, x.find(raw) - 40):x.find(raw) + len(raw) + 60]) for x in seg)   # ป้าย "ของผม" ต้องอยู่ใกล้ตัวเลข ไม่ใช่ท้ายย่อหน้า
                    loc = plain_a.translate(TH)[max(0, seg_at - 120):seg_at + len(raw) + 80]
                    if derived(v) and (re.search(r'ตัวอย่าง|คำนวณ|=|คิดเป็น', loc) or re.search(r'ตัวอย่าง|คำนวณ|คิดอย่างไร|เท่าไร', q)): continue
                    if own_seg and re.search(r'ทุก|ภายใน|อย่างน้อย|ไม่เกิน|เกิน|ก่อน', raw) and not re.search(r'ปรับ|จำคุก|โทษ', raw): continue
                    at = plain_a.translate(TH).find(raw.split()[-2] if len(raw.split()) > 1 else raw)
                    if any(x <= at < y for x, y in quoted): continue   # ตัวเลขในข้อความตัวอย่าง (ร่างจดหมาย/ข้อสัญญา)
                    if unit == 'บาท' and v < 100: continue
                    ctx = a.replace('**', '')[:a.replace('**', '').find(raw.split()[0]) if raw.split()[0] in a.replace('**', '') else 0]
                    advice = re.search(r'(ควร|แนะนำ|เช่น|ตัวอย่าง|สมมุติ|สมมติ|ประมาณ|ผม|ในสัญญา|ตกลง|เท่ากับ|คิดเป็น|รวมเป็น)', ctx[-60:]) or 'ดู "' in plain_a
                    newer = any(c.get('label') for c in cites) or any(k[0] in c['law'] and str(c['sec']).translate(TH).strip() == k[1] for c, _ in bodies for k in KNOWN_NEW)
                    issues.append({'lv': 'yellow' if (advice or mine or newer) else 'red', 'k': 'num', 'q': qid,
                                   'm': f'"{raw}" ไม่พบเลข {v:g} ในมาตราที่อ้าง — {"อาจอ้างผิดมาตรา หรือตัวเลขผิด (เทียบตัวบทฉบับปัจจุบันแล้ว)" if all(law_of(c["law"]).get("current") for c, _ in bodies) else "อาจอ้างผิดมาตรา ตัวเลขผิด หรือกฎหมายแก้หลังปี 2564"} ({", ".join(c["law"][:24] + " ม." + str(c["sec"]) for c, _ in bodies)})'})
            # (3) ไม่มีมาตรารองรับ
            if not cites and not OPINION.search(a):
                issues.append({'lv': 'yellow', 'k': 'nocite', 'q': qid, 'm': 'คำตอบไม่มีมาตราอ้างอิง และไม่ได้บอกว่าเป็นความเห็น'})
            if unknown and not bodies:
                stats['unverifiable'] += 1
    report[g['slug']] = {'issues': issues, 'items': n}

# (4) เรื่องซ้ำ / ตอบขัดกัน
def jac(a, b):
    A, B = grams(a), grams(b)
    return len(A & B) / max(1, len(A | B))
VD = re.compile(r'^(\*\*)?(ไม่ได้|ได้|ไม่ต้อง|ต้อง)(\*\*)?\s')
idx = collections.defaultdict(list)
for g in guides:
    for t in grams(g['title']): idx[t].append(g['slug'])
by = {g['slug']: g for g in guides}
seen = set()
for g in guides:
    cnt = collections.Counter(s for t in grams(g['title']) for s in idx[t] if s != g['slug'])
    for o, _ in cnt.most_common(5):
        pair = tuple(sorted((g['slug'], o)))
        if pair in seen: continue
        seen.add(pair)
        j = jac(g['title'], by[o]['title'])
        if j >= 0.55:
            for sl, ot in ((g['slug'], o), (o, g['slug'])):
                report[sl]['issues'].append({'lv': 'yellow', 'k': 'dup', 'm': f'ชื่อเรื่องคล้าย "{by[ot]["title"][:50]}" ({j:.0%}) อาจซ้ำกัน', 'other': ot})
# คำถามคล้ายกันข้ามเรื่องแต่ป้ายคำตอบตรงข้าม
QS = []
for g in guides:
    n = 0
    for s in g['sections']:
        for it in s['items']:
            n += 1
            m = VD.match(it['a'])
            if m and re.search(r'(ไหม|หรือไม่|หรือเปล่า)\s*\??\s*$', it['q']): QS.append((g['slug'], f'q{n}', it['q'], m.group(2)))
qidx = collections.defaultdict(list)
for i, x in enumerate(QS):
    for t in grams(x[2]): qidx[t].append(i)
OPP = {('ได้', 'ไม่ได้'), ('ไม่ได้', 'ได้'), ('ต้อง', 'ไม่ต้อง'), ('ไม่ต้อง', 'ต้อง')}
done = set()
for i, x in enumerate(QS):
    cnt = collections.Counter(j for t in grams(x[2]) for j in qidx[t] if j != i)
    for j, _ in cnt.most_common(4):
        y = QS[j]
        if y[0] == x[0] or (min(i, j), max(i, j)) in done or (x[3], y[3]) not in OPP: continue
        done.add((min(i, j), max(i, j)))
        if jac(x[2], y[2]) >= 0.6:
            for a_, b_ in ((x, y), (y, x)):
                report[a_[0]]['issues'].append({'lv': 'red', 'k': 'clash', 'q': a_[1], 'm': f'ตอบ "{a_[3]}" แต่คำถามคล้ายกันใน "{by[b_[0]]["title"][:40]}" ตอบ "{b_[3]}" ตรวจว่าขัดกันไหม', 'other': b_[0]})

# ---------- (7) เฝ้ากฎหมายเปลี่ยน ----------
# เทียบลายนิ้วมือตัวบทกับครั้งก่อน (guides-lawbase.json) · ถ้าเปลี่ยน = กฎหมายถูกแก้หลังเขียนคู่มือ → ติดป้ายบนหน้าเว็บจนกว่าจะตรวจแล้ว
# ตรวจแล้วรับรอง: python3 -I tools/guide-maker/audit.py --accept slug1,slug2  (หรือ --accept all)
BASE = os.path.join(ROOT, 'server/library/guides-lawbase.json')
try: base = json.load(open(BASE))
except Exception: base = {}
acc = next((x.split('=', 1)[1] if '=' in x else sys.argv[sys.argv.index(x) + 1] for x in sys.argv if x.startswith('--accept')), '')
acc = set(LAWHASH) if acc == 'all' else set(filter(None, acc.split(',')))
law_changed = {}
for sl, hs in LAWHASH.items():
    old = base.get(sl)
    if old is None or sl in acc: base[sl] = dict(hs); continue
    ch = [k for k, h in hs.items() if k in old and old[k] != h]
    for k, h in hs.items():
        if k not in old: old[k] = h          # มาตราที่เพิ่งอ้างใหม่ เริ่มเฝ้าจากตอนนี้
    if ch:
        law_changed[sl] = [k.split('|')[0][:40] + ' ม.' + k.split('|')[1] for k in ch]
        report[sl]['issues'].append({'lv': 'yellow', 'k': 'law', 'm': 'ตัวบทที่อ้างถูกแก้ไขหลังเขียนคู่มือ: ' + ', '.join(law_changed[sl]) + ' — ตรวจคำตอบแล้วรัน --accept'})
for sl in list(base):
    if sl not in LAWHASH: base.pop(sl)
json.dump(base, open(BASE, 'w'), ensure_ascii=False, separators=(',', ':'), sort_keys=True)

# ---------- สรุป ----------
out = {'at': datetime.date.today().isoformat(), 'note': 'ตรวจอัตโนมัติ ช่วยหาจุดน่าสงสัย ไม่ใช่การตรวจโดยนักกฎหมาย', 'guides': {}}
lv_count, kind_count = collections.Counter(), collections.Counter()
for sl, r in report.items():
    iss = r['issues'][:40]
    lv = 'red' if any(i['lv'] == 'red' for i in iss) else 'yellow' if iss else 'green'
    lv_count[lv] += 1
    for i in r['issues']: kind_count[i['k']] += 1
    out['guides'][sl] = {'lv': lv, 'n': len(r['issues']), 'issues': iss, **({'lawChanged': law_changed[sl]} if sl in law_changed else {})}
out['summary'] = {'levels': lv_count, 'kinds': kind_count, 'guides': len(report), 'unverifiable_items': stats['unverifiable']}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
print(json.dumps(out['summary'], ensure_ascii=False))
