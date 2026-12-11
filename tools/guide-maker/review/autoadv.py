import sys,re
sys.path.insert(0,'/tmp/rv')
from fx import *
for slug in sys.argv[1:]:
  g=G(slug); ch=[]
  for i,s in enumerate(g.g['sections']):
    for j,it in enumerate(s['items']):
      a=it['a'].strip()
      if re.search('เช็กลิสต์|สรุป',it['q']+a[:0]): continue
      if it['cite'] and re.search(r'\((?:เป็น)?คำแนะนำ(?:เป็น)?ของผม\)$|\((?:สรุป)?เป็นคำแนะนำของผม\)$',a) and re.match(r'^(☐|\(1\)|\*\*ดู\*\*)',a):
        it['cite']=[]; ch.append(f'{i}.{j}')
      elif it['cite'] and a.startswith('**ดู**'):
        g.advice(i,j); ch.append(f'{i}.{j}p')
  if ch: g.save()
  print(slug,ch)
