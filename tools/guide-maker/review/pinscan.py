import json,sys,re,glob,os
sys.path.insert(0,'/home/claude/vellum-check/tools/guide-maker')
os.chdir('/home/claude/vellum-check')
import importlib.util
spec=importlib.util.spec_from_file_location('au','tools/guide-maker/audit.py')
# lightweight: reuse sec.py-like lookup via CUR built in audit (import executes audit fully, avoid) -> use sec.py
import subprocess
LAWS={os.path.basename(f):f for f in glob.glob('tools/guide-maker/laws/*.txt')}
def lawfile(name):
  key=None
  for fn in LAWS:
    k=re.sub(r'\d+$','',re.sub(r'^(พรบ\.|พรก\.)','',fn.split('-')[0]).replace('ฯ','')).strip()
    if k and k in name: 
      if key is None or len(k)>len(key[0]): key=(k,LAWS[fn])
  return key[1] if key else None
TH=str.maketrans('0123456789','๐๑๒๓๔๕๖๗๘๙')
cache={}
def body(f,sec):
  if (f,sec) not in cache:
    cache[(f,sec)]=subprocess.run(['python3','tools/guide-maker/sec.py',f,sec],capture_output=True,text=True).stdout
  return cache[(f,sec)]
for s in sys.argv[1:]:
  g=json.load(open(f'server/library/guides/{s}.json'))
  pin=set()
  for se in g['sections']:
    for it in se['items']:
      for c in it['cite']:
        if c.get('sec') and c.get('law'):
          f=lawfile(c['law'])
          if f and 'พินัย' in body(f,c['sec']): pin.add(c['sec'])
  if not pin: continue
  blobs=[('card',g['cardText'])]+[('sum',x) for x in g['summary']]+[('rf',r['text']+'|'+r['note']) for r in g['redFlags']]+[('say',se.get('panel',{}).get('say','')) for se in g['sections']]+[('item',it['a']) for se in g['sections'] for it in se['items']]
  for k,b in blobs:
    for m in re.finditer(r'ปรับ(?!ปรุง|ตัว|ใช้|เปลี่ยน|เข้า|โครงสร้าง|ให้|ลด|เป็นพินัย)',b):
      seg=b[max(0,m.start()-40):m.end()+50]
      if 'พินัย' not in seg:
        print(s,k,'|',seg.replace('\n',' ')); break
  pf=f'public/guide-panels/{s}.panels.js'
  if os.path.exists(pf):
    t=open(pf).read()
    for m in re.finditer(r'>([^<>\n]{0,30}ปรับ[^<>\n]{0,30})<',t):
      if 'พินัย' not in m.group(1): print(s,'SVG |',m.group(1))
