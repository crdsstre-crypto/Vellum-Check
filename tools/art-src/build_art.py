#!/usr/bin/env python3
"""สร้างไฟล์ CSS ที่เว็บโหลดจริง จากต้นฉบับ tools/art-src/art.css (แก้ที่ต้นฉบับเท่านั้น แล้วรันไฟล์นี้)

ทำ 2 อย่างให้มือถืออ่านโค้ดน้อยลง:
 1) กฎที่เป็นของธีมเดียว (html[data-htheme="X"] ...) แยกไปไว้ public/art-t-X.css → หน้าเว็บโหลดเฉพาะธีมที่ผู้ใช้เห็นอยู่
 2) รูปสติกเกอร์แบบ data:image/svg ที่ยาว ย้ายออกเป็นไฟล์ public/stk/<hash>.svg → เบราว์เซอร์โหลดเฉพาะรูปที่ปรากฏบนจอจริง
    (ยกเว้นไอคอนแถบล่าง/หัวเว็บที่เห็นทันทีตอนเปิด เก็บไว้ในไฟล์ CSS เหมือนเดิม จะได้ไม่กะพริบ)
ลำดับกฎภายในแต่ละไฟล์คงเดิม · ไฟล์ธีมวางต่อจาก art.css ทันทีใน index.html (ดู inline script หลัง <link art.css>)

รัน:  python3 tools/art-src/build_art.py        (เพิ่ม ?v= ของ art.css และไฟล์ธีมใน index.html ให้อัตโนมัติ)
"""
import hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from cssparse import rules, theme_of

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'tools', 'art-src', 'art.css')
PUB = os.path.join(ROOT, 'public')
STK = os.path.join(PUB, 'stk')
MIN_URI = 1500                       # data URI สั้นกว่านี้เก็บไว้ในไฟล์ (ไม่คุ้มเปิดคำขอใหม่)
KEEP = re.compile(r'\.bn-item|\.site-header|\.bottom-nav')   # เห็นทันทีตอนเปิดหน้า → ไม่ย้ายรูปออก
URI = re.compile(r'url\(\s*(["\']?)data:image/svg\+xml(;utf8|;charset=utf-8)?,(.*?)\1\s*\)', re.S)
HEAD = '/* ไฟล์นี้สร้างอัตโนมัติจาก tools/art-src/art.css ด้วย build_art.py — ห้ามแก้ตรงนี้ */\n'

def decode(body):
    from urllib.parse import unquote
    return unquote(body)

def externalize(text, used):
    def rep(m):
        q, body = m.group(1), m.group(3)
        if len(body) < MIN_URI: return m.group(0)
        svg = decode(body)
        if q == '"': svg = svg.replace('\\"', '"')
        if q == "'": svg = svg.replace("\\'", "'")
        if 'xmlns' not in svg: return m.group(0)
        h = hashlib.sha1(svg.encode()).hexdigest()[:12]
        used.add(h)
        p = os.path.join(STK, h + '.svg')
        if not os.path.exists(p):
            open(p, 'w').write(svg)
        return 'url("stk/%s.svg?v=1")' % h
    return URI.sub(rep, text)

def process(pre, full, used):
    if pre.startswith('@media') or pre.startswith('@supports'):
        i = full.index('{')
        inner = ''.join(process(p, f, used) if p not in ('ws', '/*') else f for p, f in rules(full[i + 1:-1]))
        return full[:i + 1] + inner + '}'
    if KEEP.search(pre): return full
    return externalize(full, used)

def main():
    os.makedirs(STK, exist_ok=True)
    src = open(SRC).read()
    base, themes, used = [], {}, set()
    for pre, full in rules(src):
        if pre in ('ws', '/*'):
            if pre == '/*': base.append(full)
            continue
        t = theme_of(pre, full)
        if t is None and (pre.startswith('@media') or pre.startswith('@supports')):
            # @media ที่มีทั้งกฎธีมและกฎรวม → แยกเป็น 2 ก้อน (กฎธีมไปไฟล์ธีม ห่อด้วย @media เดิม) ลำดับในแต่ละไฟล์คงเดิม
            i = full.index('{'); head = full[:i + 1]; parts = {}
            for p2, f2 in rules(full[i + 1:-1]):
                if p2 in ('ws', '/*'): continue
                parts.setdefault(theme_of(p2, f2), []).append(process(p2, f2, used))
            for k, v in parts.items():
                (themes.setdefault(k, []) if k else base).append(head + '\n'.join(v) + '}')
            continue
        out = process(pre, full, used)
        (themes.setdefault(t, []) if t else base).append(out)
    def write(name, parts):
        txt = HEAD + '\n'.join(parts) + '\n'
        open(os.path.join(PUB, name), 'w').write(txt)
        return hashlib.sha1(txt.encode()).hexdigest()[:8], len(txt.encode())
    ver = {}
    ver['art'] = write('art.css', base)
    for t, parts in themes.items():
        ver[t] = write('art-t-%s.css' % t, parts)
    for f in os.listdir(STK):
        if f.endswith('.svg') and f[:-4] not in used: os.remove(os.path.join(STK, f))
    # เลข v ใน index.html = แฮชเนื้อไฟล์ (เปลี่ยนเมื่อเนื้อเปลี่ยนเท่านั้น)
    ip = os.path.join(PUB, 'index.html'); ix = open(ip).read()
    ix = re.sub(r'art\.css\?v=[\w.]+', 'art.css?v=' + ver['art'][0], ix)
    tv = '{' + ','.join('%s:"%s"' % (t, v[0]) for t, v in sorted(ver.items()) if t != 'art') + '}'
    ix = re.sub(r'/\*ARTT\*/\{[^}]*\}', '/*ARTT*/' + tv, ix)
    open(ip, 'w').write(ix)
    for k, (h, n) in sorted(ver.items(), key=lambda x: -x[1][1]):
        print('%-8s %4d KB  v=%s' % (k, n // 1024, h))
    print('stickers', len(used), 'files in public/stk/')

if __name__ == '__main__':
    main()
