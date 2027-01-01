#!/bin/bash
# web.sh <reel> <name> [still second]: the 720p copy the websites and apps play -> web/video-<name>.mp4, and its still -> studio/out/video-<name>.webp
cd "$(dirname "$0")"; B="/d/Program Files/rawiko-local-ai/ffmpeg/ffmpeg-9.1-essentials_build/bin/ffmpeg"; f=$(ls ../videos/*/"$1".mp4 | head -1)
"$B" -v error -y -i "$f" -vf scale=720:1280:flags=lanczos -c:v libx264 -preset slow -crf 26 -g 60 -pix_fmt yuv420p -profile:v main -threads 4 -c:a aac -b:a 96k -movflags +faststart "../web/video-$2.mp4"
"$B" -v error -y -ss "${3:-2}" -i "$f" -frames:v 1 -vf scale=540:960:flags=lanczos -c:v libwebp -quality 82 "out/video-$2.webp"; ls -la "../web/video-$2.mp4" "out/video-$2.webp"
