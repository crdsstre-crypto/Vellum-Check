import sys
sys.path.insert(0,'/tmp/rv')
from fx import *
# ptr.py slug i.j ... : mark pointer/advice items without cites
s=sys.argv[1]; g=G(s)
for p in sys.argv[2:]:
  i,j=map(int,p.split('.')); it=g.it(i,j)
  if not it['a'].startswith(('เป็นอีก','ดู')): it['a']='เป็นอีกประเด็น '+it['a']
  if 'ของผม' not in it['a']: it['a']+=' (เป็นคำแนะนำของผม)'
g.save()
