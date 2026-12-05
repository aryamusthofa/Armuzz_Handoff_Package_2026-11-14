# 02 — TECHNICAL IMPLEMENTATION NOTES

## 1. Lokasi dan struktur kerja yang tercatat

Project path di environment sebelumnya:
`/home/user/armuzz_engine/package/Armuzz_Creator_Engine_0.2.0`

Branch source:
`feature/intro-music-sync-60fps`

Commit terakhir:
`be9f64d feat: sync Armuzz intro to user track at 60fps`

Folder/fungsi yang tercatat:

- `legacy-intro-v2/` — renderer dan audio helper asal v2.0 yang dipertahankan.
- `engine/assets/` — aset engine, termasuk file MP3 pengguna.
- `engine/build_release.sh` — pipeline build release.
- `engine/portrait_export.py` — ekspor portrait dari sumber horizontal.
- `engine/portrait_profile.json` — profil output portrait, ukuran, FPS, copy.
- `engine/validate_exports.py` — pemeriksaan file output.
- `server.js` — API lokal/dashboard backend.
- `index.html` — dashboard frontend.
- `tests/test_audio_sync.py` — pengujian audio sync.
- `tests/test_portrait_export.py` — tes export portrait.
- `tests/server.test.js` — tes endpoint/server.
- `README.md`, `engine/README.md`, `CHANGELOG.md` — dokumentasi.
- `.gitignore` — mengabaikan output render dan cache yang dibuat.

Nama file yang diketahui dari renderer lama:
- `legacy-intro-v2/armuzz_intro.py`
- `legacy-intro-v2/armuzz_audio.py`
- `legacy-intro-v2/render_all.sh`

Nama aset dasar yang diketahui dari v2.0:
- `mascot_arya.png`
- `armuzz_symbol.svg`

## 2. Alur pipeline 0.3.0

1. `npm run render:intro` menjalankan `engine/build_release.sh`.
2. Master intro dirender menggunakan renderer lama yang telah diperbarui untuk 60 FPS.
3. Pipeline membuat output portrait melalui `engine/portrait_export.py`.
4. `engine/validate_exports.py` memeriksa hasil kedua format.
5. Tahapan log yang tampak pada render sukses: `MASTER`, `PORTRAIT`, `VALIDATE`, `COMPLETE`.

Render sukses terakhir dilaporkan selesai dengan process exit code 0.

## 3. Detail render

### Master horizontal

- Nama: `Armuzz_Intro_v2.2_Master_16x9.mp4`
- Resolusi: 1280×720
- FPS: 60
- Durasi: 27.000 detik
- Video codec: H.264
- Audio codec: AAC
- Audio: stereo, sample rate 48 kHz
- Ukuran: 15,798,679 bytes

### TikTok / portrait

- Nama: `Armuzz_Intro_v2.2_TikTok_9x16.mp4`
- Resolusi: 1080×1920
- FPS: 60
- Durasi: 27.008 detik
- Video codec: H.264
- Audio codec: AAC
- Audio: stereo, sample rate 48 kHz
- Ukuran: 9,473,154 bytes

### Catatan komposisi portrait

Output portrait memakai sumber 16:9 penuh pada panel tengah, dengan video sumber sebagai latar yang diburamkan/diredupkan. Tujuannya agar konten sumber tidak terpotong. Ini adalah komposisi export yang diketahui, bukan kamera/scene portrait yang dianimasikan terpisah dari awal.

## 4. Musik pengguna

File asli tersedia pada paket ini di:
`assets/X-COOL_Super_Slowed_User_Provided.mp3`

Nama sumber yang tercatat:
`X-COOL! (Super Slowed).mp3`

Metadata yang pernah diperiksa:
- Ukuran asli: 5,469,060 bytes (sekitar 5.2 MB).
- Sample rate: 44.1 kHz.
- Channel: stereo.
- Durasi terdeteksi sekitar 130.18 detik (probe lain sekitar 130.22 detik).

Dalam source 0.3.0 file disalin sebagai:
`engine/assets/X-COOL_Super_Slowed.mp3`

Asset URL yang pernah diunggah:
`https://d2ol7oe51mr4n9.cloudfront.net/user_3LumxG8yZRcULMFNqYaX50laPD0/3a2188d2-5460-4be6-839f-01b1563bedf9.mp3`

Media ID:
`3a2188d2-5460-4be6-839f-01b1563bedf9`

Parameter audio release:
- Offset potongan sumber: 39.000 detik.
- Durasi potongan: 27.000 detik.
- Pulse/BPM hasil analisis segmen: sekitar 103.36 BPM.
- Hasil audio preview: sekitar 27 detik, stereo, 44.1 kHz.
- Mix akhir di output video: AAC 48 kHz stereo.
- Musik dibuat dominan, SFX dikurangi dan dilembutkan.
- Ada fallback procedural music bed bila external music tidak tersedia.

Catatan hak penggunaan: file musik diberikan oleh pengguna, tetapi hal itu sendiri tidak membuktikan lisensi publikasi. Pastikan hak/izin penggunaan sesuai sebelum upload publik.

## 5. Marker sinkronisasi musik

Marker berikut adalah waktu relatif pada timeline video 27 detik:

