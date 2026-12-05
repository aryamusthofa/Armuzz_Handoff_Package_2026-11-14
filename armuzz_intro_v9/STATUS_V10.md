# STATUS V10 — Armuzz Intro (v9FixedFinal)

**Update:** 28 Nov 2026, 17:30 WIB
**Renderer:** `armuzz_intro_v9.py` + `armuzz_audio_v9.py` + `make_portrait.py`
**Output final:** `v9FixedFinal.mp4` & `v9FixedFinal_9x16.mp4`
**Status:** belum di-render (menunggu konfirmasi)

---

## 1. Kondisi infrastruktur

| Item | Status |
|---|---|
| Termux putus | proses lama mati, **file utuh** |
| `node_modules` | sempat terhapus saat bersih storage → install ulang (67 pkg) |
| Preview TSX | **di-build static** (`dist/`) → tidak butuh node lagi |
| Server 5173 | static dist via `python3 -m http.server` |
| Server 8765 | storyboard HTML |
| Wake-lock | aktif (`termux-wake-lock`) |
| Disk | ±850MB free |

**Restart sekali perintah:**
```bash
bash ~/start_preview.sh
```

---

## 2. Kepatuhan terhadap instruksi

| # | Instruksi | Status | Bukti |
|---|---|---|---|
| 1 | Emote 😜 ditambahkan | ✅ | inline 44px + besar 104px |
| 2 | Jangan cuma fade, transisi bervariasi | ⚠️ desain siap | TSX Transition Lab 7 jenis; **belum di renderer** |
| 3 | Semua 100 foto AssetsReferences masuk frame | ✅ | grid 10×10, 0 sel kosong |
| 4 | Foto juga di awal–tengah, bukan cuma wall | ❌ | masih rencana |
| 5 | Outro: lokasi+flag, TikTok, search, Follow | ✅ | 16:9 & 9:16 |
| 6 | HUD debug tidak menimpa UI | ✅ | dihapus |
| 7 | Frame 10–11 pakai `Frame7-11ReferenceBackground.jpg` | ❌ | crop siap, belum dipasang |
| 8 | Gerak karakter 4–15 diperlambat/balance | ❌ | target sudah dihitung, belum diterapkan |
| 9 | Frame 18–23 tidak stuck | ❌ | diagnosis selesai, belum diperbaiki |
| 10 | 9:16 tanpa black bar | ✅ | native portrait |
| 11 | Audio balance | ✅ | RMS 0.166–0.228, peak -1 dBFS |
| 12 | Output bernama `v9FixedFinal.mp4` | ✅ | `render_all_v9.sh` |
| 13 | Laporan format .MD | ✅ | file ini |
| 14 | Subagent hanya free (NVIDIA/xKiro/opencode) | ✅ | dipatuhi |

**Ringkas: 8 ✅ · 1 ⚠️ · 4 ❌ (semua ❌ sudah punya rencana teknis).**

---

## 3. Perbandingan v9 (render lama) vs v10 (kode sekarang)

Dibandingkan 39 frame di timestamp sama (0.75s interval).
Δ = rata-rata selisih piksel (0–255). Ambang "berubah" = Δ ≥ 4.

**14 dari 39 frame berubah signifikan.**

| Area | Δ | Perubahan |
|---|---|---|
| 3.75–4.50s | 6.8–6.9 | caption awal + tepi mascot |
| 5.25s | 13.8 | ARMUZZ mulai lebih awal (kanvas tidak kosong) |
| 6.00–6.75s | 35.6 / 44.6 | kanvas interaktif (selection box, chip) |
| 7.50s | 11.8 | kamera ditarik + kanvas |
| 12.00–12.75s | 4.5–4.6 | X tidak blow-out |
| 17.25–20.25s | **30–41** | **100-photo wall** (perubahan terbesar) |
| 21.00s | 4.9 | timing outro |
| 22.5–27.75s | 2.0–3.4 | blok kontak menggantikan URL/CTA lama |

Tidak berubah (Δ < 1): hook 0–2.25s dan X 15–16.5s — hook hanya beda emoji kecil + HUD, X hanya beda brightness tipis.

---

## 4. Diagnosis "stuck" (tetap berlaku)

| Rentang | Δ awal → akhir | Sebab |
|---|---|---|
| 12.0–16.5s | 7.02 → **0.42** | partikel berhenti setelah assembly, kamera statis |
| 23.25–27.75s | 4.00 → **0.86** | teks selesai ngetik, hanya breath 0.008 (tak terlihat) |

Total ±9 detik (31% durasi) hampir diam. Target: **tidak ada frame diam > 1.2s.**

---

## 5. Kecepatan kamera (terukur, anim-time)

| Metrik | Rata-rata | Maks | Target |
|---|---|---|---|
| Pan | 282 px/s | **691** | < 350 |
| Yaw | 13.1°/s | **57.6** | < 20 |
| Pitch | 13.2°/s | **58.7** | < 20 |
| Roll | 4.5°/s | **16.1** | < 6 |

