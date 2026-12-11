import re,sys,glob
th=str.maketrans('0123456789','๐๑๒๓๔๕๖๗๘๙')
f=glob.glob('/home/claude/vellum-check/tools/guide-maker/laws/*'+sys.argv[1]+'*')[0]
t=open(f).read()
for s in sys.argv[2:]:
  n=s.translate(th); i=t.find('\nมาตรา '+n+' ')
  if i<0: print(s,'?'); continue
  j=t.find('\nมาตรา ',i+10); seg=t[i:j]
  print(s,'PIN' if re.search('พินัย(?!กรรม)',seg) else '-','jail' if 'จำคุก' in seg else '',re.sub(r'\s+',' ',seg)[:90])
