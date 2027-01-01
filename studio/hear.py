"""hear.py <reel> ...: writes down what the voice really said (local speech recognition) next to each line of the script, so a skipped word is seen.
Run after align.py. Low 'match' = listen to it and re-record the line with voice.py <reel>:n-n."""
import sys,json,re,os,difflib,wave,numpy as np
from faster_whisper import WhisperModel
H=os.path.dirname(os.path.abspath(__file__));M=WhisperModel(r'D:\Program Files\rawiko-local-ai\models\whisper\models--Systran--faster-whisper-small\snapshots'+'\\'+os.listdir(r'D:\Program Files\rawiko-local-ai\models\whisper\models--Systran--faster-whisper-small\snapshots')[0],device='cpu',compute_type='int8',cpu_threads=2,local_files_only=True)
def au(f):x=np.frombuffer(wave.open(f).readframes(10**9),np.int16)/32768;return x[:len(x)//3*3].reshape(-1,3).mean(1).astype(np.float32)  # 48 -> 16 kHz
S=json.load(open(H+'/scripts.json',encoding='utf-8'));n=lambda s:re.sub('[^\u0621-\u064a ]','',re.sub('[\u064b-\u0652]','',s)).translate(str.maketrans('أإآىة','ااايه')).split()
for r,_,g in (a.partition(":") for a in sys.argv[1:]):
    for i,l in enumerate(S[r]):
        if g and not int(g.split("-")[0])<=i<=int(g.split("-")[1]):continue
        t=' '.join(x.text for x in M.transcribe(au(f'{H}/audio/{r}_{i}.wav'),language='ar',beam_size=5)[0]).strip();m=difflib.SequenceMatcher(None,''.join(n(l['say'])),''.join(n(t))).ratio()
        print(f"{r[:2]}.{i} {m:.2f}{' <<<' if m<.75 else ''} | {l['say']} | {t}",flush=True)