| Cue | Waktu |
|---|---:|
| `opening_accent` | 0.580 s |
| `mascot_entry` | 2.322 s |
| `editor_accent` | 4.656 s |
| `timeline_sweep` | 9.718 s |
| `pre_drop` | 13.665 s |
| `hero_drop` | 15.418 s |
| `reveal_settle` | 18.321 s |
| `outro_entry` | 22.976 s |

Hero identity reveal pada 15.418 s video. Karena audio dipotong dari detik sumber 39, marker itu kira-kira bertepatan dengan detik 54.418 pada file musik sumber.

## 6. Perubahan audio yang tercatat

- Mengurangi procedural SFX yang sebelumnya terasa seperti klik terlalu sering.
- Mengganti pola suara yang ramai/acak dengan whoosh lebih halus, rounded thump, tactile tick, dan satu bell yang dikontrol.
- Ada mild dip pada musik di sejumlah impact anchor.
- Fade-in/fade-out dan normalisasi audio digunakan.
- Analisis RMS yang tercatat menunjukkan bagian 9–12 detik jauh lebih pelan daripada bagian lain, sesuai karakter audio sumber.

RMS per 3 detik yang tercatat:

| Segmen video | RMS | Peak |
|---|---:|---:|
| 0–3 s | 0.435 | 0.85 |
| 3–6 s | 0.427 | 0.86 |
| 6–9 s | 0.384 | 0.84 |
| 9–12 s | 0.101 | 0.64 |
| 12–15 s | 0.340 | 0.86 |
| 15–18 s | 0.349 | 0.89 |
| 18–21 s | 0.334 | 0.81 |
| 21–24 s | 0.348 | 0.82 |
| 24–27 s | 0.312 | 0.81 |

## 7. Copy dalam build 0.3.0

Copy yang tercatat pada source/render v2.2:
- Hook: `SIAPA DI BALIK SEMUA INI?`
- Subline: `DARI IDE, JADI KARYA.`
- Outro CTA: `Lagi bangun apa? Cerita di komentar.`

CTA terakhir tersebut kemudian dikritik pengguna karena kurang jelas bagi penonton baru/non-IT. Ia perlu diganti pada revisi berikutnya. Jangan menganggap versi CTA itu masih disetujui.

## 8. Detail perubahan file source pada 0.3.0

Berdasarkan catatan implementasi:

### `legacy-intro-v2/armuzz_audio.py`
- Default trim offset musik 39.000 s.
- Durasi clip 27.000 s.
- Pembacaan audio melalui FFmpeg dalam format stereo float32.
- BPM 103.36.
- Map cue berdasarkan marker pada tabel di atas.
- `music_extract_command()` dengan pengecekan offset/durasi negatif.
- `load_music_clip()`.
- SFX baru lebih sedikit dan lebih lembut; procedural fallback tetap ada.

### `legacy-intro-v2/armuzz_intro.py`
- Render native 60 FPS.
- 1620 frame terpisah untuk 27 detik.
- Hero drop 15.418 s.
- Timing keyframe dan transisi scene disesuaikan.
- Hook, subline, dan CTA diperbarui (CTA kemudian diminta revisi lagi).
- Aset maskot, gerak kamera, fly-through editor, particle X, dan visual inti dipertahankan.

### `legacy-intro-v2/render_all.sh`
- Mode 30/60 FPS; default 60.
- Chunk dihitung ulang sesuai FPS.
- Cache key checks mencakup frame rate.
- Mix audio default memakai offset 39.
- Output H.264 60 FPS.
- AAC 256 kbps, 48 kHz stereo.
- Loudness target `-14 LUFS`.

### `engine/build_release.sh`
- Track default di `engine/assets`.
- Default FPS 60 dan offset 39.
- Output pada `exports/intro-v2.2/`.
- Menjalankan renderer asal, export portrait, lalu validasi.

### `engine/portrait_export.py`
- Default portrait FPS 60.
- Layout vertical menggunakan video full 16:9 sebagai panel tengah dan versi blur/dim sebagai background.

### `engine/portrait_profile.json`
- Profil 1080×1920, 60 FPS.
- Hook/subline terbaru.

### `engine/validate_exports.py`
- Memvalidasi 60 FPS, H.264, AAC 48 kHz stereo, dimensi, dan durasi sekitar 27 detik.

### `server.js` dan `index.html`
- Output path diarahkan ke `v2.2`.
- API version 0.3.0.
- Label dashboard menunjukkan Creator Engine 0.3.0 dan Intro v2.2.
- Ada keterangan track mulai 00:39, sekitar 103 BPM, dan output 60 FPS.

### Tes dan dokumentasi
- `tests/test_audio_sync.py` dibuat dengan 4 tes.
- `tests/test_portrait_export.py` diperbarui untuk assertion 60 FPS.
- `tests/server.test.js` diperbarui untuk path v2.2.
- README, engine README, CHANGELOG diperbarui.
- Package version berubah ke 0.3.0.
- `.gitignore` mengecualikan render outputs/caches.

## 9. Perhatian saat melanjutkan

- Periksa source ZIP aktual sebelum mengasumsikan nama/isi file masih sama.
- Jangan memodifikasi source yang belum dibuka hanya berdasarkan dokumentasi ini.
- Gunakan commit `be9f64d` sebagai catatan kondisi terakhir, tetapi verifikasi ulang di ZIP/workspace saat diterima.
- Jangan mengganti desain inti atau maskot tanpa arahan.
- Perubahan copy kategori/CTA harus masuk sebagai perubahan terpisah yang mudah diuji.
