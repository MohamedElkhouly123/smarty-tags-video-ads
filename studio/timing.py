"""audio/*.json + mp3 -> timing.json (estimates for clips that are not there yet)"""
import json,os,subprocess,concurrent.futures as c
H=os.path.dirname(os.path.abspath(__file__));FP=r'D:\Program Files\rawiko-local-ai\ffmpeg\ffmpeg-9.1-essentials_build\bin\ffprobe.exe'
def one(a):
    n,t=a;o=f'{H}/audio/{n}'
    if not os.path.exists(o+'.json'): return n,{'dur':len(t)*.075,'words':[],'est':1}
    w=json.load(open(o+'.json',encoding='utf-8'));d=w[-1][0]+w[-1][1]+.12 if w else float(subprocess.check_output([FP,'-v','error','-show_entries','format=duration','-of','csv=p=0',o+'.wav']))
    return n,{'dur':d,'words':w}
J=[(f'{v}_{i}',s['say']) for v,l in json.load(open(H+'/scripts.json',encoding='utf-8')).items() for i,s in enumerate(l)]
r=dict(c.ThreadPoolExecutor(8).map(one,J));json.dump(r,open(H+'/timing.json','w',encoding='utf-8'),ensure_ascii=False)
print('real',sum('est' not in x for x in r.values()),'of',len(r))
