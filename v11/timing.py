#!/usr/bin/env python3
# timing.py v9 — Lagu AUD-20261112-WA0942 dari detik 0 (bukan X-COOL).
# Grid 8th-note: G0=2.23s, P=0.2716s.  Drop = G(34) = 11.464s.
# Durasi video: 28.5 detik, 60 FPS.

G0, P = 2.23, 0.2716
def B(k): return round(G0 + P * k, 3)

BEAT   = P             # 0.2716 s per 8th-note
GRID0  = G0
DROP   = B(34)         # 11.464s — drop lagu

# Maskot mendarat tepat di beat (koordinat waktu ORIG/animasi, bukan video)
LAND = [B(5), B(6), B(7), B(8), B(9), B(12), B(18), B(25)]
# Maskot lepas: beat sebelumnya atau timing manual
TAKE = [2.42] + [round(LAND[i] - 0.44, 3) for i in (1, 2, 3, 4)] + [6.27, 9.85, 13.9]

# Musik AUD-20261112-WA0942 dimulai di detik 0 lagu (bukan offset)
MUSIC_START = 0.0
