#!/usr/bin/env python3
"""verify_v11.py — verifikasi numerik Armuzz Intro v11 (bukan klaim).

Usage: python3 verify_v11.py FILE.mp4 [--json out.json]
Checks:
  1. Container: durasi, fps, resolusi, jumlah frame
  2. Audio: integrated LUFS + true peak (ebur128)
  3. Motion: frame-diff => zona statis terpanjang
  4. Void: fraksi piksel gelap => zona kosong terpanjang
  5. Edge luminance (tidak ada frame yang tepinya hitam total kecuali fade)
  6. Loop: beda frame pertama vs terakhir
  7. Beat sync kartu: puncak brightness lokal vs CARD_T
  8. QRIS: decode QR dari frame 28.2s
"""
import json
import math
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
try:
    from warpmap import CARD_T
except Exception:
    CARD_T = [17.440, 17.984, 18.522, 19.069, 19.608]


def probe(path):
    j = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json",
         "-show_format", "-show_streams", path],
        capture_output=True, text=True, check=True).stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    num, den = v["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    return {
        "duration": float(j["format"]["duration"]),
        "width": v["width"], "height": v["height"], "fps": fps,
        "nb_frames": int(v.get("nb_frames", 0)),
        "vcodec": v["codec_name"], "acodec": a["codec_name"] if a else None,
        "sample_rate": int(a["sample_rate"]) if a else None,
        "size_bytes": int(j["format"]["size"]),
    }


def loudness(path):
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", path,
         "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True)
    txt = p.stderr
    I = TP = LRA = None
    m = re.findall(r"I:\s+(-?\d+\.\d+)\s+LUFS", txt)
    if m:
        I = float(m[-1])
    m = re.findall(r"True peak:\s+Peak:\s+(-?\d+\.\d+)\s+dBFS", txt)
    if m:
        TP = float(m[-1])
    m = re.findall(r"LRA:\s+(-?\d+\.\d+)\s+LU", txt)
    if m:
        LRA = float(m[-1])
    return {"integrated_lufs": I, "true_peak_dbfs": TP, "lra_lu": LRA}


def frames_small(path, w=256, h=144):
    p = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={w}:{h}",
         "-f", "rawvideo", "-pix_fmt", "gray", "-"],
        capture_output=True)
    n = len(p.stdout) // (w * h)
    return np.frombuffer(p.stdout[:n * w * h], np.uint8).reshape(n, h, w)


def runs(mask):
    """Longest consecutive True run -> (length, start_index)."""
    best = (0, 0)
    cur = 0
    start = 0
    for i, v in enumerate(mask):
        if v:
            if cur == 0:
                start = i
            cur += 1
            if cur > best[0]:
                best = (cur, start)
        else:
            cur = 0
    return best


def main():
    path = sys.argv[1]
    out = {"file": path}
    out["probe"] = probe(path)
    fps = out["probe"]["fps"]
    out["audio"] = loudness(path)

    f = frames_small(path).astype(np.float32)
    if len(f) == 0:
        print("no frames decoded"); sys.exit(2)
    out["decoded_frames"] = int(len(f))
    mean_lum = f.mean((1, 2))
    out["mean_lum"] = {"min": round(float(mean_lum.min()), 2),
                       "max": round(float(mean_lum.max()), 2),
                       "std": round(float(mean_lum.std()), 2)}

    # motion
    diff = np.abs(np.diff(f, axis=0)).mean((1, 2))
    static = diff < 0.35
    rl, rs = runs(static)
    out["static_zone"] = {"max_run_s": round(rl / fps, 3),
                          "start_s": round(rs / fps, 3)}
    out["motion"] = {"mean_diff": round(float(diff.mean()), 3),
                     "p95_diff": round(float(np.percentile(diff, 95)), 3)}

    # dark void
    dark = mean_lum < 12.0
    dl, ds = runs(dark)
    out["dark_zone"] = {"max_run_s": round(dl / fps, 3),
                        "start_s": round(ds / fps, 3)}
    out["dark_frames_pct"] = round(100.0 * float(dark.mean()), 2)

    # edge luminance
    e = 12
    edges = np.concatenate([f[:, :e, :].reshape(len(f), -1),
                            f[:, -e:, :].reshape(len(f), -1),
                            f[:, :, :e].reshape(len(f), -1),
                            f[:, :, -e:].reshape(len(f), -1)], axis=1)
    edge_lum = edges.mean(1)
    out["edge_lum"] = {"min": round(float(edge_lum.min()), 2),
                       "p05": round(float(np.percentile(edge_lum, 5)), 2)}

    # loop: first vs last frame (both should be near-black after fade)
    out["loop_diff"] = round(float(np.abs(f[0] - f[-1]).mean()), 3)

    # beat sync of card flashes: local brightness peak near CARD_T
    beat = []
    for ct in CARD_T:
        i0 = max(0, int((ct - 0.12) * fps)); i1 = min(len(f), int((ct + 0.20) * fps))
        if i1 <= i0:
            continue
        seg = mean_lum[i0:i1]
        amax = int(np.argmax(seg))
        peak_t = (i0 + amax) / fps
        beat.append({"card_t": round(ct, 3), "peak_t": round(peak_t, 3),
                     "delta_ms": round((peak_t - ct) * 1000, 1)})
    out["card_flash_sync"] = beat

    # QRIS decode on decoded frame nearest 28.2s via full-res extract
    qr = {"ok": False}
    try:
        import cv2
        p = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", "28.2", "-i", path,
             "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
            capture_output=True, check=True)
        img = cv2.imdecode(np.frombuffer(p.stdout, np.uint8), cv2.IMREAD_COLOR)
        det = cv2.QRCodeDetector()
        ok, pts = det.detect(img)
        qr["ok"] = bool(ok)
        if ok:
            data, _, _ = det.detectAndDecode(img)
            qr["prefix"] = (data or "")[:60]
    except Exception as ex:
        qr["error"] = str(ex)
    out["qris"] = qr

    print(json.dumps(out, indent=2, ensure_ascii=False))
    if "--json" in sys.argv:
        dst = sys.argv[sys.argv.index("--json") + 1]
        with open(dst, "w") as fh:
            json.dump(out, fh, indent=2, ensure_ascii=False)
        print(f"\nwrote {dst}")


if __name__ == "__main__":
    main()
