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
def music(dur,flip):
    n=int((dur+2)*SR);o=np.zeros(n);b=60/104;hz=lambda m:440*2**((m-69)/12)
    # night: E minor, sparse. day: G major, full
    N=[(40,(52,59,64,67)),(36,(48,55,64,67)),(45,(57,60,64,72)),(47,(59,62,66,71))];D=[(43,(55,62,67,71)),(38,(54,62,66,69)),(40,(55,59,64,71)),(36,(55,60,64,67))]
    def put(t,x,g):
        i=int(t*SR);x=x[:max(0,n-i)];o[i:i+len(x)]+=x*g
    def pl(f,d=.5):t=T(d);return(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*6.5)*np.minimum(1,t*300)
    kick=sweep(140,46,.26,.4)*np.exp(-T(.26)*15);hat=(lambda x:x-lp(x,7000))(nz(.05))*np.exp(-T(.05)*80);clap=band(nz(.16),900,4200)*np.exp(-T(.16)*28)
    k=0
    while k*b<dur:
        t=k*b;day=t>=flip;bar=k//4;ro,ch=(D if day else N)[bar%4]
        if k%4==0:
            q=T(4*b+.3);env=np.minimum(1,np.minimum(q*3,(4*b+.3-q)*3.4));put(t,sum(np.sin(2*np.pi*hz(m)*q*(1+e))for m in ch for e in(-.0016,.0016))*env,.022 if day else .027)
            put(t,np.sin(2*np.pi*hz(ro)*q)*env,.11)
        for h in range(2):put(t+h*b/2,pl(hz(ch[(k*2+h)%4]+12)),(.085 if day else .06))
        if day or bar>=1:put(t,kick,.42 if day else .26) if (k%2==0 or day) else None
        if day:put(t+b/2,hat,.10);put(t,clap,.16) if k%2 else None
        k+=1
    g=np.ones(n);i=int(flip*SR) if flip<dur else n
    a=max(0,i-int(.5*SR));g[a:i]*=np.linspace(1,.15,i-a)
    e=int((dur-1.1)*SR);g[e:int(dur*SR)]*=np.linspace(1,0,int(dur*SR)-e);g[int(dur*SR):]=0
    return o*g
def clip(f):
    r=subprocess.check_output([FF,'-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-']);return np.frombuffer(r,np.int16)/32768
for v in sys.argv[1:]:
    m=json.load(open(f'{H}/out/{v}.meta.json'));d=m['dur'];n=int((d+2)*SR);vo=np.zeros(n);sx=np.zeros(n)
    for c in m['vo']:
        x=clip(f"{H}/audio/{c['file']}.mp3");x=x-lp(x,70);r=np.sqrt((x[abs(x)>.02]**2).mean());x=np.tanh(x*(.17/r)*1.15);i=int(c['t']*SR);vo[i:i+len(x)]+=x[:n-i]
    last={}
    for s in m['sfx']:
        if s['type']=='whoosh' and s['t']-last.get('whoosh',-9)<.3:continue
        last[s['type']]=s['t']
        x=FXC.setdefault(s['type'],fx(s['type']));i=int(s['t']*SR);x=x[:max(0,n-i)];sx[i:i+len(x)]+=x
    e=lp(np.abs(vo),4);duck=1/(1+np.clip(e,0,1)*14);mu=music(d,m['flip'])
    vq=vo*1.0;L=vq+sx*.42*(.45+.55*duck)+mu*1.1*duck;R=vq+np.roll(sx,220)*.42*(.45+.55*duck)+np.roll(mu,430)*1.1*duck
    y=np.stack([L,R],1)[:int(d*SR)];y=np.tanh(y/np.abs(y).max()*1.25)*.86
    w=wave.open(f'{H}/out/{v}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
    print(v,f'{d:.1f}s','voice/music rms dB',f'{20*np.log10(np.sqrt((vq[abs(vq)>.02]**2).mean())/np.sqrt((mu*duck)[abs(vq)>.02].__pow__(2).mean())):.0f}')
