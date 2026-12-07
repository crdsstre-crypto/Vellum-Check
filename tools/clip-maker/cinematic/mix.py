import numpy as np,json,wave
C=json.load(open('clip.json'));D=C['total'];SR=44100;N=int(D*SR)+SR
L=np.zeros(N);R=np.zeros(N)
def mtof(m):return 440*2**((m-69)/12)
bpm=70;beat=60/bpm;bar=beat*4
prog=[[45,52,57,60,64],[41,48,53,57,60],[48,55,60,64,67],[43,50,55,59,62]]  # Cmaj7 Am7 Fmaj7 G
def ep(f,dur,amp):
    t=np.arange(int(dur*SR))/SR
    env=np.exp(-t*3.2)*(1-np.exp(-t*200))
    w=np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*6)+.12*np.sin(2*np.pi*3*f*t)*np.exp(-t*9)
    return amp*env*w
def pad(fs,dur,amp):
    t=np.arange(int(dur*SR))/SR
    env=np.minimum(1,t/0.8)*np.minimum(1,(dur-t)/0.8)
    w=sum(np.sin(2*np.pi*f*t+i)+.3*np.sin(2*np.pi*f*1.003*t) for i,f in enumerate(fs))
    return amp*env*w/len(fs)
def add(buf,x,at,pan=0):
    i=int(at*SR);x=x[:max(0,N-i)]
    L[i:i+len(x)]+=x*(1-pan)/1;R[i:i+len(x)]+=x*(1+pan)/1
t=0;k=0;rng=np.random.default_rng(3)
patt=[0,2,3,4,3,2,1,3]
while t<D:
    ch=prog[(k//2)%4]
    if k%2==0: add(None,pad([mtof(n) for n in ch[1:]],bar*2,.03),t)
    add(None,ep(mtof(ch[0]-12),bar,.1),t); add(None,ep(mtof(ch[0]-12),beat*2,.06),t+beat*2.5)
    for j in range(8):
        n=ch[1+patt[j]%4]+12
        add(None,ep(mtof(n),beat*1.5,.028 if j%2 else .038),t+j*beat/2,pan=(j%3-1)*.35)
    # soft shaker
    for j in range(8):
        nz=rng.standard_normal(int(.05*SR))*np.exp(-np.arange(int(.05*SR))/SR*80)
        nz=np.diff(nz,prepend=0)
        add(None,nz*(.012 if j%2 else .006),t+j*beat/2,pan=.4)
    t+=bar;k+=1

def tt(d):return np.arange(int(d*SR))/SR
def nz(d):return rng.standard_normal(int(d*SR))
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
def S(k):
    if k=='boing':
        t=tt(.45);f=220+260*t/.45+30*np.sin(2*np.pi*14*t);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5)*.32
    if k=='chalk':
        t=tt(.6);x=nz(.6)-lp(nz(.6),3);am=(.5+.5*np.sin(2*np.pi*9*t))**2;return x*am*np.exp(-t*1.2)*.05
    if k=='pin':
        t=tt(.12);return (np.sin(2*np.pi*1800*t)*np.exp(-t*60)*.15+ (nz(.12)*np.exp(-t*120))*.06)
    if k in('drop','thump'):
        t=tt(.35);return np.sin(2*np.pi*(110-50*t)*t)*np.exp(-t*12)*.5+lp(nz(.35),8)*np.exp(-t*30)*.25
    if k=='knock':
        t=tt(.3);x=np.sin(2*np.pi*520*t)*np.exp(-t*40)+.6*np.sin(2*np.pi*190*t)*np.exp(-t*25);return x*.5
    if k=='flip':
        t=tt(.25);return lp(nz(.25),4)*np.sin(np.pi*t/.25)*.12
    if k=='swish':
        t=tt(.3);x=lp(nz(.3),6)*np.sin(np.pi*t/.3)**2;return x*.12
    if k=='pop':
        t=tt(.08);f=500+700*t/.08;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*40)*.18
    if k=='buzz':
        t=tt(.5);return np.sign(np.sin(2*np.pi*180*t))*(np.sin(2*np.pi*12*t)>0)*np.exp(-t*2)*.05
    if k=='paper':
        t=tt(.3);return lp(nz(.3),3)*np.sin(np.pi*t/.3)**3*.07
    if k=='tick':
        t=tt(.08);return np.sin(2*np.pi*1400*t)*np.exp(-t*70)*.08
    if k=='ding':
        t=tt(1.2);return (np.sin(2*np.pi*1320*t)+.5*np.sin(2*np.pi*1980*t)+.3*np.sin(2*np.pi*2640*t))*np.exp(-t*3.5)*.12
    if k=='iris':
        t=tt(.42);f=1100-800*t/.42;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.42)*.12
    return np.zeros(10)
def tw():
    out=np.zeros(int(.6*SR))
    for j,f in enumerate([1568,2093,2637]):
        t=tt(.4);x=np.sin(2*np.pi*f*t)*np.exp(-t*9)*.05;i=int(j*.06*SR);out[i:i+len(x)]+=x
    return out
for at,k in C['sfx']:
    add(None,S(k),max(0,at))
    if k in('pop','drop','flip','pin','thump','swish'):add(None,tw(),max(0,at+.12))

# ---- voice-over + ducking ----
V=np.zeros(N);act=np.zeros(N)
for at,n in C.get('vo',[]):
    w=wave.open(f'vo/{n}.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;w.close()
    i=int(at*SR);x=x[:max(0,N-i)];V[i:i+len(x)]+=x;act[max(0,i-int(.15*SR)):i+len(x)+int(.25*SR)]=1
k=int(.12*SR);duck=np.convolve(act,np.ones(k)/k,'same')
g=1-0.62*duck
L*=g;R*=g
fade=np.ones(N);fi=int(1*SR);fade[:fi]=np.linspace(0,1,fi);fo=int(2.2*SR);end=int(D*SR);fade[end-fo:end]=np.linspace(1,0,fo);fade[end:]=0
L*=fade;R*=fade
m=max(np.abs(L).max(),np.abs(R).max());L*=0.42/m;R*=0.42/m;L+=V*0.95;R+=V*0.95;m2=max(np.abs(L).max(),np.abs(R).max());
if m2>0.98:L*=0.98/m2;R*=0.98/m2
d=(np.stack([L,R],1)[:int(D*SR)]*32767).astype(np.int16)
w=wave.open('music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(d.tobytes());w.close()
print('ok',D)
