import re,glob,math,sys,os
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','public','guide-panels')
OUT=sys.argv[1] if len(sys.argv)>1 else SRC
NEWB=("var B=function(x,c,sk,a){a=a===undefined?3:a;var S='';"
 "if(a&1)S+='<path d=\"M'+(x-21)+' 124q-10 8 -8 22\" stroke=\"#000\" stroke-opacity=\".2\" stroke-width=\"9.6\" fill=\"none\" stroke-linecap=\"round\"/><path d=\"M'+(x-21)+' 124q-10 8 -8 22\" stroke=\"'+c+'\" stroke-width=\"7.2\" fill=\"none\" stroke-linecap=\"round\"/><circle cx=\"'+(x-29)+'\" cy=\"148.5\" r=\"4.4\" fill=\"'+sk+'\" stroke=\"#000\" stroke-opacity=\".18\" stroke-width=\"1\"/>';"
 "if(a&2)S+='<path d=\"M'+(x+21)+' 124q+10 8 +8 22\" stroke=\"#000\" stroke-opacity=\".2\" stroke-width=\"9.6\" fill=\"none\" stroke-linecap=\"round\"/><path d=\"M'+(x+21)+' 124q+10 8 +8 22\" stroke=\"'+c+'\" stroke-width=\"7.2\" fill=\"none\" stroke-linecap=\"round\"/><circle cx=\"'+(x+29)+'\" cy=\"148.5\" r=\"4.4\" fill=\"'+sk+'\" stroke=\"#000\" stroke-opacity=\".18\" stroke-width=\"1\"/>';"
 "return '<g filter=\"url(#wsh'+k+')\"><path d=\"M'+(x-24)+' 164v-34q0-18 24-18t24 18v34z\" fill=\"'+c+'\"/></g>'+S+'")
ARM=re.compile(r'<path d="M([\d.]+) ([\d.]+)q(-?[\d.]+)[ ,]?(-?[\d.]+)[ ,]?(-?[\d.]+)[ ,]?(-?[\d.]+)" stroke="(#[0-9a-fA-F]{3,6})" stroke-width="7(?:\.5)?"')
BC=re.compile(r"B\(([\d.]+),'(#[0-9a-fA-F]{3,6})','(#[0-9a-fA-F]{3,6})'\)")
def f1(v): return ('%.1f'%v).rstrip('0').rstrip('.')
stats={'files':0,'arms':0,'clamp':0,'b':0}
for path in glob.glob(SRC+'/*.panels.js'):
    s=open(path).read(); o=s
    i=s.find('var B=function(x,c,sk){return \'<g filter="url(#wsh\'+k+\')"><path d="M\'+(x-24)+\' 164v-34q0-18 24-18t24 18v34z" fill="\'+c+\'"/></g>')
    if i<0: continue
    head="var B=function(x,c,sk){return '<g filter=\"url(#wsh'+k+')\"><path d=\"M'+(x-24)+' 164v-34q0-18 24-18t24 18v34z\" fill=\"'+c+'\"/></g>"
    s=s.replace(head,NEWB)
    # ทำทีละฟังก์ชันฉาก (แยกด้วย "\n name:function(k)")
    parts=re.split(r'(\n [A-Za-z0-9_]+:function\(k\))',s)
    for pi in range(2,len(parts),2):
        body=parts[pi]
        persons=[(float(m.group(1)),m) for m in BC.finditer(body)]
        if not persons: continue
        used={}  # x -> bitmask of sides having explicit arms
        reps=[]
        for m in ARM.finditer(body):
            sx,sy,c1x,c1y,dx,dy=map(float,m.groups()[:6])
            if not 132<=sy<=158: continue
            px=min(persons,key=lambda p:abs(p[0]-sx))[0]
            if abs(px-sx)>34: continue
            side=-1 if sx<px else 1
            if abs(sx-px)<3: side=-1 if dx<0 else 1
            used[px]=used.get(px,0)|(1 if side<0 else 2)
            S=(px+side*20,146.0); E=(sx+dx,sy+dy); C=(sx+c1x,sy+c1y)
            # จำกัดความยาวแขน
            L=math.hypot(E[0]-S[0],E[1]-S[1]); mx=44
            newE=E
            if L>mx:
                t=mx/L; newE=(S[0]+(E[0]-S[0])*t,S[1]+(E[1]-S[1])*t); stats['clamp']+=1
            mid=((S[0]+newE[0])/2,(S[1]+newE[1])/2); off=(C[0]-(sx+E[0])/2,C[1]-(sy+E[1])/2)
            Cn=(mid[0]+off[0]*.8,mid[1]+off[1]*.8)
            oldd='M%s %sq%s'%(m.group(1),m.group(2),m.group(0).split('q',1)[1].split('"')[0])
            newd='M%s %sq%s %s %s %s'%(f1(S[0]),f1(S[1]),f1(Cn[0]-S[0]),f1(Cn[1]-S[1]),f1(newE[0]-S[0]),f1(newE[1]-S[1]))
            reps.append((oldd,newd,E,newE)); stats['arms']+=1
        for oldd,newd,E,newE in reps:
            body=body.replace('d="'+oldd+'"','d="'+newd+'"')
            if newE!=E:  # ย้ายมือ (วงกลมสีผิว + ไฮไลต์) ตามแขนที่หดลง
                for (ox,oy,nx,ny) in [(E[0],E[1],newE[0],newE[1]),(E[0]-1.2,E[1]-1.2,newE[0]-1.2,newE[1]-1.2)]:
                    body=re.sub(r'cx="%s" cy="%s"'%(re.escape(f1(ox)),re.escape(f1(oy))),'cx="%s" cy="%s"'%(f1(nx),f1(ny)),body,count=1)
        def rb(m):
            x=float(m.group(1)); u=used.get(x,0); stats['b']+=1
            return "B(%s,'%s','%s',%d)"%(m.group(1),m.group(2),m.group(3),3&~u)
        body=BC.sub(rb,body)
        parts[pi]=body
    s=''.join(parts)
    if s!=o:
        stats['files']+=1
        open(os.path.join(OUT,os.path.basename(path)),'w').write(s)
print(stats)
