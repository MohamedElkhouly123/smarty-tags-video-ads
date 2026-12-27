"""Original music bed + sound effects + narration -> out/<id>.wav (48 kHz stereo). Everything is synthesised here, so no licences."""
import sys,json,os,subprocess,wave,numpy as np
H=os.path.dirname(os.path.abspath(__file__));SR=48000;FF=r'D:\Program Files\rawiko-local-ai\ffmpeg\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe'
rng=np.random.default_rng(4);T=lambda d:np.arange(int(d*SR))/SR
def lp(x,f):  # fft low-pass, soft slope
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/f)**4),len(x))
def band(x,a,b):return lp(x,b)-lp(x,a)
def nz(d):return rng.standard_normal(int(d*SR))
def sweep(a,b,d,p=1):t=T(d);f=a+(b-a)*(t/d)**p;return np.sin(2*np.pi*np.cumsum(f)/SR)
def bell(f,d=1.1,g=5):t=T(d);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*g*k**.6) for k,a in((1,1),(2.01,.35),(3.02,.15)))
def seq(*ns):
    n=max(int(s*SR)+len(x) for s,x in ns);o=np.zeros(n)
    for s,x in ns:o[int(s*SR):int(s*SR)+len(x)]+=x
    return o
def fx(k):
    if k in('whoosh','swoop'):
        d=.42 if k=='whoosh' else .55;x=nz(d);t=T(d)/d;return(band(x,500,2600)*np.sin(np.pi*t)**2*.17+band(x,150,700)*np.sin(np.pi*t)**2*.16)
    if k=='pop':t=T(.13);return sweep(420,980,.13)*np.exp(-t*26)*.55
    if k=='tap':t=T(.09);return(sweep(1500,700,.09)*np.exp(-t*60)+lp(nz(.09),5000)*np.exp(-t*140)*.4)*.55
    if k=='ding':return seq((0,bell(1318.5)),(.09,bell(1975.5,.9)))*.27
    if k=='notify':return seq((0,bell(1046.5,.7,7)),(.13,bell(1568,.9,6)))*.33
    if k=='scan':t=T(.5);return sweep(700,1500,.5)*.13*np.sin(np.pi*t/.5)+seq((.38,bell(1760,.3,16)*.2))[:len(t)]
    if k=='thud':t=T(.3);return sweep(150,55,.3,.5)*np.exp(-t*13)*.9
    if k=='shutter':return seq((0,lp(nz(.03),6000)*.5),(.07,lp(nz(.05),4000)*.4))
    if k=='ring':t=T(.36);r=(np.sin(2*np.pi*880*t)+np.sin(2*np.pi*1108*t))*.12*np.sin(np.pi*t/.36);return seq((0,r),(.45,r))
    if k=='horn':t=T(.2);r=sum(np.sin(2*np.pi*f*n*t)/n for f in(392,494)for n in(1,2,3))*.09*np.minimum(1,np.minimum(t,.2-t)*60);return seq((0,r),(.28,r))
    if k=='flip':x=nz(.9);t=T(.9)/.9;return band(x,300,4000)*t**2*.4*(t<.98)+sweep(180,900,.9,2)*t**2*.12
    if k=='win':return seq(*[(i*.075,bell(f,1.2,4)*.24)for i,f in enumerate((783.99,987.77,1174.7,1568,1975.5))],(0,sweep(130,50,.4,.5)*np.exp(-T(.4)*9)*.7))
    raise KeyError(k)
FXC={}
def verb(x,d=1.6,wet=.25,dark=4200):  # small hall made from decaying noise
    q=np.random.default_rng(9).standard_normal(int(d*SR))*np.exp(-T(d)*5.2/d);q=lp(q,dark);q/=np.sqrt((q**2).sum());n=len(x)+len(q);N=1<<int(np.ceil(np.log2(n)))
    return x+wet*np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(q,N),N)[:len(x)]
