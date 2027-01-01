#!/bin/bash
# build.sh <reel> [recording]: recording -> lines -> film -> sound -> videos folder. Without a recording it uses voice-actor/<NN>.* if there, else voice/takes/<reel>_1.wav
cd "$(dirname "$0")"; v=$1; n=${v:0:2}; r=$2; [ -z "$r" ] && r=$(ls ../voice-actor/$n.{wav,mp3,m4a,ogg,opus,aac} 2>/dev/null | head -1); [ -z "$r" ] && r="voice/takes/${v}_1.wav"
one=0; case "$r" in voice/takes/*) one=1;; esac
base() { python -X utf8 align.py "$v" "$r"; }
if [ ! -f "$r" ]; then ls voice/takes/$v.*.wav >/dev/null 2>&1 || { echo "no recording for $v"; exit 1; }; base() { :; }; fi   # recorded only in pieces
f=1-post-now; [ "$n" -gt 02 ] && [ "$n" != 07 ] && f=2-post-after-switching-feature-on
base && { [ $one = 0 ] || for p in voice/takes/$v.*.wav; do [ -f "$p" ] || continue; g=${p%.wav}; python -X utf8 align.py "$v" "$p" "${g##*.}" || exit 1; done; } && python -X utf8 timing.py && node render.mjs "$v" && python -X utf8 mix.py "$v" && bash finish.sh "$v" "$f" && echo "done: $f/$v.mp4 with $r"
