# CHECKPOINT 1 — Armuzz Intro v11 (30 detik)
**Tanggal:** 2026-11-30 · **Status:** analisis & desain selesai, **render v11 belum dimulai** · **Basis:** v10 (v9FixedFinal + post-fx), sudah tersimpan di repo GitHub.

## 1. Ringkasan
Permintaan v11 menyangkut **isi scene**, bukan sekadar post-process, jadi harus mem-patch renderer v9 (`armuzz_intro_v9.py`, murni Python/PIL/numpy). Semua akar masalah sudah ditemukan, desain timeline v11 sudah ditetapkan di bawah. Langkah berikutnya: tulis `timeline_v11.py` + override renderer, render, audio v11, verifikasi, kemas.

## 2. Daftar permintaan → akar masalah → solusi
| # | Permintaan | Akar masalah (hasil audit) | Solusi v11 | Status |
|---|---|---|---|---|
| 1 | Kabut detik 1–2 tidak masuk akal | Kanvas putih editor + `HOOKMASK` (pita gelap lembut) + `photo_haze` (foto blur 18%) = tampak kabut | Kanvas **mati/gelap** saat hook, **menyala (flash) tepat beat pertama 2.23 s**; `photo_haze` dihapus | desain ✔ |
| 2 | Glitch ±detik 2 tipis tapi krusial, hook rapi | Glitch acak (9% frame) | Glitch **deterministik**: masuk (0–0.28), interrupt (1.50 s, punch-zoom), keluar (2.00–2.10); RGB-split konsisten | desain ✔ |
| 3 | Karakter 3–11 s masuk akal, kenyal, tidak kecepetan/monoton | Hop tiap **0.26 s**; waktu animasi dipercepat s.d. **1.87×** oleh warpmap | Choreografi ulang di waktu video: 8 hop berirama (panjang–pendek–sinkop), antisipasi + peregangan + pegas teredam saat mendarat, ripple di ikon alat, naik playhead dengan bob per ketukan | desain ✔ |
| 4 | Foto pinggir 3–7 s masuk ke layar putih | `pinned_photos` ditempel di pinggir frame | Hapus; 6 foto **jatuh ke kanvas** (pegas, miring, bayangan) tiap mendarat; tool rect→foto kotak, ellipse→foto bulat | desain ✔ |
| 5 | Foto detik 8 (layar VS Code) dipakai lagi di 14–17 s + teks 6–7 s digabung | — | Panggung hero 14.18–17.3 s: **kartu foto VS Code + kotak seleksi "ARMUZZ"** (gaya detik 6–7) + nama + caption + chip | desain ✔ |
| 6 | Detik 12–13 teks diperpanjang; 14+ jangan kosong | `warpmap` memampatkan video 13.6–17.4 s menjadi **0.14 s** waktu animasi → semua teks sudah hilang = kosong | Hapus kompresi; teks X (11.46→14.4) + hero (14.18→17.3) berkesinambungan | desain ✔ |
| 7 | 17–21 s tidak sesuai beat | Hit kartu sudah presisi (±10–20 ms vs audio), tapi **tidak ada reaksi visual ke 8th-note/snare** di antara hit | Pulse zoom tiap 8th, glow bokeh acak tiap ketukan, bob kartu, hit lebih tegas | desain ✔ |
| 8 | Durasi 30 detik | 28.5 s | `VDUR=30`; QRIS mengisi ±3.3 s akhir | desain ✔ |
| 9 | SFX 22+ detik & SFX lebih jelas/sinkron | SFX v9 sintetis halus, tertutup musik; outro nyaris tanpa SFX | Semua SFX dibangkitkan dari **daftar event yang sama dengan visual** (`timeline_v11.py`), level lebih jelas + ducking musik 120 ms | desain ✔ |
| 10 | Zoom in/out/motion 11 s–akhir | Hanya zoom lambat tunggal | Kamera: punch drop, dolly in, **zoom-out snap** saat hero, push-in, whip sebelum outro, punch tiap bar | desain ✔ |
| 11 | QRIS donasi di akhir (tidak memaksa) | — | Kartu QRIS 26.67–30 s, teks "Mau support? Boleh banget · seikhlasnya" (opsional); **diverifikasi bisa di-decode** dari frame video | desain ✔ (file: `assets/qris.png`) |
| 12 | Bereskan bug, terutama 11 s+ | Frame hampir gelap ±21.2 s, teks ganda, loop ghost | Outro langsung mulai saat kartu keluar (20.694); loop dip-to-dark (sudah di v10) | desain ✔ |

