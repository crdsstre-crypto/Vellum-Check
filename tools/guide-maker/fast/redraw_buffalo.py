# วาดควายใหม่ในฉาก joint-creditors:nqbuffalo (เดิมเป็นวงรีเทาสองก้อน)
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art_bfy import BUFFALO
import pk
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'guide-panels', 'joint-creditors.panels.js'); s = open(p).read()
i = s.find('\n nqbuffalo:function(k)'); m = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+m.start() if m else len(s); b = s[i:j]
a = b.find('<g filter="url(#wsh\'+k+\')"><ellipse cx="250"'); e = b.find("'<g transform=\"translate(0 24)\">")
if a > 0 and e > a:
    b = b[:a] + pk._lit(BUFFALO(258, 146, 1.05))[1:-1] + "'+\n  " + b[e:]
    open(p, 'w').write(s[:i] + b + s[j:]); print('buffalo redrawn')
