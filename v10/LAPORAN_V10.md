# Laporan Armuzz Intro v10 — penyempurnaan v9FixedFinal

**Tanggal:** 2026-11-29 · **Durasi:** 28.5 s · **60 fps** · **Loop-ready**
**Output:** 16:9 (1280×720), 9:16 (1080×1920), 1:1 (1080×1080), 4:5 (1080×1350) — semua 1710 frame, audio −14.2 LUFS, ≤ −1.77 dBTP.

## Pendekatan
v10 adalah **post-production di atas master v9FixedFinal** (bukan render ulang scene): scene v9 sudah tervalidasi, jadi tidak ada risiko regresi di animasi, musik, maupun tata letak. Semua perbaikan dikerjakan per-frame lewat `make_v10.py`, identik untuk 16:9 / 9:16 / 1:1; 4:5 diturunkan dari master 16:9 v10.

## Yang diperbaiki (dari backlog/audit v9)
| # | Masalah v9 | Perbaikan v10 | Bukti |
|---|---|---|---|
| 1 | Pantulan wajah di layar VS Code (7–8.5 s) terlalu jelas | `track_face.py`: SIFT + homografi mencocokkan foto referensi ↔ frame, mask elips ikut bergerak mengikuti kamera; blur σ11 + gelap 26 %, fade in/out halus | ketajaman area wajah 298 → 10.8 (16:9); mask terlacak 100/137 frame (7.13–8.33 s solid, celah ≤2 frame diinterpolasi) |
| 2 | Hook kurang "pattern interrupt" | punch-zoom 5 % + flash 14 % di 1.50 s, peluruhan eksponensial 70 ms (pola hook bersih v7/v8, tanpa glitch tambahan) | cek visual frame 1.52 s |
| 3 | Bagian X (10.8–14.5 s) tanpa tagline → bingung saat autoplay tanpa suara | caption burn-in "Hi, I'm Armuzz / Idea. Execute. Results, Special To You.", posisi aman per format (TikTok/IG UI) | cek visual 12.5 s di 4 format |
| 4 | Loop patah (fade ke hitam → hook) | 0.55 s terakhir cross-fade ke frame pertama; frame akhir = frame awal | selisih frame akhir vs awal ≈ 1.0–1.3 / 255 |
| 5 | Audio: klik di awal, TP v9 1:1 = +0.59 dBTP | fade-in 8 ms, ekor cosine 0.35 s, limiter pra-AAC −3.6 dBFS, AAC 256k, **satu sumber audio untuk semua format** | semua format −14.21 LUFS / −1.77 dBTP (v9 1:1 sempat +0.59) |
| 6 | Format 4:5 belum ada | `make_4x5.sh` (kartu 16:9 + latar blur) | 1080×1350, 1710 frame |

Pola dari v7/v8 yang dipakai: ritme hook yang bersih (satu interrupt tegas, bukan glitch berlapis), transisi mulus tanpa jeda statis. Elemen v9 (wall foto, kartu polaroid, outro "Idea. Execute. Results,") dipertahankan.

## Hasil verifikasi (`verify_v10.json`)
- 1710 frame, 60 fps, 28.5 s di semua format; zona statis ≥1 s: **0**
- Loudness −14.21 LUFS, true-peak −1.77 dBTP (target ≤ −1.0)
- Pembeda vs v9 di luar efek: selisih rata-rata ~1.1–1.2 / 255 (re-encode CRF 17, tidak terlihat)

## Batasan yang perlu diketahui
- Loop video seamless; **loop audio** tidak bisa mulus total (musik berakhir fade, mulai lagi dari awal) — fade-nya sengaja pendek agar tidak terdengar klik.
- Blur wajah ikut sedikit melembutkan baris kode di sisi kanan layar; sisi kiri tetap tajam.
- Caption hanya di 10.8–14.5 s karena bagian lain sudah punya teks di layar (tidak digandakan).
- Format 9:16 / 1:1 memakai komposisi v9 (scene layar VS Code tampil sebagai kartu di tengah dengan latar blur) — sengaja tidak diubah.
- Render scene dari nol (`armuzz_intro_v9.py`) butuh font Android (Noto Serif, Roboto, NotoColorEmoji) yang tidak ada di sandbox; karena itu v10 berbasis master v9.

## Cara menjalankan ulang
```
python3 track_face.py v9FixedFinal.mp4 Frame7-11ReferenceBackground.jpg facemask.npz   # 1×, ±35 s
sh run_all.sh                         # render 16x9, 9x16, 1x1 + 4x5 (resumable, ±10 menit di 1 core)
python3 make_v10.py SRC DST FMT facemask.npz AUDIO_SRC audio-only   # audio_v10.m4a saja
python3 verify_v10.py                 # verifikasi angka
```
Dependensi: ffmpeg, python3, numpy, opencv-python, Pillow, font Roboto.

## Isi paket
`Armuzz_Intro_v10_{16x9,9x16,1x1,4x5}.mp4` · `make_v10.py` · `track_face.py` · `make_4x5.sh` · `run_all.sh` · `verify_v10.py` · `verify_v10.json` · `facemask.npz` · `audio_v10.m4a` · `v9FixedFinal.srt` · `LAPORAN_V10.md` · `armuzz_handoff_v10.bundle` (repo git lokal, siap di-push)
