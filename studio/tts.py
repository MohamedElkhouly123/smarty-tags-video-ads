"""Narration: one clip per line + word timings. Skips finished clips. usage: tts.py [edge_tts dir]"""
import sys,os,json,asyncio
if len(sys.argv)>1: sys.path.insert(0,sys.argv[1])
import edge_tts
H=os.path.dirname(os.path.abspath(__file__)); V='ar-EG-ShakirNeural'
J=[(f'{v}_{i}',s['say']) for v,l in json.load(open(H+'/scripts.json',encoding='utf-8')).items() for i,s in enumerate(l)]
sem=asyncio.Semaphore(3); fails=[]
async def one(n,t):
    o=f'{H}/audio/{n}'
    if os.path.exists(o+'.json'): return
    async with sem:
        for k in range(5):
            try:
                a=b'';w=[]
                async def run():
                    nonlocal a
                    async for c in edge_tts.Communicate(t,V,rate='+6%',boundary='WordBoundary').stream():
                        if c['type']=='audio': a+=c['data']
                        else: w.append([c['offset']/1e7,c['duration']/1e7,c['text']])
                await asyncio.wait_for(run(),18)
                open(o+'.mp3','wb').write(a); json.dump(w,open(o+'.json','w',encoding='utf-8'),ensure_ascii=False); return
            except Exception as e: await asyncio.sleep(.6)
        fails.append(n)
async def main():
    try: await asyncio.wait_for(asyncio.gather(*[one(*j) for j in J]),55)
    except asyncio.TimeoutError: print('time box reached')
asyncio.run(main())
print('done',sum(os.path.exists(f'{H}/audio/{n}.json') for n,_ in J),'of',len(J),'failed',fails)
