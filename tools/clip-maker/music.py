import numpy as np,json,wave
C=json.load(open('clip.json'));D=C['total'];SR=44100;N=int(D*SR)+SR
L=np.zeros(N);R=np.zeros(N)
def mtof(m):return 440*2**((m-69)/12)
bpm=84;beat=60/bpm;bar=beat*4
prog=[[48,55,59,64,67],[45,52,55,60,64],[41,48,52,57,64],[43,50,55,59,62]]  # Cmaj7 Am7 Fmaj7 G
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
    if k%2==0: add(None,pad([mtof(n) for n in ch[1:]],bar*2,.05),t)
    add(None,ep(mtof(ch[0]-12),bar,.16),t); add(None,ep(mtof(ch[0]-12),beat*2,.10),t+beat*2.5)
    for j in range(8):
        n=ch[1+patt[j]%4]+12
        add(None,ep(mtof(n),beat*1.5,.045 if j%2 else .06),t+j*beat/2,pan=(j%3-1)*.35)
    # soft shaker
    for j in range(8):
        nz=rng.standard_normal(int(.05*SR))*np.exp(-np.arange(int(.05*SR))/SR*80)
        nz=np.diff(nz,prepend=0)
        add(None,nz*(.012 if j%2 else .006),t+j*beat/2,pan=.4)
    t+=bar;k+=1
# pops on bubble beats
for s in C['scenes'][1:]:
    for b in s['beats']:
        tt=np.arange(int(.09*SR))/SR;f=700+900*tt/.09
        x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*45)*.10
        add(None,x,b+.12)
# whoosh at scene changes
for s in C['scenes'][1:]:
    n=int(.5*SR);nz=rng.standard_normal(n);env=np.sin(np.linspace(0,np.pi,n))**2
    nz=np.convolve(nz,np.ones(30)/30,'same')*env*.05
    add(None,nz,s['start']-.1)
fade=np.ones(N);fi=int(1*SR);fade[:fi]=np.linspace(0,1,fi);fo=int(2.2*SR);end=int(D*SR);fade[end-fo:end]=np.linspace(1,0,fo);fade[end:]=0
L*=fade;R*=fade
m=max(np.abs(L).max(),np.abs(R).max());L/=m/0.6;R/=m/0.6
d=(np.stack([L,R],1)[:int(D*SR)]*32767).astype(np.int16)
w=wave.open('music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(d.tobytes());w.close()
print('ok',D)
