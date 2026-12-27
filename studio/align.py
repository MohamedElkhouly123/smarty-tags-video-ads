"""align.py <reel> <recording> [first-last line]: cut one full reading (made by voice.py or by a real speaker, any audio format) into lines and time every word.
Lines are found at the pauses; each line is matched to its expected length, then each phrase between commas, then each word by its letters."""
import sys,os,json,re,subprocess,wave,numpy as np
H=os.path.dirname(os.path.abspath(__file__));SR=48000;FF=r'D:\Program Files\rawiko-local-ai\ffmpeg\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe'
strip=lambda s:re.sub('[\u064b-\u0652\\W_]','',s)
W=lambda s:max(1.5,len(strip(s))+sum(s.count(c) for c in 'اويىآ')*.35+(4 if 'SOS' in s else 0))
def pauses(e,a,b,mn):
    o=[];i=a
    while i<b:
        if not e[i]:
            j=i
            while j<b and not e[j]:j+=1
            if j-i>=mn and i>a and j<b:o.append((i,j))
            i=j
        else:i+=1
    return o
def cut(units,e,a,b,mn):
    """units: list of texts. returns [(start,end)] in 10 ms frames, or None if there are not enough pauses"""
    n=len(units);P=pauses(e,a,b,mn)
    if n==1:return[(a,b)]
    if len(P)<n-1:return None
    w=np.array([W(u) for u in units]);sp=lambda x,y:max(1,int(e[x:y].sum()));tot=sp(a,b);ex=w/w.sum()*tot
    st=[a]+[p[1] for p in P];en=[p[0] for p in P]+[b];pl=[p[1]-p[0] for p in P]+[0];m=len(st);C=np.full((n,m),1e18);B=np.zeros((n,m),int)
    for k in range(n):
        for j in range(m):
            for i in range(j+1):
                pv=0 if k==0 and i==0 else(C[k-1][i-1] if k and i else 1e18)
                if pv>=1e17:continue
                d=sp(st[i],en[j]);c=pv+(d-ex[k])**2/ex[k]-(.45*min(pl[j],45) if k<n-1 else 0)
                if c<C[k][j]:C[k][j]=c;B[k][j]=i
    o=[];j=m-1
    for k in range(n-1,-1,-1):i=B[k][j];o.append((st[i],en[j]));j=i-1
    return o[::-1]
def main(reel,rec,i0=0,i1=99):
    L=[l.get('cap',l['say']) for l in json.load(open(H+'/scripts.json',encoding='utf-8'))[reel]][i0:i1+1]
    x=np.frombuffer(subprocess.check_output([FF,'-v','error','-i',rec,'-ac','1','-ar',str(SR),'-f','s16le','-']),np.int16)/32768
    h=SR//100;r=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));r=np.convolve(r,np.ones(3)/3,'same');top=np.percentile(r,95);v=r>top*.035
    on=np.flatnonzero(v);a,b=on[0],on[-1]+1;S=cut(L,v,a,b,9)
    if S is None:sys.exit(f'{reel}: not enough pauses between the lines, read it again with a short stop after each line')
    rate=[]
    for i,((s,e),t) in enumerate(zip(S,L)):
        ph=re.findall(r'[^،.!؟]+[،.!؟]+',t) or [t];Q=cut(ph,v,s,e,5)
        if Q is None:ph=[t];Q=[(s,e)]
        s0=max(0,s-5);words=[]
        for p,(c,d) in zip(ph,Q):
            ws=p.split();w=np.array([W(q) for q in ws]);act=np.flatnonzero(v[c:d])+c;cu=np.concatenate([[0],np.cumsum(w)/w.sum()])*(len(act)-1)
            for q,k in zip(ws,range(len(ws))):A,Z=act[int(cu[k])],act[int(cu[k+1])];words.append([round((A-s0)/100,3),round((Z-A)/100,3),q])
        assert len(words)==len(t.split()),t
        y=x[s0*h:(e+12)*h].copy();f=int(.008*SR);y[:f]*=np.linspace(0,1,f);y[-f*4:]*=np.linspace(1,0,f*4)
        o=f'{H}/audio/{reel}_{i0+i}';w=wave.open(o+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
        json.dump(words,open(o+'.json','w',encoding='utf-8'),ensure_ascii=False);rate.append(W(t)/((e-s)/100))
    print(reel,'lines',[round((e-s)/100,1) for s,e in S],'letters/s',[round(q) for q in rate])
if __name__=='__main__':main(*sys.argv[1:3],*map(int,sys.argv[3].split('-') if len(sys.argv)>3 else()))
