#!/usr/bin/env python3
"""Verifikasi v10 dengan angka. Usage: python3 verify_v10.py  (jalankan di folder berisi mp4 v10 + v9 pembanding)"""
import subprocess, json, numpy as np, cv2, sys
U = "/mnt/user-data/uploads/"
FILES = {"16x9": ("Armuzz_Intro_v10_16x9.mp4", U + "v9FixedFinal.mp4", 1280, 720, (0, 0, 1280, 720)),
         "9x16": ("Armuzz_Intro_v10_9x16.mp4", U + "v9FixedFinal_9x16.mp4", 1080, 1920, (0, 622, 1080, 608)),
         "1x1": ("Armuzz_Intro_v10_1x1.mp4", U + "v9FixedFinal_1x1.mp4", 1080, 1080, (0, 236, 1080, 608)),
         "4x5": ("Armuzz_Intro_v10_4x5.mp4", None, 1080, 1350, (0, 371, 1080, 608))}
def frames(f, W, H, step=4):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-vf", f"select='not(mod(n\\,{step}))'", "-vsync", "0",
                          "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    out = []
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H: break
        out.append(np.frombuffer(b, np.uint8).reshape(H, W))
    return out
def probe(f):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream=codec_type,width,height,r_frame_rate,nb_read_frames,duration",
                                   "-of", "json", f], stdout=subprocess.PIPE, text=True).stdout)["streams"]
    v = [s for s in j if s["codec_type"] == "video"][0]; a = [s for s in j if s["codec_type"] == "audio"][0]
    return dict(res=f'{v["width"]}x{v["height"]}', fps=v["r_frame_rate"], frames=int(v["nb_read_frames"]), dur_v=float(v["duration"]), dur_a=float(a["duration"]))
def loud(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "loudnorm=I=-14:TP=-1.5:print_format=json", "-f", "null", "-"], stderr=subprocess.PIPE, text=True).stderr
    j = json.loads(r[r.rindex("{"):]); return dict(LUFS=float(j["input_i"]), TP=float(j["input_tp"]))
FMT_CARD_ONLY = lambda k: k == "4x5"
res = {}
for k, (f, old, W, H, card) in FILES.items():
    r = probe(f); fr = frames(f, W, H); r.update(loud(f))
    L = np.array([x.mean() for x in fr]); r["lum_mean"] = round(float(L.mean()), 1)
    e = [np.mean([x[:8].mean(), x[-8:].mean(), x[:, :8].mean(), x[:, -8:].mean()]) for x in fr]; r["edge_lum_min_(t<28)"] = round(float(min(e[:-8])), 1)
    cx, cy, cw, ch = card; cr = [x[cy:cy + ch, cx:cx + cw] for x in fr] if FMT_CARD_ONLY(k) else fr
    d = np.array([np.abs(a.astype(np.int16) - b.astype(np.int16)).mean() for a, b in zip(cr[:-1], cr[1:])])  # tiap 4 frame (=67 ms)
    r["static_zones_>=1s"] = int(sum(1 for i in range(len(d) - 15) if d[i:i + 15].max() < 2.0))
    r["loop_diff_last_vs_first"] = round(float(np.abs(fr[-1].astype(np.int16) - fr[0].astype(np.int16)).mean()), 2)
    if old:                                                       # ketajaman area wajah 7.3–8.0 s (laplacian var), v9 vs v10
        ro = frames(old, W, H); cx, cy, cw, ch = card; i = int(7.6 * 15)
        def sharp(g): x0, y0 = cx + int(cw * .55), cy + int(ch * .22); return float(cv2.Laplacian(g[y0:y0 + int(ch * .4), x0:x0 + int(cw * .3)], cv2.CV_64F).var())
        r["face_sharp_v9→v10"] = [round(sharp(ro[i]), 1), round(sharp(fr[i]), 1)]
        r["avg_diff_vs_v9_outside_fx"] = round(float(np.mean([np.abs(a.astype(np.int16) - b.astype(np.int16)).mean() for a, b in zip(fr[40:100], ro[40:100])])), 3)
    res[k] = r; print(k, json.dumps(r, ensure_ascii=False), flush=True)
json.dump(res, open("verify_v10.json", "w"), indent=1, ensure_ascii=False)
