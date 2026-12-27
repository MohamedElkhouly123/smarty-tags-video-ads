#!/bin/bash
# get_voice.sh: installs the free Egyptian voice (Apache-2.0) into studio/voice. Safe to run again: it resumes.
cd "$(dirname "$0")"; mkdir -p voice/tmp voice/model/audio_tokenizer; R="$(cygpath -m "$PWD")/voice"; export TMP="$R/tmp" TEMP="$R/tmp"
PY="${PYTHON313:-/c/Users/$USERNAME/AppData/Roaming/uv/python/cpython-3.13.18-windows-x86_64-none/python.exe}"
P=voice/env/Scripts/python
if [ ! -d voice/env/Lib/site-packages/omnivoice ]; then
[ -f voice/env/Scripts/python.exe ] || "$PY" -m venv voice/env
P=voice/env/Scripts/python
for k in 1 2 3 4 5 6; do $P -m pip install -q --timeout 60 --retries 20 --no-cache-dir torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cpu && break; sleep 10; done
for k in 1 2 3 4 5 6; do $P -m pip install -q --timeout 60 --retries 20 --no-cache-dir omnivoice==0.2.1 soundfile && break; sleep 10; done
$P -c "import torch,torchaudio,omnivoice;print('engine ok',torch.__version__)"
fi
get(){ # url file size sha256
 for k in $(seq 400); do s=$(stat -c%s "$2" 2>/dev/null || echo 0); [ "$s" -ge "$3" ] && break; curl -sfL -C - --speed-time 60 --speed-limit 2000 -o "$2" "$1" || sleep 5; done
 echo "$2 $(stat -c%s "$2") of $3"; [ -z "$4" ] || echo "$4 *$2" | sha256sum -c -; }
T=https://huggingface.co/masterofaudio2077/voicetut-egyptian-tashkeel/resolve/main; O=https://huggingface.co/k2-fsa/OmniVoice/resolve/main/audio_tokenizer; S=https://huggingface.co/mohammedaly22/VoiceTut-TTS/resolve/main/reference_speakers
for f in config.json tokenizer.json tokenizer_config.json chat_template.jinja; do curl -sfL -o voice/model/$f $T/$f; done
for f in config.json preprocessor_config.json LICENSE; do curl -sfL -o voice/model/audio_tokenizer/$f $O/$f; done
curl -sfL -o voice/karim.wav $S/karim.wav
oid(){ curl -s "https://huggingface.co/api/models/$1?blobs=true" | $P -I -c "import json,sys;print(*[(s['lfs']['size'],s['lfs']['sha256']) for s in json.load(sys.stdin)['siblings'] if s['rfilename']=='$2'][0])"; }
get $O/model.safetensors voice/model/audio_tokenizer/model.safetensors $(oid k2-fsa/OmniVoice audio_tokenizer/model.safetensors | tr -d '\r')
get $T/model.safetensors voice/model/model.safetensors $(oid masterofaudio2077/voicetut-egyptian-tashkeel model.safetensors | tr -d '\r')
echo finished
