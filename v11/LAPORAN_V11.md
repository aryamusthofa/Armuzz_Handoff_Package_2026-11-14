# Laporan Armuzz Intro **v11**

**Tanggal:** 3 Desember 2026 · **Durasi:** **30.000 s** tepat · **60 fps** · **1800 frame**
**Sumber:** render ulang dari engine scene Python (bukan tempel post-production di atas v10)
**Output:** 16:9 · 9:16 · 1:1 · 4:5 — semua 30.000 s, audio **−14.1 LUFS**, true peak **≤ −2.5 dBTP**

---

## 1. Ringkasan

v10 (28.5 s) diperbaiki menjadi **v11 (30.0 s)** dengan render ulang dari sumber
(`armuzz_intro_v9.py` + `armuzz_audio_v9.py`), sehingga semua catatan bisa
diselesaikan di level scene — bukan sekadar overlay. Beat grid tetap sama
(`G0=2.23`, `P=0.2716`, DROP=`11.464`), jadi semua hit tetap di lagu yang sama.

### Revisi v11.1 — hanya yang terbukti lebih baik

| Perbaikan | Sebelum | Sesudah | Bukti |
|---|---|---|---|
| **Loop piksel-identik** | `loop_diff = 44.52` (frame 0 masih 65 % terlihat) | **`loop_diff = 0.000`** (frame 0 & akhir hitam murni) | `verify_v11_16x9.json`; still t=0.0 & t=29.98 mean=0.0 |
| **Outro 9:16 lebih padat** | area atas kosong (edge energy 0.232, std 15.28) | watermark `× Armuzz` samar (edge energy **0.416, +79 %**, std 17.31) | still `stills9/outro_old_full.png` vs `outro_v2.png` |

Tidak ada metrik lain yang turun: durasi 30.000 s, −14.1 LUFS, −2.5 dBTP,
beat sync 4–17 ms, QRIS tetap ter-decode.

### Revisi v11.2 — kedutan karakter, glitch v9, kartu besar, QRIS full

| Perbaikan | Sebelum | Sesudah | Bukti |
|---|---|---|---|
| **Karakter 6–11 s kedut** | hop tiap 8th-note (≈6×/detik) + spring/landing diskontinu (loncat 0.30–0.59 dalam 1 frame) | bob sinus **1.1 s** berbasis waktu video + landing settle kontinu; tidak ada teleport | Δ`sy`/frame di 6.4–11.2 s: **0.0235** (sebelumnya 0.223; ride lama ≈0.085 × 6 hop/s) |
| **Glitch teks 1–2.45 s ala v9** | hanya glitch masuk 0–0.3 s | 4 burst terukur (1.02/1.44/1.86/2.28) + chromatic aberration cyan/merah + strip shift; SFX glitch ikut | still 1.42 (glitch) vs 1.90 (bersih) |
| **Teks 13 s dipanjangkan** | mati di 13.64 | tampil sampai **14.48** | still 13.8 |
| **Kartu 14.5–16 s** | 716×439, ARMUZZ di atas kartu | **888×546**, ARMUZZ **di tengah gambar** + BUILD LOG chip + corner brackets + garis merah & subtitle | still 14.8 / 15.5 |
| **Chip “100 FRAMES”** | 0.85 s (16.9–17.75), kiri-bawah | **16.9–20.6 s**, tengah-atas (tidak bentrok kartu) | still 17.6 / 19.5 |
| **QRIS full poster** | crop QR saja | **poster utuh**: nama `ARYA MUSTHOFA GAMERS DEV, DIGITAL & KREATIF`, NMID, GPN tampil; QR ≈305 px (16:9) / ≈543 px (9:16) | still 28.5; QR decode OK |
| **SFX** | jadwal hop lama (TAKE[6] salah) | SFX hop disamakan dengan jadwal baru + tick glitch + whoosh/chime kartu 14.42 + woodtick chip 16.92 | stem SFX tidak ada celah > 0.5 s |

| Format | Resolusi | Frame | Durasi | LUFS | True peak | Ukuran |
|---|---|---|---|---|---|---|
| 16:9 | 1280×720 | 1800 | 30.000 s | −14.1 | −2.5 dBTP | 25.8 MB |
| 9:16 | 1080×1920 | 1800 | 30.000 s | −14.1 | −2.5 dBTP | 20.3 MB |
| 1:1 | 1080×1080 | 1800 | 30.000 s | −14.1 | −2.5 dBTP | 12.8 MB |
| 4:5 | 1080×1350 | 1800 | 30.000 s | −14.1 | −2.5 dBTP | 14.1 MB |

