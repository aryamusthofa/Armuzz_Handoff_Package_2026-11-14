# Waktu bersama untuk video & audio. Lagu "X-COOL (Super Slowed)": 103.4 BPM, beat = 0.58 dtk,
# drop keras di 51.19 dtk lagu -> dipetakan ke detik 15.2 video (reveal). Maka lagu dimulai di 35.99 dtk.
MUSIC_START = 35.99
BEAT = 0.58
GRID0 = 0.11            # beat pertama di video = 36.10 (lagu) - 35.99
def B(k): return round(GRID0 + BEAT * k, 3)
DROP = B(26)            # 15.19
LAND = [B(5), B(6), B(7), B(8), B(9), B(12), B(18), B(25)]     # maskot mendarat tepat di beat
TAKE = [2.42] + [round(LAND[i] - 0.44, 3) for i in (1, 2, 3, 4)] + [6.27, 9.85, 13.9]
