# v10 — Laporan Perbaikan (belum di-render)

**Tanggal:** 28 November 2026
**Basis:** Armuzz Intro v9 (`armuzz_intro_v9.py`, `armuzz_audio_v9.py`)
**Status:** Semua perbaikan kode selesai + diverifikasi lewat still frame.
**Video final BELUM di-render** (menunggu konfirmasi).

---

## 1. Ringkasan perbaikan

| # | Masalah (v9) | Perbaikan (v10) | File |
|---|---|---|---|
| 1 | TikTok 9:16 = letterbox, bar hitam ±656px atas/bawah, konten cuma 32% layar | Modul portrait baru: background blur full-bleed + kartu 16:9 ber-border + **tipografi hook/outro native portrait** | `make_portrait.py` (baru) |
| 2 | CTA cuma tampil ±1.9 detik | Outro di-retime: semua teks selesai ±24.1s, CTA tampil ±3.3s | `armuzz_intro_v9.py` |
| 3 | Cutout bertepi putih keras & terlihat "tempelan" | Alpha di-erode + fringe low-alpha dibuang + contact shadow di outro | `_clean_cutout()` |
| 4 | HUD `RENDER 60FPS` menimpa label "Search Help" | HUD tidak digambar lagi | `hook_overlay()` |
| 5 | Glitch hook bikin "WHO IS ARMUZZ?" dobel di 1.85–2.5s | Glitch hanya di awal + aksen acak | `hook_overlay()` |
| 6 | Kata terpotong: "RMUZZ", "…xecute. Results," | Teks preview di-center; kamera 6.3s ditarik; ARMUZZ diperkecil 150→112 | `armuzz_intro_v9.py` |
| 7 | ±7 detik awal tanpa pesan terbaca | Caption `SOFTWARE ENGINEER // UI-UX` muncul 3.2–9.2s | `OPEN_CHIP` |
| 8 | Klaim "-14 LUFS" tidak diimplementasikan | Loudness balance short-term RMS + true-peak limit -1 dBFS | `armuzz_audio_v9.py` |
| 12 | Watermark "X" nyasar di atas foto | Dipindah ke baris label, kecil & subtle | `_photo_card()` |
| 15 | Scene X kontras rendah | Particle & halo dinaikkan | `particles_layer()` |
| 6b | Label kartu ketutup kartu lain | Label jadi band di bawah foto + auto-shrink font | `_photo_card()` |
| — | Kartu keluar frame | Posisi digeser ke dalam, rotasi dikurangi | `CARD_POS`, `CARD_ROT` |
| — | Outro diawali kosong | "Hi, I'm Armuzz" fade-in (bukan ngetik) | `armuzz_intro_v9.py` + portrait |

---

## 2. Cara kerja portrait baru (`make_portrait.py`)

```
0.0 – 2.6s   : background blur + tipografi hook native portrait
2.6 – 21.6s  : background blur + kartu 16:9 (border merah 2px)
21.6 – 28.5s : background blur + tipografi outro native + cutout
```

- Tidak ada bar hitam sama sekali.
- Hook & outro digambar ulang di 1080×1920 dengan skala 1.45× → terbaca di HP.
- Area bawah (±300px) dibiarkan bersih untuk caption/UI TikTok.

Preview: `preview_v10.png`

---

## 3. Hasil verifikasi (still frame)

### 16:9 — sudah dicek
- `0.6s` hook bersih, HUD hilang
- `2.2s` tidak ada teks dobel saat fade
- `4.0s` mascot tepi lebih bersih, caption muncul
- `6.6s` "ARMUZZ" terbaca
- `10.9s` "Idea. Execute. Results," utuh di tengah
- `13.5s` X lebih terang
- `17.5s` / `20.0s` label kartu terbaca, tidak keluar frame
- `22.6s` outro tidak kosong
- `24.6s` CTA sudah muncul
- `26.6s` / `27.4s` identitas + CTA lengkap

### 9:16 — sudah dicek
- `1.6s` hook: "WHO IS / ARMUZZ? / 100% AURA… / FROM BEGINNER TO ENGINEER 😜" besar & muat
- `20.0s` galeri kartu di dalam frame
- `26.6s` outro: nama, URL, CTA, cutout terbaca

### Audio (build ke file sementara)
```
 0- 3s rms=0.166   9-12s rms=0.228   18-21s rms=0.218
 3- 6s rms=0.186  12-15s rms=0.227   21-24s rms=0.187
 6- 9s rms=0.185  15-18s rms=0.203   24-27s rms=0.188
peak maksimum 0.89 (-1 dBFS)
```
Sebelumnya 0.147 (0–3s) vs 0.285 (12–15s) — pembukaan terlalu pelan.
Sekarang pembukaan terangkat, drop tetap paling keras (tidak dipadatkan).

---

## 4. Perubahan copy (PERLU PERSETUJUAN)

| Item | Lama | Baru |
|---|---|---|
| CTA | `Salam kenal! Tulis "X" di komen • Follow` | `Salam kenal! Follow buat konten kayak gini` |

Keduanya ada di blok config atas `armuzz_intro_v9.py`:

```python
URL_TEXT = "armuzzdev.infinityfreeapp.com"
CTA_TEXT = "Salam kenal! Follow buat konten kayak gini"
```

Kalau mau balik ke copy lama, cukup ubah satu baris itu.