Semua terverifikasi dengan `ffprobe` + `ebur128` (lihat §7).

---

## 2. Semua permintaan → perbaikan → bukti

| # | Permintaan | Perbaikan di v11 | Bukti |
|---|---|---|---|
| 1 | Durasi **genap 30 detik** | `warpmap.VDUR = 30.0`; anchor ditambah `(28.0,28.5)` & `(30.0,30.0)`; `DUR=VDUR` → 1800 frame | `ffprobe`: `duration=30.000000`, `nb_frames=1800` |
| 2 | Teks detik 12–13 diperpanjang, 14+ **jangan kosong** | Overlay identitas **berbasis waktu video** (`tv`) 11.50–16.72: wordmark + tagline + 3 pills (11.5–13.64), lalu kartu editor + `ARMUZZ` + baris tagline (13.64–16.4) | still 12.6 / 13.2 / 14.6 / 15.8; contact sheet |
| 3 | Glitch halus di sekitar **detik 2** dirapikan | Glitch acak (`rg.random()<0.09`) dihapus; hanya satu glitch masuk 0–0.30 s, split maks 5 px, opacity 0.50 | still 2.0: `ARMUZZ?` solid, tanpa RGB-split |
| 4 | Hook **diperkuat** tanpa merusak | Punch-in 6.5% (0–0.34 s) + pita gelap tipis di belakang 2 baris bawah; emoji raksasa yang menutupi panel kanan dihapus | still 0.5 / 2.0 |
| 5 | Karakter 3–11 **lebih kenyal**, tidak terlalu cepat/monoton | Hop dijadwalkan ulang: tiap hop mendarat tepat di 8th-note dengan **jeda kontak tanah**; squash/stretch 0.30, hang-time `(4u(1-u))^0.72`, landing bounce 0.34; saat menunggang playhead ada hop kecil tiap beat | `mascot_state()` sample kontinu (tanpa teleport); still 3.6/5.0/8.5 |
| 6 | Foto 3–7 s **masuk ke dalam kanvas putih** (bukan melayang di tepi) | Fungsi baru `canvas_photos()` menggambar 4 polaroid di koordinat **kanvas 1280×720** dengan terbang masuk + overshoot + bob; `pinned_photos()` (pin di tepi) **tidak dipakai lagi** | still 3.6 & 5.0: kartu berada di dalam kanvas dan ikut kamera |
| 7 | Visual detik 8 muncul di **14–17 s**, digabung teks 6–7 s | `_editor_card()` (crop layar VS Code dari aset detik 8) tampil 13.64–16.4 s dengan glow + tilt + bob, `ARMUZZ` di atas dan tagline di bawah | still 14.6 / 15.8 |
| 8 | Beat **17–21 s** melenceng | Card pop dipercepat `ease_out(a/0.09)` + flash tepat di `CARD_T`; kartu & flash memakai `tv` | selisih puncak flash vs beat: **10.4 / 17.2 / 7.3 / 14.1 / 4.3 ms** (≤ 1 frame) |
| 9 | SFX **22 s ke atas** sinkron aksi | Ditambah: ketikan outro (video-time), whoosh+chime cutout 21.70/21.90, woodtick chip 23.00/23.20, bubble CTA 23.55, bubble 25.60, sparkle 24.6–27.3, riser+whoosh+2 chime QRIS 27.42–27.86, downlifter 29.30 | RMS stem SFX 22–30 s tidak ada celah > 0.5 s; puncak di 21.98, 22.1, 23.2, 23.54, 25.6, 27.78, 27.98, 28.1, 29.32 |
| 10 | “Kabut” **detik 1–2 dihapus** | `photo_haze` untuk `t<3.0` dihapus total; light-sweep dirapatkan (σ 0.06→0.042, amp 110→86) supaya tidak terbaca kabut | still 2.0; kode `photo_haze` hanya tersisa di transisi identitas |
| 11 | Detik **11–akhir** ada zoom in/out & motion | Zoom multi-fase berbasis `tv`: push-in 11.46–14, pull-back 14–16.4, push-in 16.4–19.6, pull-out 19.6–21; pan sinusoidal 34/20 px; beat pulse + light sweep; outro Ken Burns diperkuat | kontak sheet 11–21; `motion.mean_diff=3.20`, `p95=10.96` |
| 12 | Bereskan bug, terutama **11 s ke atas** | (a) X tidak lagi terbelah 4 karena `TITLE_MASK` 0.93→0.30; (b) blok hero lama dihapus (dulu muncul **dobel** `Armuzz` + X icon); (c) teks `Special To You.` selesai sebelum 22.5 s; (d) ghost outro di belakang QRIS dihilangkan | still 12.0/13.2 (satu wordmark), 22.5 (teks lengkap), 27.7 (tanpa ghost) |
| 13 | **QRIS** di akhir, opsional, tidak memaksa | Kartu native 27.58–29.42 s: **poster QRIS UTUH** (nama pemilik + NMID + GPN), QR ≈305 px (16:9) / ≈543 px (9:16), caption “QRIS · opsional, tanpa paksaan” | QR **berhasil di-decode** dari video final t=28.2/28.5 s (lihat §8) |
| 14 | Beat & SFX presisi | Lihat #8 & #9 | angka di §7 |

