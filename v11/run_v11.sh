#!/bin/bash
# run_v11.sh — Render Armuzz Intro v11 (30.0 s, 60 fps)
# Usage: bash run_v11.sh [jobs] [concurrency]
#   jobs        : jumlah chunk (default 6)
#   concurrency : proses paralel sekaligus (default 3)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
MUSIC="/storage/emulated/0/Android/media/com.whatsapp/WhatsApp/Media/WhatsApp Audio/AUD-20261112-WA0942.mp3"
SFX_DIR="/storage/emulated/0/Download"
SCRATCH="$HERE/scratch"
JOBS="${1:-6}"
CONC="${2:-3}"
N=1800
CH=$(( (N + JOBS - 1) / JOBS ))
mkdir -p "$SCRATCH" "$HERE/stills"

echo "=== Armuzz Intro v11 — 30.0s @60fps ==="
echo "jobs=$JOBS chunk=$CH conc=$CONC"
date

# 1) AUDIO
echo "[1/4] Audio mix..."
python3 "$HERE/armuzz_audio_v9.py" "$SCRATCH/audio_v11.wav" "$MUSIC" "$SFX_DIR"

# 2) VIDEO CHUNKS (paralel, dibatasi CONC)
echo "[2/4] Rendering chunks..."
rm -f "$SCRATCH"/chunk_*.mp4 "$SCRATCH"/chunk_*.log
for j in $(seq 0 $((JOBS-1))); do
    a=$(( j * CH )); b=$(( a + CH ))
    [ "$b" -gt "$N" ] && b=$N
    [ "$a" -ge "$N" ] && continue
    python3 "$HERE/armuzz_intro_v9.py" chunk "$a" "$b" "$SCRATCH/chunk_$j.mp4" \
        > "$SCRATCH/chunk_$j.log" 2>&1 &
    while [ "$(jobs -r | wc -l)" -ge "$CONC" ]; do sleep 3; done
done
wait
echo "chunks done"

# 3) CONCAT + MUX
echo "[3/4] Concat + mux..."
: > "$SCRATCH/list.txt"
for j in $(seq 0 $((JOBS-1))); do
    [ -f "$SCRATCH/chunk_$j.mp4" ] && echo "file '$SCRATCH/chunk_$j.mp4'" >> "$SCRATCH/list.txt"
done
ffmpeg -y -v error -f concat -safe 0 -i "$SCRATCH/list.txt" -c copy "$SCRATCH/video_v11_raw.mp4"
ffmpeg -y -v error -i "$SCRATCH/video_v11_raw.mp4" -i "$SCRATCH/audio_v11.wav" \
    -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -shortest -movflags +faststart \
    "$HERE/Armuzz_Intro_v11_16x9.mp4"
echo "master: $HERE/Armuzz_Intro_v11_16x9.mp4"

# 4) PORTRAIT 9:16 (native recomposition)
echo "[4/4] Portrait 9:16..."
python3 "$HERE/make_portrait.py" "$HERE/Armuzz_Intro_v11_16x9.mp4" "$HERE/Armuzz_Intro_v11_9x16.mp4"

echo "=== DONE ==="
date
ls -la "$HERE"/Armuzz_Intro_v11_*.mp4
