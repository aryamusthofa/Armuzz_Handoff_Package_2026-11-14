#!/bin/sh
# v10 — versi 4:5 (feed IG, 1080x1350) dari master 16:9 v10: kartu 16:9 di tengah + latar blur gelap
# Usage: sh make_4x5.sh Armuzz_Intro_v10_16x9.mp4 Armuzz_Intro_v10_4x5.mp4
ffmpeg -y -v error -i "$1" -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,boxblur=28:4,eq=brightness=-0.08:saturation=0.9[bg];\
[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]" \
-map "[v]" -map 0:a -c:v libx264 -preset medium -crf 18 -maxrate 9M -bufsize 18M -c:a copy -movflags +faststart "$2"
