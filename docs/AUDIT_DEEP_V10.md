# AUDIT MENDALAM — v9FixedFinal

**Tanggal:** 28 Nov 2026, 21:30 WIB
**Objek:** `v9FixedFinal.mp4` (16:9) & `v9FixedFinal_9x16.mp4` (9:16)
**Metode:** decode frame → metrik per frame, analisis audio 20ms, uji korelasi, uji tepi.

---

## 1. Integritas file

| Properti | 16:9 | 9:16 |
|---|---|---|
| Resolusi | 1280×720 | 1080×1920 |
| FPS | 60/1 | 60/1 |
| Frame | 1710 | 1710 |
| Durasi | 28.500s | 28.500s |
| Video | H.264 | H.264 |
| Audio | AAC 48kHz stereo | AAC 48kHz stereo |
| Ukuran | 15.05 MB | 18.82 MB |
| Bitrate | ~4.0 Mbps | ~5.3 Mbps |

---

## 2. Kualitas gambar (428 sampel, interval 67ms)

| Metrik | 16:9 | 9:16 |
|---|---|---|
| Luminance min/max/mean | 0.0 / 151 / 54.9 | 10.0 / 159 / 65.5 |
| Frame overexposed (>245) | 0 | 0 |
| Frame hitam (lum<8) | 6 (28.20–28.53s, fade-out disengaja) | 0 |
| Motion min / p10 / median | 0.00 / 0.68 / 2.60 | 0.00 / 0.41 / 1.74 |

**Tepi frame (deteksi black bar):**

| Sisi | 16:9 | 9:16 |
|---|---|---|
| atas | 22.4 | 47.0 |
| bawah | 13.7 | 47.5 |
| kiri | 15.5 | 43.6 |
| kanan | 12.2 | 43.1 |

Tidak ada bar hitam. Area bawah 9:16 (1700–1920px) luminance **47.5**, bukan hitam.

---

## 3. Dinamika per bagian (sampling 0.25s)

| Rentang | avg diff | min | max | status |
|---|---|---|---|---|
| 0.0–2.6s Hook | **22.25** | 2.62 | 96.2 | hidup |
| 2.6–9.3s Editor | **23.81** | 5.51 | 55.5 | hidup |
| 9.3–11.5s Identity | **25.07** | 15.7 | 35.8 | hidup |
| 11.5–16.5s X | **11.69** | 1.99 | 56.9 | **fixed** (dulu 1.45) |
| 16.5–21.0s Wall | **27.12** | 3.78 | 100.9 | sangat hidup |
| 21.0–28.5s Outro | **4.53** | 1.41 | 45.4 | paling tenang |

**Zona statis ≥1s:** hanya **21.50–22.25s** (0.75s) — jeda antara wall keluar dan teks outro masuk.

---

## 4. Audio

| Metrik | Nilai |
|---|---|
| Peak | 0.830 (tanpa clipping) |
| Clip (>0.999) | 0 sampel |
| RMS min/max | 0.050 / 0.448 |
| Window sunyi (<0.02) | **tidak ada** |
| Drop audio | onset **11.460s** |
| Drop visual | puncak diff **11.433s** |
| **Selisih A/V** | **27 ms** (≈1.6 frame @60fps) |

---

## 5. Verifikasi konten

### 5.1 Layar VS Code (Frame7-11ReferenceBackground.jpg)
Korelasi kanvas render vs foto asli (kode langsung, bukan video):

| waktu video | korelasi |
|---|---|
| 6.4s | −0.04 |
| 7.2s | +0.58 |
| **7.6s** | **+0.92** |
| 8.0s | +0.83 |
| 8.5s | +0.74 |
| 8.9s | +0.69 |
| 9.4s | −0.08 |

Jendela tampil: **7.2–8.9s**. Subagent NVIDIA (free) mengonfirmasi 92% dengan
bukti `class LoginPage extends StatefulWidget`, terminal `flutter run`,
tooltip `...\lib\pages\register_page.dart`.

### 5.2 Wall 100 foto
Edge-density (kekayaan detail):

| frame | edge-density |
|---|---|
| 18.0s (wall) | **13.47** |
| 22.0s (outro) | 0.69 |

Wall 19.5× lebih detail → 100 ubin hadir, bukan latar polos.

