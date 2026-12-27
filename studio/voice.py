"""voice.py <reel|all> [seed ...]: reads each whole ad in one natural take with the local Egyptian voice -> voice/takes/<reel>_<seed>.wav
re-record only some lines (first-last, from 0): voice.py <reel>:2-5 -> voice/takes/<reel>.2-5.wav, build.sh puts them in place
run with voice/env/Scripts/python. Skips takes that are already there. TEXT IS 'read' (with vowel marks) from scripts.json."""
import sys,os,json,time,torch,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));os.environ['HF_HUB_OFFLINE']='1'
torch.set_num_threads(4);from omnivoice import OmniVoice,OmniVoiceGenerationConfig
S=json.load(open(H+'/scripts.json',encoding='utf-8'));ids=list(S) if sys.argv[1]=='all' else sys.argv[1].split(',');seeds=[int(x) for x in sys.argv[2:]] or [1]
os.makedirs(H+'/voice/takes',exist_ok=True);t=time.time()
import ctypes
class MS(ctypes.Structure):_fields_=[('n',ctypes.c_ulong),('load',ctypes.c_ulong)]+[(k,ctypes.c_ulonglong) for k in('tp','ap','tf','af','tv','av','x')]
def mem():m=MS();m.n=ctypes.sizeof(m);ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m));return m.ap>>20
if mem()<2500:sys.exit(f'only {mem()} MB of memory free, 2500 needed: close some programs first')
# light load: weights stay in memory at half size; each layer is widened to full precision only while it works (8-bit was tried: it blurred the words)
M=OmniVoice.from_pretrained(H+'/voice/model',device_map='cpu',dtype=torch.bfloat16,load_asr=False)
def widen(l,*_):
    l._half=[(p,p.data) for p in l.parameters()]
    for p,d in l._half:p.data=d.float()
def shrink(l,*_):
    for p,d in l._half:p.data=d
    l._half=None
for l in M.llm.layers:
    for b in l.buffers():b.data=b.data.float()
    l.register_forward_pre_hook(widen);l.register_forward_hook(shrink)
E=M.llm.get_input_embeddings()
for n,m in M.named_modules():
    if m is not E and not list(m.children()) and not n.startswith('llm.layers'):m.float()
E.register_forward_hook(lambda m,i,o:o.float())
M.audio_tokenizer.float();import gc;gc.collect()
print('loaded',round(time.time()-t),'s, free MB',mem(),flush=True)
REF='بص، يعني انا شايف انك متستعجلش في القرار، خد وقتك و فكر فيه بهدوء الأول.'
for sd in seeds:
    for q in ids:
        v,_,g=q.partition(':');i,j=map(int,g.split('-')) if g else (0,99);o=f'{H}/voice/takes/{v}.{g}.wav' if g else f'{H}/voice/takes/{v}_{sd}.wav'
        if os.path.exists(o):continue
        t=time.time();torch.manual_seed(sd);a=M.generate(text=' '.join(l['read'] for l in S[v][i:j+1]),speed=.85,language='arz',ref_audio=H+'/voice/karim.wav',ref_text=REF,generation_config=OmniVoiceGenerationConfig(num_step=32,guidance_scale=2.0,denoise=True))[0]
        sf.write(o,a,M.sampling_rate or 24000);print(q,sd,round(len(a)/(M.sampling_rate or 24000),1),'s of speech in',round(time.time()-t),'s',flush=True)
