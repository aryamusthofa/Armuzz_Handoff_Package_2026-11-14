# SESI COMPACT — Armuzz Intro v11

**Tanggal:** 3 Desember 2026
**Tujuan sesi:** Perbaikan menyeluruh v10 → v11 (30 detik), semua catatan user dieksekusi.

---

## 1. Aset & lokasi (TERVERIFIKASI)

| Item | Path | Status |
|---|---|---|
| Paket utama | `/storage/emulated/0/Documents/ProjectUniv/Armuzz_Handoff_Package_2026-11-14/` | ✓ |
| v10 final (acuan) | `v10new/Armuzz_Intro_v10_16x9.mp4` — 1280×720, 60fps, 1710 frame, 28.5s | ✓ |
| v10 format lain | `v10new/Armuzz_Intro_v10_{9x16,1x1,4x5}.mp4` | ✓ |
| Renderer scene | `armuzz_intro_v9/armuzz_intro_v9.py` (1298 baris) | ✓ |
| Audio engine | `armuzz_intro_v9/armuzz_audio_v9.py` (347 baris) | ✓ |
| Timing | `armuzz_intro_v9/timing.py` — G0=2.23, P=0.2716, DROP=B(34)=11.464 | ✓ |
| Warpmap | `armuzz_intro_v9/warpmap.py` — VDUR=28.5, anchors anim→video | ✓ |
| Musik asli | `/storage/emulated/0/Android/media/com.whatsapp/WhatsApp/Media/WhatsApp Audio/AUD-20261112-WA0942.mp3` (185.06s) | ✓ |
| 100 foto referensi | `references/AssetsReferences/` (100 file) | ✓ |
| Foto kartu | `IMG_20260113_084345_037.jpg`, `890.jpg`, `IMG_20260420_140403_895.jpg`, `UMC (451 of 562).jpg`, `UMC (193 of 225).jpg` | ✓ |
| Cutout outro | `references/AssetsReferences/IMG_20260826_114347_061.png` | ✓ |
| **QRIS (cocok 100%)** | `/storage/emulated/0/Download/Kode QRIS Arya Musthofa Gamers Dev, Digital & Kreatif.png` (1200×800) | ✓ |
| Workspace v11 | `Armuzz_Handoff_Package_2026-11-14/v11/` (salinan siap edit) | ✓ |

**QRIS detail:** merchant `ARYA MUSTHOFA GAMERS DEV,`, NIMID `ID1025423457643`, A01, footer `93600914`, versi `v0.2025.07.31`, ada logo GPN + 3 ikon cara bayar.

---

## 2. Environment (TERVERIFIKASI)

| Komponen | Status |
|---|---|
| Node / npm | v26.13.1 / 12.2.3 |
| ffmpeg | 9.1 |
| Python | 3.14 |
| numpy | 2.5.5 |
| scipy | 1.18.1 |
| **cv2** | 5.1.0 (via `pkg install python-opencv-python`) ✓ |
| PIL/Pillow | 13.0.0 |
| **Font Roboto** | `/system/fonts/Roboto-{Regular,Medium,Bold,Black}.ttf` ✓ |
| **Font Noto Serif** | `/system/fonts/NotoSerif-{Regular,Bold}.ttf` ✓ |
| **Font NotoColorEmoji** | `/system/fonts/NotoColorEmoji.ttf` ✓ (hanya valid di size 109 + `embedded_color=True`) |
| Disk /data | ~1.5 GB free (partisi sama dengan /storage/emulated/0; DCIM 32G + WhatsApp 7.6G = milik user, JANGAN disentuh) |
| Remotion | **TIDAK DIPAKAI** — butuh Chromium glibc, Termux bionic; disk juga tidak cukup |

---

## 3. Beat grid (TERKONFIRMASI dari audio v10)

- `G0 = 2.23 s` (hit pertama), `P = 0.2716 s` (8th-note, ≈110.5 BPM)
- `DROP = B(34) = 11.464 s`
- 5 shutter card hits: `17.440, 17.984, 18.522, 19.069, 19.608`
- Verifikasi: median error snap ke grid = 0.0106 s (P×2) → grid valid
- Durasi audio v10 = 28.48 s

---

## 4. Temuan visual (DIVERIFIKASI sendiri, bukan asumsi)

