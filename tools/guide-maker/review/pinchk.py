import json,sys,re,glob,os,subprocess
os.chdir('/home/claude/vellum-check')
exec(open('/tmp/rv/pinscan.py').read().split('for s in sys.argv[1:]:')[0])
slugs=sys.argv[1:] or [os.path.basename(f)[:-5] for f in glob.glob('server/library/guides/*.json')]
for s in slugs:
  g=json.load(open(f'server/library/guides/{s}.json'))
  anypin=False; secs=[]
  for se in g['sections']:
    for it in se['items']:
      for c in it['cite']:
        if c.get('sec') and c.get('law'):
          f=lawfile(c['law'])
          if f and 'พินัย' in body(f,c['sec']): anypin=True
  blob=json.dumps(g,ensure_ascii=False)
  if 'พินัย' in blob.replace('พินัยกรรม','') and not anypin:
    print('NOPIN',s)