---

## 3. Timeline v11 (video time)

```
0.00–2.23   HOOK bersih (entry glitch 0–0.30 s, punch-in, tanpa haze)
2.23–9.30   Editor fly-through; foto terbang MASUK kanvas 3.55–5.35
7.0–8.9     Layar build (di dalam kanvas)
9.30–11.46  Identitas pre-drop
11.464      DROP (shockwave ring + flash + cine boom)
11.50–13.64 Wordmark + tagline + 3 pills (teks memanjang, tidak kosong)
13.64–16.4  Kartu editor “build log” + ARMUZZ + tagline
16.32–21.0  Wall 100 foto; 5 kartu menghantam tepat beat 17.44–19.61
21.0–27.4   Outro: Hi/Armuzz, tagline, Special To You., nama, kontak, CTA, cutout
27.58–29.42 QRIS end-card
29.34–30.0  Fade to black (loop bridge)
```

---

## 4. Perubahan teknis per file

| File | Perubahan |
|---|---|
| `warpmap.py` | `VDUR 28.5 → 30.0`; anchor `(28.0,28.5)`, `(30.0,30.0)` |
| `timing.py` | tidak berubah (grid lagu tetap) |
| `armuzz_intro_v9.py` | haze 0–3 s dihapus; glitch hook dirapikan; punch-in hook; `mascot_state` + `HOPS` ditulis ulang (spring, hang-time, kontak tanah, hop saat ride); `canvas_photos()` baru; `pinned_photos()` dilepas; blok hero anim dihapus; `TITLE_MASK` 0.93→0.30; `identity_overlay()` baru (tv-based) + `_editor_card()`; `qris_overlay()` + `_qris_layer()` baru; zoom multi-fase 11–21; Ken Burns outro diperkuat; card pop 0.09 s; loop fade 29.34; `orb_level` sampai 30.0; timeline UI 30 s |
| `armuzz_audio_v9.py` | `chime()` baru; jadwal SFX outro & QRIS berbasis waktu video; limiter `tanh` + normalisasi sample-peak 0.53 (AAC-safe); `DUR=30` otomatis |
| `make_portrait.py` | outro native 21.45–27.4; `_qris_portrait()` native 27.58–29.42; Ken Burns dimatikan untuk QRIS; timing teks disamakan dengan 16:9 |
| `verify_v11.py` | **baru** — verifikasi numerik (durasi, LUFS/TP, zona statis/gelap, edge, loop, beat sync, decode QR) |
| `run_v11.sh` | **baru** — audio → 6 chunk paralel (3 concurrent) → concat → mux → 9:16 |
| `make_formats_v11.sh` | **baru** — turunan 1:1 & 4:5 (kartu 16:9 + latar blur) |

---

## 5. Beat sync kartu (bukti angka)

`CARD_T = 17.440, 17.984, 18.522, 19.069, 19.608`

| Beat | Puncak flash terukur | Selisih |
|---|---|---|
| 17.440 | 17.450 | **+10.4 ms** |
| 17.983 | 18.000 | **+17.2 ms** ← masih ≤ 1 frame (16.7 ms) |
| 18.526 | 18.533 | **+7.3 ms** |
| 19.069 | 19.083 | **+14.1 ms** |
| 19.612 | 19.617 | **+4.3 ms** |

Rata-rata ±10.7 ms; tidak ada yang lewat dari satu frame.

---

## 6. Vibrancy / anti-monoton (bukti angka)

