#!/bin/sh
# Render video per potongan (aman untuk 1 CPU), sintesis audio, lalu gabung jadi MP4.
# Pakai:  sh render_all.sh [musik.mp3]
set -e
mkdir -p chunks
python3 armuzz_intro.py chunk 0 200 chunks/c0.mp4
python3 armuzz_intro.py chunk 200 400 chunks/c1.mp4
python3 armuzz_intro.py chunk 400 600 chunks/c2.mp4
python3 armuzz_intro.py chunk 600 810 chunks/c3.mp4
python3 armuzz_audio.py audio.wav "$1"   # wajib: path MP3 X-COOL
printf "file 'chunks/c0.mp4'\nfile 'chunks/c1.mp4'\nfile 'chunks/c2.mp4'\nfile 'chunks/c3.mp4'\n" > list.txt
ffmpeg -y -f concat -safe 0 -i list.txt -c copy silent.mp4
ffmpeg -y -i silent.mp4 -i audio.wav -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -af "loudnorm=I=-14:TP=-1.5:LRA=11" -movflags +faststart -shortest armuzz_intro.mp4
echo "selesai: armuzz_intro.mp4"