## 3. Temuan teknis penting
- **Grid beat benar**: G(k)=2.23+0.2716·k (8th-note @110.5 BPM); autokorelasi memberi 73.6/147 BPM = pola kick sinkop 3-3-2, bukan salah grid. Drop = G(34)=**11.464 s**.
- **Lagu asli tidak ada di paket** (hanya mix `audio_v9.wav`). Solusi: SFX v9 sintetis & deterministik → direproduksi (`recover_music.py`, `recover2.py`) lalu dikurangi per-jendela (LS adaptif). Hasil: transien HF di hit kartu turun (mis. 17.44 s: 4.55→2.14), dentuman drop terkikis. Pada hop 3.3–4.3 s transien berasal dari musik itu sendiri → SFX lama memang nyaris tak terdengar. Bed musik: `music_bed2.npy` (float32 stereo 48 kHz).
- Ekstensi ke 30 s: ulang 8 ketukan (4.3456 s) dari G(47)=27.762, crossfade 30 ms.
- Font: sandbox tak punya Noto Serif/Roboto statis → Roboto variable + **Gelasio** (serif pengganti), emoji `/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf`.
- Sandbox 1 CPU: render 1800 frame harus **chunk + resumable** (`setsid nohup`, tiap chunk disimpan), polling ≤280 s.

## 4. Timeline v11 (waktu video, detik) — G(k)=2.23+0.2716k
- 0–2.23 **Hook**: kanvas gelap, glitch-in 0–0.28, ketik 0.6–1.5, interrupt 1.50, glitch-out 2.00–2.10
- **2.23** flash nyala + spawn maskot · **Hop** (take→land): 2.74→3.316 (select) · 3.55→3.860 (hand) · 4.02→4.403 (rect) · 4.66→4.946 (ellipse) · 5.20→5.489 (T) · 5.95→6.576 (panel preset) · 6.75→7.119 (playhead) · 10.55→10.922
- Foto ke kanvas: 3.316, 3.860, 4.403, 4.946, 5.489, 6.576 · ketik ARMUZZ 5.45 · kotak seleksi 6.35
- **7.119–9.02** layar VS Code (play ditekan) · jalan playhead 7.12→10.9, tick di tiap diamond
- **11.464 DROP** (flash+ring) · teks X: "Hi, I'm Armuzz" 11.464, tagline 12.007, "Special To You." 13.094, fade 13.95–14.4
- **14.18–17.3 Hero**: kartu VS Code 14.18, ARMUZZ+kotak 14.73–15.0, nama 15.27, caption 15.81, chip 16.35/16.6/16.9 · wall iris 16.32
- **17.44/17.98/18.52/19.07/19.61** hit kartu · kartu keluar **20.694** · outro mulai 20.694–21.24
- Outro: tagline 21.78, "Special To You." 22.6, nama 23.1, lokasi 23.7, kontak 24.23, Follow 24.77
- **26.67–30 QRIS** (hold ≥2.5 s), fade ke gelap 29.6–30 (loop)

## 5. Rencana kerja berikutnya (urut)
1. `timeline_v11.py` (sumber tunggal event) + stub `timing.py/warpmap.py` (ot/vt = identitas)
2. `build_v11.py`: ambil source v9, ganti blok font, impor, hapus `__main__`, tambah blok override (`mascot_state`, `active_tool`, KT/KV kamera, `sheet_for`, `white_scene`, `dark_scene`, `hook_overlay`, `_render_single`, `particles T_ASM=10.1`, `camera_fx`, `beat_fx`, QRIS)
3. Uji still tiap scene → render 16:9 (chunk) → 9:16 (`make_portrait.py`) → 1:1/4:5
4. `armuzz_audio_v11.py`: bed `music_bed2` (+ekstensi 30 s) + SFX dari timeline + master (tanh, limiter −1.5 dBFS)
5. Jalankan ulang `track_face.py` (waktu layar baru 7.12–9.0), verifikasi angka, decode QRIS, kemas ZIP, push GitHub

## 6. File checkpoint ini
`CHECKPOINT_V11.md` · `recover_music.py` · `recover2.py` · `music_bed2.npy` (hanya di ZIP) · `assets/qris.png` (hanya di ZIP, tidak di-push ke repo publik) · semua file v10 tetap di repo.

## 7. Cara melanjutkan di chat baru (jika kena limit)
Unggah ZIP checkpoint + paket v9 (`Armuzz_Handoff_Package_2026-11-14`), lalu: "Lanjutkan v11 dari CHECKPOINT_V11.md, mulai langkah 1."