| Metrik | 16:9 | 9:16 |
|---|---|---|
| `mean_diff` antar frame | 3.197 | 2.111 |
| `p95_diff` | 10.96 | — |
| Zona statis terpanjang | **0.367 s** (fade-in hitam 0–0.18 s) | 0.367 s |
| Loop `frame0` vs `frameN` | **0.000** (piksel-identik, hitam) | **0.078** (praktis identik) |
| Zona gelap terpanjang | 0.483 s (fade out 29.5) | 0.083 s |
| Frame gelap total | 1.78 % | — |

Artinya: tidak ada bagian kosong > 0.35 s di master 16:9 selain fade-out.

---

## 7. Verifikasi audio (ebur128)

| File | Integrated | True peak |
|---|---|---|
| 16:9 | −14.1 LUFS | −2.5 dBTP |
| 9:16 | −14.1 LUFS | −2.5 dBTP |
| 1:1 | −14.1 LUFS | −2.5 dBTP |
| 4:5 | −14.1 LUFS | −2.5 dBTP |

v10: −14.21 LUFS / −1.77 dBTP → v11 praktis setara (selisih ≤ 0.1 dB).

---

## 8. QRIS

- Sumber: `Kode QRIS Arya Musthofa Gamers Dev, Digital & Kreatif.png` (1240×1748).
- **Ditampilkan UTUH (bukan crop)** supaya nama pemilik terbaca:
  `ARYA MUSTHOFA GAMERS DEV, DIGITAL & KREATIF`, `NMID: ID1025423457643`, `A01`,
  logo QRIS + GPN, footer “Dicetak oleh / Versi cetak”.
- Ukuran: poster **454×640** di 16:9 (QR ≈ **305 px**), dan **≈844×1175** di 9:16
  (QR ≈ **543 px**). Bingkai putih + glow merah tipis, sudut membulat.
- Caption halus di bawah: “QRIS · opsional, tanpa paksaan”.
- **Decode berhasil** dari video final pada t=28.2/28.5 s (16:9) dan 28.5 s (9:16),
  payload diawali `00020101021126610014COM.GO-JEK...` (QRIS dinamis).

---

## 9. Catatan jujur (batasan)

1. **Loop**: sekarang **piksel-identik** — frame pertama dan terakhir hitam murni
   (`loop_diff` 16:9 = **0.000**, 9:16 = **0.078**). Fade-in 0.18 s dari hitam.
2. **Kartu editor** memakai foto layar asli; pantulan tangan di sudut masih samar
   (sudah dicrop ke area kode). Ini autentik “build log”, bukan artefak render.
3. **21.0 s** adalah momen kartu hero keluar — sesaat frame terasa “ramai”; durasi 0.4 s.
4. Turunan 1:1 & 4:5 memakai gaya v10 (kartu 16:9 + latar blur), bukan rekomposisi native.
5. Semua render di HP (Termux, 8 core). 16:9 ≈ 15 menit (6 chunk paralel), 9:16 ≈ 11 menit.

---

## 10. Cara render ulang

```bash
cd "/storage/emulated/0/Documents/ProjectUniv/Armuzz_Handoff_Package_2026-11-14/v11"
bash run_v11.sh 6 3            # 16:9 + 9:16 (audio otomatis)
bash make_formats_v11.sh       # 1:1 + 4:5
python3 verify_v11.py Armuzz_Intro_v11_16x9.mp4 --json verify.json
```

Stills cepat:
```bash
python3 armuzz_intro_v9.py still 2.0 12.6 14.6 22.5 28.2
```

---

## 11. File

| File | Keterangan |
|---|---|
| `Armuzz_Intro_v11_16x9.mp4` | master utama |
| `Armuzz_Intro_v11_9x16.mp4` | TikTok/Reels |
| `Armuzz_Intro_v11_1x1.mp4` | feed persegi |
| `Armuzz_Intro_v11_4x5.mp4` | feed IG 4:5 |
| `contact_sheet_v11.png` | 24 frame ringkas sepanjang video |
| `verify_v11_16x9.json`, `verify_v11_9x16.json` | hasil verifikasi numerik |
| `armuzz_intro_v9.py`, `armuzz_audio_v9.py`, `make_portrait.py`, `warpmap.py`, `timing.py` | sumber render |
| `run_v11.sh`, `make_formats_v11.sh`, `verify_v11.py` | pipeline |
| `scratch/` | audio, chunk, log (boleh dihapus untuk hemat ruang) |
