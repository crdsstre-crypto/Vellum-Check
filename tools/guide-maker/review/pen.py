import json,sys,re
for s in sys.argv[1:]:
  g=json.load(open(f'/home/claude/vellum-check/server/library/guides/{s}.json'))
  for i,se in enumerate(g['sections']):
    for j,it in enumerate(se['items']):
      for m in re.finditer(r'(จำคุก|คุก|ปรับ|พินัย)[^·()]{0,70}',it['a']):
        if re.search(r'\d|หนึ่ง|สอง|สาม|ห้า|สิบ|แสน|หมื่น|พัน',m.group(0)): print(s,i,j,m.group(0)[:80],[c.get('sec') for c in it['cite']]); break
