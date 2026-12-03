#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
mkdir -p integration_segments
ffmpeg -y -loglevel error -loop 1 -i integration_title.png -t 6 -vf 'scale=1920:1080,format=yuv420p' -r 30 -an integration_segments/00_title.mp4
for idx in $(seq 0 5); do
  i=$(printf '%02d' "$idx")
  ffmpeg -y -loglevel error -loop 1 -i "live_sim_frames/live_${i}.png" -t 14 -vf 'scale=1920:1080,format=yuv420p' -r 30 -an "integration_segments/live_${i}.mp4"
done
: > integration_segments/list.txt
echo "file '$ROOT/integration_segments/00_title.mp4'" >> integration_segments/list.txt
for idx in $(seq 0 5); do i=$(printf '%02d' "$idx"); echo "file '$ROOT/integration_segments/live_${i}.mp4'" >> integration_segments/list.txt; done
echo "file '$ROOT/explanatory_video.mp4'" >> integration_segments/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i integration_segments/list.txt -c copy integrated_video_silent.mp4
ffmpeg -y -loglevel error -i explanatory_video.mp4 -vn -c:a pcm_s16le explanatory_audio.wav
ffmpeg -y -loglevel error -f lavfi -t 6 -i anullsrc=r=24000:cl=mono -i integration_bridge.wav -i explanatory_audio.wav -filter_complex '[0:a][1:a][2:a]concat=n=3:v=0:a=1[a]' -map '[a]' -ar 24000 -ac 1 integrated_audio.wav
ffmpeg -y -loglevel error -i integrated_video_silent.mp4 -i integrated_audio.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart integrated_video.mp4
