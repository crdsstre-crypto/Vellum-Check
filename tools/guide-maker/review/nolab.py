import sys,re
sys.path.insert(0,'/tmp/rv')
from fx import *
for s in sys.argv[1:]:
  g=G(s)
  for i,se in enumerate(g.g['sections']):
    for j,it in enumerate(se['items']):
      a=it['a']
      if ('→' in a or '☐' in a or 'เหมาะ' in a) and not re.search('ของผม|ควร|แนะนำ|ตีความ|ความเห็น',a): print('NL',s,i,j,a[-120:])
