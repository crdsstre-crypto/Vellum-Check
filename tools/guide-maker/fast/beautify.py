# ทำฉากหลังให้สวยขึ้นโดยไม่เพิ่มของ: ในร่ม = แสงนุ่ม บัวผนัง แผ่นผนัง ลายพื้นไม้ · กลางแจ้ง = เนินเขา เมฆ ต้นตาล แปลงนา
# ใช้: python3 beautify.py slug:ฉาก ...  (ข้ามที่มี data-bfy)
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art_bfy import INDOORBG, INDEFS, FIELDBG
import pk
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'guide-panels')
def lit(s): return pk._lit(s)[1:-1].replace("\\'+k+\\'", "'+k+'")
def run(items):
    n = 0
    for it in items:
        slug, name = it.split(':'); p = os.path.join(ROOT, slug + '.panels.js'); s = open(p).read()
        i = s.find('\n ' + name + ':function(k)'); m = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+m.start() if m else len(s)
        b = s[i:j]
        if 'data-bfy' in b: continue
        r = b.rfind("return '<defs>"); t = b[r:]
        pc = re.search(r"'\+\s*(?:B|W|M)\(", t); lim = pc.start() if pc else len(t)
        fl = [mm for mm in re.finditer(r'<rect[^>]*width="360"[^>]*/>', t[:lim]) if re.search(r'\by="(\d+)', mm.group(0)) and 100 <= int(re.search(r'\by="(\d+)', mm.group(0)).group(1)) <= 160]
        if not fl: print('skip', it); continue
        f = fl[-1]; fy = int(re.search(r'\by="(\d+)', f.group(0)).group(1))
        fc = re.search(r'fill="#([0-9a-fA-F]{6})"', f.group(0)); out = False
        if fc:
            rr, gg, bb = (int(fc.group(1)[q:q+2], 16) for q in (0, 2, 4)); out = gg > rr + 12 and gg > bb
        if out:
            bg, paddy = FIELDBG(fy); ins_before, ins_after = lit(bg), lit(paddy)
            t = t[:f.start()] + '<g data-bfy="1">' + ins_before + '</g>' + t[f.start():f.end()] + ins_after + t[f.end():]
        else:
            t = t[:f.end()] + '<g data-bfy="1">' + lit(INDOORBG(fy)) + '</g>' + t[f.end():]
            t = t.replace('</defs>', INDEFS + '</defs>', 1)
        open(p, 'w').write(s[:i] + b[:r] + t + s[j:]); n += 1
    print('beautified', n)
if __name__ == '__main__':
    run(sys.argv[1:])