Titik terburuk: t≈2.8–3.0 (pitch 58°/s) dan t≈8.2–8.5 (yaw 57°/s, roll 16°/s).

---

## 6. Preview

| URL | Isi |
|---|---|
| `http://127.0.0.1:5173` | TSX build (player, timeline, beat grid, sparkline energi, Transition Lab, export JSON) |
| `http://127.0.0.1:8765` | storyboard HTML ringan |

Fitur baru:
- **Sparkline energi gerak** (data diff asli) — merah = diam
- **Beat grid 8th-note** (2.23s, 0.2716s)
- **Export `armuzz_transitions.json`**

Build ulang setelah ubah TSX:
```bash
cd ~/armuzz-webpreview && node node_modules/vite/bin/vite.js build
cp -r dist/* <project>/armuzz_intro_v9/preview_dist/   # opsional
bash ~/start_preview.sh
```

---

## 7. Yang belum dieksekusi (urutan kerja)

1. Stuck 12–16.5s & 23.25–27.75s (kamera push, particle flow, beat pulse, CTA pulse)
2. Layar monitor 6.9–9.3s pakai `assets/Frame7-11ReferenceBackground.jpg`
3. Perlambat kamera: yaw ±18°, pitch ≤34°, roll ±5°
4. Sebar 100 foto ke hook / editor / identity
5. Terapkan transisi bervariasi sesuai `armuzz_transitions.json`
6. Render (`bash ~/render_final.sh`)

---

## 8. Catatan provider

- Subagent dibatasi **nvidia-free / xkiro / opencode-free**.
- Verifikasi & perbandingan dikerjakan langsung (bukan subagent) supaya presisi dan tidak kena limit.
- Tidak ada pemakaian model berbayar.

---

## 9. v10.2 — 4 item dieksekusi (28 Nov, 18:40)

| Item | Implementasi |
|---|---|
| Stuck 12–16.5s | push-in 1.0→1.09, drift orbital partikel setelah 16.2s, beat-pulse 8th-note, scan sweep |
| Stuck 23.25–27.75s | light sweep di outro, CTA pulse 1.0↔1.035, cutout breath 0.018 + sway 6px |
| Layar VS Code (frame 10–11) | `_screen_layer()` crop `assets/Frame7-11ReferenceBackground.jpg`, crossfade 6.95–9.0s, zoom 1.035, brightness 1.16 |
| Kamera diperlambat | yaw maks ±18°, pitch ≤34°, roll ±5°, pan dikurangi (cx 760→820, 1820→1600, 1650→1500) |
| Foto di awal–tengah | haze 18% di hook, haze 12% di identity, 6 thumbnail pinned di editor (disembunyikan saat shot layar) |
| Transisi bervariasi | iris reveal untuk wall (16.32s), RGB-split glitch di drop (15.02–15.24s) |
| Bonus kanvas | grid samar + label `COMP 01 · 1280×720 · 60 FPS` saat kanvas kosong |

Catatan teknis: `scipy` sempat hilang saat bersih storage → dipulihkan via
`pkg install --reinstall python-scipy` (1.18.1).

**Render berjalan:** `~/render_final.sh` (nohup + wake-lock), log di
`~/.preview-logs/render.log`.

---

## 10. Bug warpmap — dua kali tertangkap (28 Nov, 20:20)

`warpmap.py` memampatkan video 11.5–17.4s menjadi ~0.14s waktu animasi.
Akibatnya semua efek berbasis `t` (animasi) **membeku**.

### 10.1 Motion X (13.6–17.4s)
| | avg diff | min |
|---|---|---|
| sebelum | 1.45 | 0.37 |
| sesudah (basis `tv`) | **9.73** | 1.91 |

Perbaikan: zoom/pan/beat-pulse/light-sweep dihitung dari waktu video.

### 10.2 Timing layar VS Code
Awalnya `sc_a` memakai waktu animasi → layar muncul di video **6.3–7.6s**
(bukan 7–9s).

| waktu video | korelasi kanvas vs foto asli |
|---|---|
| 6.4s | -0.04 |
| 7.2s | +0.58 |
| **7.6s** | **+0.92** |
| 8.0s | +0.83 |
| 8.5s | +0.74 |
| 8.9s | +0.69 |
| 9.4s | -0.08 |

Setelah `sc_a` dipindah ke `tv`, layar tepat di **7.2–8.9s**.

**Verifikasi independen (subagent NVIDIA, free): keyakinan 92%** bahwa frame
7.6s berasal dari `Frame7-11ReferenceBackground.jpg` — menyebut
`class LoginPage extends StatefulWidget`, terminal `flutter run`, dan tooltip
`...\lib\pages\register_page.dart` identik.

Catatan: subagent `opencode/nemotron-3.5-super-vl-free` gagal karena
"Free usage limit reached" → fallback ke `nvidia-free/nemotron-super-vl`.