### 5.3 Outro
Blok kontak terverifikasi visual + subagent: lokasi + 🇮🇩, `@armusfanz (TikTok)`,
`Search: aryamusthofa`, tombol `Follow`.

---

## 6. Cacat yang masih ada (jujur)

| # | Temuan | Dampak |
|---|---|---|
| 1 | Outro 21–28.5s jauh lebih tenang (4.53 vs 20+) | terasa seperti "berhenti" walau tidak beku |
| 2 | Jeda statis 21.50–22.25s (0.75s) | ruang kosong sebelum teks mulai |
| 3 | Pantulan wajah di layar VS Code | dari foto asli (bisa di-blur) |
| 4 | Maskot terlihat melayang 3–8s | konsep 3D fly-through |
| 5 | Cutout outro pakai sandal | aset asli |

---

## 7. Kesimpulan

- Semua target teknis terpenuhi: 60fps, 1710 frame, 28.5s, AAC 48k, tanpa clipping.
- Tidak ada black bar (16:9 maupun 9:16).
- Tidak ada frame overexposed.
- Drop audio-video selisih 27 ms → praktis sinkron.
- X yang tadinya beku: **1.45 → 11.69** (8× lebih hidup).
- 100 foto terverifikasi, layar VS Code terverifikasi.
- Sisa kelemahan utama: outro terlalu tenang (poin 1 & 2).

---

## 8. Optimasi outro (28 Nov, 22:30)

| Perubahan | Sebelum | Sesudah |
|---|---|---|
| Ken Burns zoom+pan (basis `tv`) | tidak ada | 1.00→1.055 + drift 12/7 px |
| Light sweep | 1 arah, 26, 0.22/s | 2 arah, 42+18, 0.38/s |
| CTA pulse | 3.5% | 5.5% |
| Cutout sway | 6 px | 11 px |
| Breath | 0.018 | 0.024 |
| Mulai outro | 21.70s | **21.10s** (jeda 0.75s hilang) |
| Teks masuk | 21.8–24.25s | 21.16–23.58s |

**Hasil uji potongan (21.0–28.4s):**

| Metrik | Sebelum | Sesudah |
|---|---|---|
| avg diff | 4.53 | **7.94** |
| min | 1.41 | **3.02** |
| sampel statis (<2.0) | 8 | **0** |

Uji render potongan: 450 frame dalam 3m37s.

---

## 9. Penuntasan v9 (29 Nov 2026)

### 9.1 Motion portrait
`make_portrait.py` sebelumnya tidak punya motion di outro. Ditambahkan:
`_kenburns()` (zoom+pan), `_sweep()` (2 arah), CTA pulse 5.5%, cutout sway 11px.
Outro portrait mulai 21.45s (dari 21.6s), card fade-out 21.15–21.45.

| 9:16 | Sebelum | Sesudah |
|---|---|---|
| avg diff | 14.01 | **15.17** |
| min | 0.16 | **1.42** |
| sampel statis | 15/113 | **6/113** |
| statis di outro 24.5s | 0.16 | **hilang** |

Sisa 6 titik = transisi 0.25s (0.75s hook, 14.5–14.75, 20.25–20.75).

### 9.2 Audio −14 LUFS
| File | Sebelum | Sesudah |
|---|---|---|
| 16:9 | −13.95 LUFS, TP **+0.95** | **−14.09 LUFS, TP −1.01** |
| 9:16 | −13.96 LUFS, TP **+0.95** | **−14.08 LUFS, TP −1.12** |

True peak sebelumnya di atas 0 dBTP (risiko clipping di platform) → sudah diperbaiki.

### 9.3 Deliverable tambahan
- `exports/v9FixedFinal_1x1.mp4` — 1080×1080, feed IG
- `exports/v9FixedFinal.srt` — subtitle 4 cue
- `exports/thumb_wall.png`, `thumb_outro.png` — kandidat thumbnail
- `HANDOFF_V10.md` — dokumen lanjutan ke chat/agent lain

### 9.4 Status akhir
| Metrik | 16:9 | 9:16 |
|---|---|---|
| avg diff | 18.47 | 15.17 |
| min diff | 2.10 | 1.42 |
| sampel statis | **0/113** | 6/113 |