**Belum diubah (menunggu keputusan kamu):**
- **Domain** `armuzzdev.infinityfreeapp.com` — subdomain hosting gratis, panjang & berisiko mati.
- **Sandal** di cutout outro — formal blazer + sandal jepit. Bisa di-crop setinggi lutut atau diganti foto kalau ada.
- **Tagline** `Idea. Execute. Results,` masih pakai koma (sesuai aslinya).

---

## 5. Cara render (belum dijalankan)

```bash
cd "/storage/emulated/0/Documents/ProjectUniv/Armuzz_Handoff_Package_2026-11-14/armuzz_intro_v9"
bash render_all_v9.sh
```

Output:
- `../Armuzz_Intro_v9_16x9.mp4` (1280×720, 60fps)
- `../Armuzz_Intro_v9_TikTok_9x16.mp4` (1080×1920, 60fps, portrait native)

Estimasi: ±30 menit render 16:9 + ±20–25 menit compositing portrait
(portrait ≈ 0.7 detik per frame di HP ini; sudah diuji pada klip 2 detik).

Untuk tes potongan dulu:
```bash
python3 armuzz_intro_v9.py still 2.2 6.6 20.0 26.6
python3 make_portrait.py ../Armuzz_Intro_v9_16x9.mp4 --still 26.6 out.png
```

---

## 6. Revisi v10.1 — dari 3 clue screenshot

1. **Outro diganti jadi blok kontak** (URL lama `infinityfreeapp.com` dibuang):
   - `Central Java, Indonesia 🇮🇩`
   - `@armusfanz (TikTok)  ·  Search: aryamusthofa`
   - tombol `Follow`
   - Semua muncul pakai **fade** (bukan ngetik) supaya cepat kebaca.
2. **Kanvas editor tidak polos lagi** — ditambah elemen ala editor:
   - selection box + 4 handle di sekitar tulisan ARMUZZ
   - label `TEXT · ARMUZZ`
   - chip mengambang `KEYFRAME`, `EASE OUT`, `60 FPS`
   - sparkle + light sweep
3. **Emoji 😜**:
   - inline di baris `FROM BEGINNER TO ENGINEER` (44px)
   - plus emoji besar 104px di kanan hook yang fade + scale-in
   - versi portrait juga dapat emoji besar yang sama

Config baru di `armuzz_intro_v9.py`:
```python
LOCATION_TEXT = "Central Java, Indonesia"
TIKTOK_HANDLE = "@armusfanz"
SEARCH_TEXT   = "aryamusthofa"
CTA_TEXT      = "Follow"
```

---

## 8. Photo wall 100 gambar (clue terbaru)

Folder `references/AssetsReferences` berisi **tepat 100 gambar**
(81 `.jpg` + 15 `.jpeg` + 4 `.png`) + 2 file non-gambar (`_INDEX.md`,
`_COMPRESS_REPORT.tsv`).

Supaya **semua 100 masuk frame sekaligus**, ditambahkan `wall_overlay()`:

- Grid **10×10** (100 sel) memenuhi 1280×720 → tiap sel 128×72 px
- Muncul 16.70s dengan reveal diagonal + zoom halus 1.0→1.12
- Redup 70% supaya 5 kartu hero tetap menonjol di atasnya
- Label `100 FRAMES // ONE JOURNEY` (16.9–17.4s)
- Hilang 20.75–21.05s

Hasilnya: 100 foto tampil bersamaan, lalu 5 kartu besar (Flutter, Dieng
Cyber, UNSIQ, On Stage, Not Just Behind a Screen) pop di beat shutter.

Cache: `scratch/wall_100_v10.png` (dibangun sekali, ±10 detik).

### Nama output final
`render_all_v9.sh` sekarang menghasilkan:
- `v9FixedFinal.mp4` (1280×720, 60fps)
- `v9FixedFinal_9x16.mp4` (1080×1920, 60fps)

---

## 9. Hasil QA (subagent NVIDIA Nemotron Super VL)

Diperiksa 5 still: wall, hook 16:9, outro 16:9, hook 9:16, outro 9:16.

| Temuan | Verdict |
|---|---|
| Grid wall penuh, tidak ada area kosong besar | ✅ benar |
| Outro kontak + flag terbaca | ✅ benar |
| 9:16 tanpa black bar | ✅ benar |
| "FROM BEGINNER TO" terpotong | ❌ false positive — itu frame 1.7s saat teks masih mengetik; di 2.25s sudah penuh "FROM BEGINNER TO ENGINEER 😜" |
| UI editor terlihat di hook | ❌ bukan bug — memang konsep (hook di dalam editor) |

---

## 10. Verifikasi mandiri (PASS semua)

```
py_compile armuzz_intro_v9 / armuzz_audio_v9 / make_portrait   PASS
jumlah gambar .jpg/.jpeg/.png                                 100
_build_wall() mengambil semua ([:100], grid 10x10)             PASS
wall_overlay dipanggil sebelum cards_overlay                   PASS
make_portrait pakai LOCATION/TIKTOK/SEARCH/CTA_TEXT            PASS
render_all_v9.sh pakai make_portrait (bukan pad hitam lama)     PASS
sisa HUD paste / glitch lama                                   tidak ada
cache wall_100_v10.png                                         ada
```

---

## 11. Catatan jujur

- Perbaikan diverifikasi lewat **still frame**, bukan video penuh. Gerakan/transisi
  antar-still belum ditonton utuh.
- Cutout masih memakai aset asli (tidak diganti sesuai aturan "jangan ubah aset orisinal").
- `preview_v10.png` dibuat dari still terbaru; frame 9:16 diambil dari master v9 lama
  untuk bagian body (layout kartu tidak berubah), sedangkan hook & outro sudah versi baru.
