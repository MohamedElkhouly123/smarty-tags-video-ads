#!/bin/bash
# finish.sh <reel> <folder in ../videos>: film + sound at -14 LUFS
cd "$(dirname "$0")"; B="/d/Program Files/rawiko-local-ai/ffmpeg/ffmpeg-9.1-essentials_build/bin/ffmpeg"
"$B" -v error -y -i "out/$1.0.mp4" -i "out/$1.wav" -c:v copy -af "loudnorm=I=-14:TP=-1.2:LRA=11" -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest "../videos/$2/$1.mp4"
