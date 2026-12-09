import subprocess,glob,json,numpy as np,wave,os
fs=sorted([f for f in glob.glob('/mnt/user-data/uploads/*ElevenLabs_2026-12-09T1[12]_*.mp3') if '12_06_38' not in f],key=lambda f:f.split('ElevenLabs_')[1])
fs.insert(5,glob.glob('/mnt/user-data/uploads/*ElevenLabs_2026-12-09T12_06_38_*.mp3')[0])
assert len(fs)==19,len(fs)
SR=44100;VO={}
for i,f in enumerate(fs,1):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    fr=int(SR/100);e=np.array([np.sqrt(np.mean(x[k:k+fr]**2)) for k in range(0,len(x)-fr,fr)])
    th=max(0.012,e.max()*0.06);on=np.where(e>th)[0]
    a=max(0,on[0]-4)*fr;b=min(len(x),(on[-1]+8)*fr);x=x[a:b];x=x*np.minimum(1,np.arange(len(x))/(SR*.01))
    w=wave.open(f'vo/v{i}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close()
    dur=len(x)/SR
    e=np.array([np.sqrt(np.mean(x[k:k+fr]**2)) for k in range(0,len(x)-fr,fr)]);act=e>th
    segs=[];k=0
    while k<len(act):
        if act[k]:
            j=k
            while j<len(act) and (act[j] or (j+25<len(act) and act[j:j+25].any() and not (~act[j:j+18]).all())): j+=1
            segs.append([round(k/100,2),round(j/100,2)]);k=j
        else:k+=1
    seg2=[]
    for s in segs:
        if seg2 and s[0]-seg2[-1][1]<0.2: seg2[-1][1]=s[1]
        else: seg2.append(s)
    n=int(dur*12);env=[]
    for k in range(n):
        y=x[int(k/12*SR):int((k+1)/12*SR)];env.append(float(np.sqrt(np.mean(y**2))) if len(y) else 0)
    m=np.percentile(env,90) or 1;env=[round(min(1,v/m),2) for v in env]
    VO[f'v{i}']={'dur':round(dur,2),'segs':seg2,'env':env}
    print(i,os.path.basename(f)[40:44],round(dur,2),seg2)
open('vo.js','w').write('window.VO='+json.dumps(VO)+';')
