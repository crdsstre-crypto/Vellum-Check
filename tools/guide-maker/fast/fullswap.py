"""วาดฉากรุ่นเก่าใหม่ทั้งฉาก (ใช้กับฉากที่ restage.py ทำพัง: return หลายบรรทัด/โค้ด .map()/คนวาดด้วย PR())
เก็บแค่ defs + คน (PR/B/W/M/KID เรียกฟังก์ชันเดิม) แล้ววาง พื้นหลัง+ของ+ป้าย ใหม่
ใช้: python3 fullswap.py recipes.txt   (บรรทัดรูปแบบเดียวกับ RECIPES ของ restage.py)"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import restage as R
ROOT = R.ROOT
BASE = {'office': ('#eef1f5', '#c9b79a'), 'home': ('#f6eee4', '#c8a47a'), 'shop': ('#fbf3e6', '#d6c2a2'), 'gov': ('#eef2f6', '#c0c6cf'),
        'court': ('#efe6d8', '#9a7a5a'), 'condo': ('#eef0f4', '#c4ccd6'), 'outdoor': ('#cfe7f5', '#a8c98a'), 'warehouse': ('#e8e6e2', '#b4b0a8'),
        'gold': ('#fbf1de', '#c9a46a'), 'kitchen': ('#f4f1ea', '#c9c3b6')}
def base(th):
    w, f = BASE.get(th, ('#f3eee6', '#cdb89a'))
    return f'<rect width="360" height="180" fill="{w}"/><rect y="146" width="360" height="34" fill="{f}"/><rect y="146" width="360" height="2" fill="#000" opacity=".08"/>'
def calls(expr):
    out = []
    for m in re.finditer(r"(?<![A-Za-z_.$])(PR|B|W|M|KID)\(", expr):
        i = m.end(); d = 1; q = None
        while i < len(expr) and d:
            c = expr[i]
            if q:
                if c == '\\': i += 1
                elif c == q: q = None
            elif c in "'\"": q = c
            elif c == '(': d += 1
            elif c == ')': d -= 1
            i += 1
        out.append(expr[m.start():i])
    return out
lines = [l for l in open(sys.argv[1]) if l.startswith(" ('")]
ok = 0; bad = []
for l in lines:
    m = re.match(r" \('([^']+)', '([^']+)', \(-20, 380\), lambda: BG\('([a-z]+)', '([LR])'\) \+ (.*)\),\s*$", l)
    sl, sc, th, side, rest = m.groups()
    R.CUR = (sl, sc)
    fg = eval(rest, vars(R))
    bg = R.BG(th, side)
    p = os.path.join(ROOT, sl + '.panels.js'); s = open(p).read()
    a = s.find('\n ' + sc + ':function(k)'); n = re.search(r'\n [A-Za-z0-9_]+:function\(k\)|\n\}\);', s[a+5:]); b = a + 5 + n.start()
    blk = s[a:b]
    if 'data-restage' in blk: continue
    # return หลัก = return ที่ยาวที่สุด, จบที่ ; ก่อน } ปิดฟังก์ชัน
    rets = [mm.end() - 8 for mm in re.finditer(r"\n[ \t]*return '", blk)]
    end_fn = blk.rstrip().rfind('}')
    while blk[end_fn-1] in ' \n\t': end_fn -= 1
    # ตัดคอมเมนต์ท้ายบล็อก
    tail = blk[end_fn:]
    semi = blk.rfind(';', 0, end_fn + 1)
    r0 = max((r for r in rets if r < semi), default=None)
    if r0 is None: bad.append(sl + ':' + sc); continue
    expr = blk[r0 + 7:semi]
    ppl = [c for c in calls(expr) if not re.match(r'[A-Z]+\((-?[\d.]+)', c) or not (float(re.match(r'[A-Z]+\((-?[\d.]+)', c).group(1)) < 50 and os.environ.get('DROPEDGE'))]
    dm = expr.find('</defs>')
    defs = expr[:dm + 7] + "'" if expr.startswith("'<defs>") and dm > 0 else "''"
    new = defs + "+'" + R.esc('<g data-restage="1">' + base(th) + bg + '</g>') + "'" + ''.join('+' + c for c in ppl) + "+'" + R.esc(fg) + "'"
    blk2 = blk[:r0 + 7] + new + blk[semi:]
    t = s[:a] + blk2 + s[b:]
    open(p, 'w').write(t); ok += 1
print('swapped', ok, 'bad', bad)
