#!/usr/bin/env python3
"""v10 — pelacak pantulan wajah di layar VS Code (7–9 s).
SIFT cocokkan foto referensi ↔ frame video → homografi → mask elips ter-warp.
Hasil: facemask.npz (mask 8-bit 360x640 per frame, indeks frame 60fps)."""
import sys, subprocess, numpy as np, cv2
SRC, REF, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
T0, T1, FPS, W, H = 6.9, 9.2, 60, 1280, 720
ref = cv2.imread(REF); S = 0.25                                   # 4608x3456 → 1152x864
ref_s = cv2.resize(ref, None, fx=S, fy=S, interpolation=cv2.INTER_AREA)
g_ref = cv2.cvtColor(ref_s, cv2.COLOR_BGR2GRAY)
# mask elips (koordinat foto asli): wajah + tangan + bahu pantulan
m = np.zeros(g_ref.shape, np.uint8)
cv2.ellipse(m, (int(2765*S), int(1640*S)), (int(880*S), int(760*S)), 0, 0, 360, 255, -1)
m = cv2.GaussianBlur(m, (0, 0), 70*S).astype(np.float32) / 255.0
sift = cv2.SIFT_create(2500)
kr, dr = sift.detectAndCompute(g_ref, None)
bf = cv2.BFMatcher()
n = int((T1 - T0) * FPS); out = np.zeros((n, 360, 640), np.uint8); ok = np.zeros(n, bool)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(T0), "-i", SRC, "-t", str(T1 - T0),
                      "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
for i in range(n):
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    kf, df = sift.detectAndCompute(g, None)
    if df is None or len(kf) < 20: continue
    good = [a for a, c in bf.knnMatch(dr, df, k=2) if a.distance < 0.72 * c.distance] if len(kf) > 2 else []
    if len(good) < 14: continue
    src = np.float32([kr[a.queryIdx].pt for a in good]).reshape(-1, 1, 2)
    dst = np.float32([kf[a.trainIdx].pt for a in good]).reshape(-1, 1, 2)
    Hm, inl = cv2.findHomography(src, dst, cv2.RANSAC, 4.0)
    if Hm is None or inl.sum() < 14: continue
    w = cv2.warpPerspective(m, Hm, (W, H))
    out[i] = cv2.resize((w * 255).astype(np.uint8), (640, 360), interpolation=cv2.INTER_AREA); ok[i] = True
p.stdout.close(); p.wait()
print("tracked", ok.sum(), "/", n, "frames; first/last ok:", np.where(ok)[0][[0, -1]] / FPS + T0 if ok.any() else None)
np.savez_compressed(OUT, mask=out, ok=ok, t0=T0, fps=FPS)
