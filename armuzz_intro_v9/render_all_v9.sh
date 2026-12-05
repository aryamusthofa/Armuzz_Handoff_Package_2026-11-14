#!/bin/bash
# render_all_v9.sh — Render Armuzz Intro v9FixedFinal
# Usage: bash render_all_v9.sh
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
PKG="$(dirname "$HERE")"
MUSIC="/storage/emulated/0/Android/media/com.whatsapp/WhatsApp/Media/WhatsApp Audio/AUD-20261112-WA0942.mp3"
SFX_DIR="/storage/emulated/0/Download"
SCRATCH="$HERE/scratch"
mkdir -p "$SCRATCH" "$HERE/stills"

echo "=== Armuzz Intro v9FixedFinal — Render Pipeline ==="
echo "Working directory: $HERE"
echo ""

# Step 1: Audio
echo "[1/4] Building audio mix..."
python3 "$HERE/armuzz_audio_v9.py" "$SCRATCH/audio_v9.wav" "$MUSIC" "$SFX_DIR"
echo "Audio done: $SCRATCH/audio_v9.wav"
echo ""

# Step 2: Render video (single process, all frames, includes 100-photo wall)
echo "[2/4] Rendering 16:9 master video..."
python3 "$HERE/armuzz_intro_v9.py" video "$SCRATCH/video_v9_raw.mp4"
echo "Video done: $SCRATCH/video_v9_raw.mp4"
echo ""

# Step 3: Mux audio + video → v9FixedFinal.mp4
echo "[3/4] Muxing audio + video..."
ffmpeg -y -i "$SCRATCH/video_v9_raw.mp4" -i "$SCRATCH/audio_v9.wav" \
    -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 \
    -shortest -movflags +faststart \
    "$PKG/v9FixedFinal.mp4"
echo "Master 16:9 done: $PKG/v9FixedFinal.mp4"
echo ""

# Step 4: TikTok 9:16 (native portrait recomposition — no black bars)
echo "[4/4] Creating 9:16 portrait version..."
python3 "$HERE/make_portrait.py" "$PKG/v9FixedFinal.mp4" "$PKG/v9FixedFinal_9x16.mp4"
echo "9:16 done: $PKG/v9FixedFinal_9x16.mp4"
echo ""

echo "=== ALL DONE ==="
echo "Master 16:9: $PKG/v9FixedFinal.mp4"
echo "Portrait 9:16: $PKG/v9FixedFinal_9x16.mp4"