def music(dur,flip):
    """night: pulsing, held back. day: full groove. 112 bpm, original"""
    n=int((dur+2)*SR);b=60/112;hz=lambda m:440*2**((m-69)/12);pad=np.zeros(n);plk=np.zeros(n);drm=np.zeros(n);bas=np.zeros(n)
    N=[(40,(55,59,64,66)),(36,(55,60,64,67)),(43,(55,59,62,67)),(38,(54,57,62,66))];D=[(43,(59,62,67,71)),(38,(57,62,66,69)),(40,(59,64,67,71)),(36,(60,64,67,74))]
    def put(o,t,x,g):
        i=int(t*SR)
        if i<n:x=x[:n-i];o[i:i+len(x)]+=x*g
    def saw(f,t,k=9):return sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,k))
    def pl(f,d=.42):t=T(d);return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(7+h*5))/h**1.2 for h in(1,2,3,4,5))*np.minimum(1,t*400)
    kick=(sweep(170,48,.3,.32)*np.exp(-T(.3)*12)+lp(nz(.3),3500)*np.exp(-T(.3)*160)*.25);hx=nz(.06);hat=(hx-lp(hx,8000))*np.exp(-T(.06)*75)
    clap=sum(np.roll(band(nz(.2),1100,5200)*np.exp(-T(.2)*24),int(s*SR)) for s in(0,.011,.022))*.6;shk=band(nz(.05),5000,11000)*np.sin(np.pi*T(.05)/.05)
    k=0
    while k*b<dur+.5:
        t=k*b;day=t>=flip-.01;bar=k//4;ro,ch=(D if day else N)[bar%4];beat=k%4
        if beat==0:
            L=4*b+.25;q=T(L);env=np.minimum(1,np.minimum(q*4,(L-q)*4));x=sum(saw(hz(m)*(1+e),q,6)for m in ch for e in(-.0021,.0019))
            put(pad,t,lp(x,1500 if day else 750)*env,.016 if day else .02)
        for h in range(4):
            if day or h!=1:put(plk,t+h*b/4,pl(hz(ch[(k*4+h*3)%4]+12+(12 if day and h==2 else 0))),(.05 if day else .032)*(1 if h%2==0 else .6))
        q=T(b*.46);bl=(np.sin(2*np.pi*hz(ro)*q)+.35*np.sin(4*np.pi*hz(ro)*q)+.15*np.sin(6*np.pi*hz(ro)*q))*np.minimum(1,q*200)*np.minimum(1,(b*.46-q)*40)
        put(bas,t+b/2,bl,.17);put(bas,t,bl,.10 if day else .06)
        if day or(bar>=1 and beat%2==0):put(drm,t,kick,.5 if day else .3)
        if day:put(drm,t+b/2,hat,.11);put(drm,t+b/4,shk,.10);put(drm,t+3*b/4,shk,.10)
        if beat%2 and(day or bar>=2):put(drm,t,clap,.17 if day else .08)
        k+=1
    tt=np.arange(n)/SR;ph=(tt%b)/b;side=np.where(tt>=flip,.45+.55*np.minimum(1,ph*2.2),1)
    o=(verb(plk,1.8,.35)+verb(pad,1.4,.2)+bas)*side+drm
    f=int(min(flip,dur)*SR);r=int(1.1*SR);g=np.ones(n)
    if flip<dur and f>r:
        z=nz(1.1);q=T(1.1)/1.1;o[f-r:f]+=(z-lp(z,1800))*q**2.4*.05;g[f-int(.32*SR):f]*=np.linspace(.8,.12,int(.32*SR));im=lp(nz(1.4),1400)*np.exp(-T(1.4)*4)*.22+seq((0,sweep(90,36,1.4,.5)*np.exp(-T(1.4)*4)*.5));e=min(n-f,len(im));o[f:f+e]+=im[:e]
    e=int((dur-1.2)*SR);g[e:int(dur*SR)]*=np.linspace(1,0,int(dur*SR)-e)**1.5;g[int(dur*SR):]=0
    return np.tanh(o*g*1.15)
def studio(x):
    """broadcast voice chain: clean low end, warmth, presence, air, gentle compression, tiny room"""
    X=np.fft.rfft(x,len(x)+SR);q=np.fft.rfftfreq(len(x)+SR,1/SR)+1e-3;bump=lambda f,w,db:10**(db/20*np.exp(-(np.log2(q/f)/w)**2))
    y=np.fft.irfft(X/(1+(75/q)**6)*bump(170,.7,1.6)*bump(380,.6,-2.2)*bump(3300,.8,2.6)*bump(9500,.8,2.4),len(x)+SR)[:len(x)]
    y/=np.sqrt((y[abs(y)>.02*abs(y).max()/.5]**2).mean())/.16
    w=int(.008*SR);e=np.sqrt(np.maximum(1e-9,np.convolve(y**2,np.ones(w)/w,'same')));e=np.maximum(lp(e,14),1e-4);y*=np.minimum(1,(.13/e)**.5) if 1 else 1
    y/=np.sqrt((y[abs(y)>.02]**2).mean())/.17
    return np.tanh(verb(y,.28,.07,6500)*1.12)
def clip(f):
    r=subprocess.check_output([FF,'-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-']);return np.frombuffer(r,np.int16)/32768
for v in sys.argv[1:]:
    m=json.load(open(f'{H}/out/{v}.meta.json'));d=m['dur'];n=int((d+2)*SR);vo=np.zeros(n);sx=np.zeros(n)
    for c in m['vo']:
        x=clip(f"{H}/audio/{c['file']}.wav");i=int(c['t']*SR);vo[i:i+len(x)]+=x[:n-i]
    vo=studio(vo)
    last={}
    for s in m['sfx']:
        if s['type']=='whoosh' and s['t']-last.get('whoosh',-9)<.3:continue
        last[s['type']]=s['t']
        x=FXC.setdefault(s['type'],fx(s['type']));i=int(s['t']*SR);x=x[:max(0,n-i)];sx[i:i+len(x)]+=x
    e=lp(np.abs(vo),4);duck=1/(1+np.clip(e,0,1)*14);mu=music(d,m['flip']);mu*=.075/np.sqrt((mu[:int(d*SR)]**2).mean())
    vq=vo*1.0;L=vq+sx*.42*(.45+.55*duck)+mu*1.1*duck;R=vq+np.roll(sx,220)*.42*(.45+.55*duck)+np.roll(mu,430)*1.1*duck
    y=np.stack([L,R],1)[:int(d*SR)];y=np.tanh(y/np.abs(y).max()*1.25)*.86
    w=wave.open(f'{H}/out/{v}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
    print(v,f'{d:.1f}s','voice/music rms dB',f'{20*np.log10(np.sqrt((vq[abs(vq)>.02]**2).mean())/np.sqrt((mu*duck)[abs(vq)>.02].__pow__(2).mean())):.0f}')
