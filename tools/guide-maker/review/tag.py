import sys
sys.path.insert(0,'/tmp/rv')
from fx import *
# usage: tag.py slug i.j[,i.j] [tag] ; appends tag or upgrades (ข้อสังเกตของผม)
s=sys.argv[1]; tag=sys.argv[3] if len(sys.argv)>3 else '(ส่วนหลังเป็นคำแนะนำของผม)'
g=G(s)
for p in sys.argv[2].split(','):
  i,j=map(int,p.split('.')); it=g.it(i,j)
  if '(ข้อสังเกตของผม)' in it['a']: it['a']=it['a'].replace('(ข้อสังเกตของผม)','(ข้อสังเกตและคำแนะนำของผม)')
  else: it['a']=it['a'].rstrip()+' '+tag
g.save()
