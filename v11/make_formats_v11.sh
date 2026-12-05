#!/bin/bash
# make_formats_v11.sh — turunan 1:1 (1080x1080) dan 4:5 (1080x1350) dari master 16:9 v11.
# Gaya sama dengan v10: kartu 16:9 di tengah + latar blur gelap (tanpa black bar).
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/Armuzz_Intro_v11_16x9.mp4"

ffmpeg -y -v error -i "$SRC" -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,boxblur=28:4,eq=brightness=-0.08:saturation=0.9[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]" \
-map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 18 -maxrate 9M -bufsize 18M -c:a copy -movflags +faststart \
"$HERE/Armuzz_Intro_v11_4x5.mp4"

ffmpeg -y -v error -i "$SRC" -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080,boxblur=28:4,eq=brightness=-0.08:saturation=0.9[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]" \
-map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 18 -maxrate 9M -bufsize 18M -c:a copy -movflags +faststart \
"$HERE/Armuzz_Intro_v11_1x1.mp4"

echo "formats done"
ls -la "$HERE"/Armuzz_Intro_v11_*.mp4
