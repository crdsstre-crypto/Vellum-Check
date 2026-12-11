import re
import json,os
os.chdir('/home/claude/vellum-check')
LP='พระราชบัญญัติคุ้มครองแรงงาน พ.ศ. ๒๕๔๑'
CC='ประมวลกฎหมายแพ่งและพาณิชย์'
DONE=[]
class G:
  def __init__(s,slug): s.slug=slug; s.p=f'server/library/guides/{slug}.json'; s.g=json.load(open(s.p))
  def it(s,i,j): return s.g['sections'][i]['items'][j]
  def advice(s,i,j,tag='(เป็นคำแนะนำของผม)'):
    x=s.it(i,j); x['cite']=[]; 
    if 'ของผม' not in x['a']: x['a']=x['a'].rstrip()+' '+tag
    elif not re.search('คำแนะนำ|ตีความ|ความเห็น|ควร|แนะนำ',x['a']): x['a']=x['a'].replace('(ข้อสังเกตของผม)','(ข้อสังเกตและคำแนะนำของผม)')
  def rep(s,i,j,old,new):
    x=s.it(i,j); assert old in x['a'],(s.slug,i,j,old); x['a']=x['a'].replace(old,new)
  def add(s,i,q,a,cite,pos=None):
    L=s.g['sections'][i]['items']; d={"q":q,"a":a,"cite":cite}
    L.append(d) if pos is None else L.insert(pos,d)
  def save(s):
    s.g['updated']='2026-12-11'; json.dump(s.g,open(s.p,'w'),ensure_ascii=False,indent=1); DONE.append(s.slug)
def c(law,sec,easy): return {"law":law,"sec":sec,"easy":easy}
def verify(slugs):
  v='server/library/guides-verified.json'; V=json.load(open(v))
  for x in slugs: V['verified'][x]='2026-12-11'
  json.dump(V,open(v,'w'),ensure_ascii=False,indent=1); return len(V['verified'])
