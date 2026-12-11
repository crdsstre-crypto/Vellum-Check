import json,sys
s,n=sys.argv[1],int(sys.argv[2])
g=json.load(open(f'/home/claude/vellum-check/server/library/guides/{s}.json'))
k=0
for i,se in enumerate(g['sections']):
  for j,it in enumerate(se['items']):
    k+=1
    if k==n: print(i,j,it['a'][:400],it['cite'])
