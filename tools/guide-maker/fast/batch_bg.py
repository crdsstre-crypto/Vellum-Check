# ใช้: exec ด้วย rows, keep, tag แล้วเขียนบล็อกลง restage.py + แก้ json center→left
import json,re
def run(tag, rows, keep):
    p='restage.py'; s=open(p).read()
    b=s.index("\ndef esc(s):")
    blk=f"# ชุด {tag}\nRECIPES[:0] = [\n"
    for sl,sc,lay,th,obj,t1,t2,c in rows:
        z='(96, 360)' if lay=='L' else '(40, 296)'; sx=226 if lay=='L' else 124
        if obj.startswith('DIAL'):
            _,n,u=obj.split(':')[:3]; dx=134 if lay=='L' else 212; k=1.5 if lay=='L' else 1.3
            o=f"big(daydial({dx}, '{n}', '{u}', 146, '{c}'), {dx}, {k})"
        else:
            k=1.22 if lay=='L' else 1.08; ox=152 if lay=='L' else 196
            if '@' in obj: obj,ox=obj.rsplit('@',1)
            if '|' in obj: obj,k=obj.split('|')
            if '|' in str(ox): ox,k=ox.split('|')
            o=f"big({obj}, {ox}, {k})"
        blk+=f" ('{sl}', '{sc}', {z}, lambda: BG('{th}', '{lay}') + {o} + sign2({sx}, '{t1}', '{t2}', '{c}')),\n"
    kept=[]
    for ln in s.split('\n'):
        m=re.match(r" \('([^']+)', '(%s)', (R|L|\(\d+, \d+\)), lambda: (.*)\),\s*$"%('|'.join(keep) or 'zzzz'),ln)
        if m:
            z=m.group(3); ly=z if z in ('L','R') else ('L' if int(z[1:].split(',')[0])>=80 else 'R')
            blk+=f" ('{m.group(1)}', '{m.group(2)}', {z}, lambda: BG('{keep[m.group(2)]}', '{ly}') + {m.group(4)}),\n"; kept.append(f'{m.group(1)}:{m.group(2)}')
    blk+="]\n"
    s=s[:b]+'\n'+blk+s[b:]; open(p,'w').write(s)
    open('/tmp/g/cur.txt','w').write(' '.join(f'{r[0]}:{r[1]}' for r in rows)+' '+' '.join(kept))
    for sl in sorted(set(r[0] for r in rows)):
        f=f'../../../server/library/guides/{sl}.json'; raw=open(f).read(); d=json.loads(raw)
        for x in d['sections']:
            pn=x.get('panel')
            if pn and pn.get('layout')=='center' and pn['scene'] in [r[1] for r in rows]: pn['layout']='left'; pn['bubble']='talk'
        open(f,'w').write(json.dumps(d,ensure_ascii=False,indent=2 if '\n  "' in raw[:200] else None)+('\n' if raw.endswith('\n') else ''))
    print('kept',kept)
