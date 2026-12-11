import sys,json,glob,os
files=[os.path.basename(f) for f in glob.glob('/home/claude/vellum-check/tools/guide-maker/laws/*.txt')]
for s in sys.argv[1:]:
  g=json.load(open(f'/home/claude/vellum-check/server/library/guides/{s}.json'))
  for i,se in enumerate(g['sections']):
    for j,it in enumerate(se['items']):
      for c in it['cite']:
        l=c.get('label','')+' '+c.get('note','')
        if 'ยังไม่มีในคลัง' in l or 'ไม่มีในคลัง' in l: print('NOTIN',s,i,j,l[:140])
