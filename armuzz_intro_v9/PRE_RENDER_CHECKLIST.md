# Pre-Render Checklist — Armuzz v9FixedFinal

Dibuat: 28 Nov 2026 · sebelum render final

---

## A. Yang sudah PASS

| Item | Status |
|---|---|
| 100 gambar di `references/AssetsReferences` | ✅ 100 (81 jpg + 15 jpeg + 4 png) |
| Semua 100 masuk frame (grid 10×10) | ✅ 0 sel kosong |
| Emote 😜 (inline 44px + besar 104px) | ✅ |
| Hook fade bersih (tanpa teks dobel) | ✅ |
| HUD debug tidak lagi menimpa UI | ✅ |
| Outro blok kontak (lokasi+flag, TikTok, search, Follow) | ✅ |
| 9:16 native portrait (tanpa black bar) | ✅ |
| Audio balance (RMS 0.166–0.228, peak -1 dBFS) | ✅ |
| Durasi 28.5s (< 30s) | ✅ |
| 60fps, 1710 frame | ✅ |
| Kartu hero tidak keluar frame | ✅ |
| Label kartu terbaca (band di foto) | ✅ |

---

## B. Diperbaiki pada audit pra-render ini

| Masalah | Perbaikan |
|---|---|
| Kanvas putih kosong 5.2–6.0s | `ARMUZZ` mulai mengetik 6.2 → **5.45** |
| Zona merah kosong 11.2–12.8s | partikel mulai lebih dekat (radius 350–1100 → **180–700**), durasi assembly 1.1–1.8 → **0.9–1.5**, `T_ASM` 15.0 → **14.65** |
| X terlalu blow-out | brightness 1.02/0.32 → **0.90/0.26** |
| Mascot kepotong di tepi kanan saat transisi drop | fade-out dimajukan 15.15 → **14.72** (selesai 14.94, sebelum blend 15.0) |
| Wall muncul terlalu awal + label nabrak kartu | reveal 16.70 → **16.92** (0.55s), label hanya 16.9–17.4 |

---

## C. Sisa minusan (perlu keputusan / diterima)

1. **X hold ±3 detik (13.5–16.5s)** — secara desain ini bagian drop; kalau terasa
   lama, bisa dipotong 0.5s tapi akan menggeser beat kartu.
2. **Mascot masih terlihat "melayang"** di 3.0–5.2s (di atas bezel editor).
   Ini karena konsep 3D fly-through, bukan bug. Kalau mau, bisa ditambah
   bayangan tanah yang lebih tegas — tapi aset maskot tidak boleh diubah.
3. **Cutout outro gelap saat fade-in** (22.3–23.2s) — efek fade, bukan bug.
4. **Sandal di cutout** — aset asli, belum diubah.
5. **Tagline `Idea. Execute. Results,`** pakai koma (sesuai aslinya).

---

## D. Preview

```
cd armuzz_intro_v9/preview
python3 -m http.server 8765 --bind 127.0.0.1
```
Buka: `http://127.0.0.1:8765`

- 39 frame 16:9 (interval 0.75s) + 10 frame 9:16
- frame diambil dari `render_frame()` yang sama dengan video final
- timeline, scene marker, play/scrub

Regenerate:
```
python3 make_preview.py 0.75
```

---

## E. Render final

```
bash render_all_v9.sh
```
Output:
- `../v9FixedFinal.mp4` (1280×720 60fps)
- `../v9FixedFinal_9x16.mp4` (1080×1920 60fps)

Estimasi: ±30 menit + ±20–25 menit.