| Waktu | Temuan |
|---|---|
| t2.0 | `ARMUZZ` RGB-split chromatic aberration **keras** (cyan/magenta offset ±7-17px); kanvas abu washed-out = "kabut" |
| t3.5-6.5 | Foto **melayang di LUAR** kanvas putih (pin di tepi frame), bukan di dalam |
| t8.5 | "foto terdeteksi" = **layar timeline editor + maskot cutout** (bukan foto orang) |
| t12.5 | 80% layar kosong gelap; teks cuma `× Armuzz` + caption bubble **terpotong** |
| t14.5 | X partikel dobel, tengah kosong |
| t18.5 | Wall 100 foto solid ✓ + 2 hero card |
| t22.5 | `"Spe"` **TERPOTONG** (harus "Special To You"), 2/3 layar kosong, **tidak ada QRIS** |

---

## 5. Brief user (WAJIB dipenuhi semua)

1. **Durasi tepat 30.0 s** (bukan 28.5) — "genepin jadi 30 detik"
2. **Detik 12-13 teks diperpanjang**; detik 14+ **jangan kosong**
3. **Glitch detik ~2 dirapikan** (krusial) — hook harus bersih
4. **Hook diperkuat** tanpa merusak
5. **Karakter detik 3-11** lebih **kenyal** (springy), **tidak terlalu cepat**, **tidak monoton**
6. **Foto detik 3-7 di pinggir → dimasukkan KE DALAM layar putih** + ikut motion (1-per-1 atau sekaligus)
7. **Foto/visual detik 8 → masukkan juga ke detik 14-17**, digabung dengan teks detik 6-7
8. **Detik 17-21 beat melenceng** → perbaiki
9. **Detik 22+ tambah SFX** yang cocok & sinkron dengan aksi visual
10. **Detik 1-2 "kabut" dihapus** (tidak masuk akal)
11. **Detik 11-akhir**: tambah zoom in/out & motion supaya tidak monoton
12. **Bereskan semua bug**, terutama **detik 11 ke atas** (pengelolaan & kualitas)
13. **QRIS di detik akhir** (bonus, opsional, tidak memaksa)
14. **Beat & SFX harus pas**

---

## 6. Rencana teknis v11

**Pendekatan:** re-render scene dari sumber Python (bukan post-production tempel), karena font + cv2 sudah lengkap. Output: 16:9 + 9:16 (+ 1:1, 4:5 bila waktu cukup).

### Perubahan kode
| File | Perubahan |
|---|---|
| `v11/warpmap.py` | `VDUR 28.5 → 30.0`; anchors ditambah `(28.0,28.5)`, `(30.0,30.0)` |
| `v11/timing.py` | tetap (grid tidak berubah) |
| `v11/armuzz_intro_v9.py` | haze 0-3s dihapus; glitch hook dirapikan (hanya 0-0.30s, split 3-6px); maskot squash/stretch lebih kuat + hang-time + landing bounce; foto masuk kanvas 3-7s; teks 12-13 diperpanjang + isi 14-16; screen-card 14-17; card pop lebih snappy tepat beat; outro `fin` fade 27.35; **QRIS end-card 27.7-29.3**; loop fade 29.2; zoom/motion 11+ diperkuat |
| `v11/armuzz_audio_v9.py` | DUR=30 otomatis; **SFX baru 22-30 s** (typing, chime, sparkle, whoosh QRIS) |
| `v11/run_v11.sh` | pipeline render 16:9 + 9:16 + verify |

### Struktur v11 (video time)
```
0.00–2.23   HOOK (bersih, no haze, glitch 0-0.30s saja)
2.23–9.30   EDITOR fly-through (+ foto masuk kanvas 3.2-7.0)
9.30–11.46  IDENTITY pre-drop
11.464      DROP
11.46–16.9  X particles + teks diperpanjang 12-16 + screen-card 14-17
16.9–21.0   WALL 100 foto + 5 card tepat beat
21.0–27.5   OUTRO (teks + cutout + CTA)
27.5–27.9   outro fade out
27.7–29.3   QRIS END CARD (QR besar, label opsional)
29.3–30.0   fade to black (loop)
```

---

## 7. Catatan kerja

- Jangan sentuh media pribadi (DCIM/WhatsApp).
- Render penuh berat (±18-40 menit untuk 16:9 di HP ini). Jalankan background + log.
- Verifikasi wajib pakai angka (diff frame, LUFS, TP, edge luminance, static zones).
- Laporan akhir wajib `.md`.
- Subagent hanya provider free bila dipakai.

---

## 8. Status terakhir

- [x] Discovery selesai
- [x] Aset lengkap (QRIS, musik, font, foto, cutout)
- [x] Environment fix (cv2, font)
- [x] Beat grid terverifikasi
- [x] Temuan visual diverifikasi
- [ ] Edit kode v11
- [ ] Render 16:9
- [ ] Render 9:16
- [ ] Verifikasi
- [ ] Laporan
