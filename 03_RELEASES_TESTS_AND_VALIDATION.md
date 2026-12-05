# 03 — RELEASES, TESTS & VALIDATION

## 1. Riwayat commit yang tercatat

Branch: `feature/intro-music-sync-60fps`

Commit terakhir:
- `be9f64d feat: sync Armuzz intro to user track at 60fps`

Commit sebelumnya:
- `8566235 feat: connect dashboard to local production engine`
- `d6420f6 feat: add dual-format intro production pipeline`
- `5fe8a23 feat: add vertical creator engine showcase render`

Git status setelah commit terakhir dilaporkan:
`## feature/intro-music-sync-60fps`

Artinya pada saat pemeriksaan sesi terdahulu working tree bersih. Source tidak dilaporkan sudah di-push ke GitHub; jangan mengasumsikan ada remote repository yang sudah tersinkron.

## 2. Pengujian sebelum render 0.3.0

Hasil yang tercatat:
- `npm test`: 9 JavaScript tests lulus.
- Python tests: 8 tests lulus.
- `node --check` untuk syntax JavaScript lulus.
- `py_compile` lulus.
- `bash -n` pada kedua script shell lulus.
- `git diff --check` lulus.
- Audio preview diekstrak menggunakan potongan musik dari detik 39; durasi sekitar 27 detik, stereo, 44.1 kHz.

Total test yang dilaporkan lulus: 17 (9 JS + 8 Python), selain pemeriksaan sintaks dan whitespace.

## 3. End-to-end render 0.3.0

Perintah yang dijalankan:
`npm run render:intro`

Tahap yang dilaporkan:
- `STAGE: MASTER`
- `STAGE: PORTRAIT`
- `STAGE: VALIDATE`
- `STAGE: COMPLETE`

Exit code: 0.

Render dilakukan native 60 FPS, 1620 frame untuk 27 detik.

## 4. Validator akhir

Validator `engine/validate_exports.py` melaporkan seluruh pengecekan true untuk kedua file:
- codec video H.264.
- resolusi sesuai target.
- 60 FPS.
- codec audio AAC.
- sample rate 48 kHz.
- stereo.
- durasi sesuai kisaran 27 detik.

Master:
- 1280×720, 60 FPS, 27.000 s.

Portrait:
- 1080×1920, 60 FPS, 27.008 s.

## 5. Pemeriksaan visual — batas yang harus jujur

- Still frames pada keyframes pernah dibuat.
- Contact sheet bernama `intro_v2_2_contact.jpg` pernah diekspor.
- Catatan sesi sebelumnya secara eksplisit menyatakan contact sheet **belum diperiksa secara visual oleh assistant** karena sandbox hanya mengembalikan teks.
- Browser E2E yang terbukti pernah dijalankan adalah untuk dashboard v0.2.0, bukan pengujian ulang penuh UI v0.3.0.

Oleh sebab itu, jangan mengklaim bahwa hasil visual v2.2 sudah melalui inspeksi visual penuh frame-by-frame atau bahwa browser test v0.3.0 telah dijalankan jika tidak mengulangnya.

## 6. Browser test yang pernah dilakukan pada versi sebelumnya

Untuk Creator Engine 0.2.0:
- Dashboard button menjalankan render aktual sampai selesai.
- Link hasil muncul di dashboard.
- Tidak ada JavaScript page errors yang dilaporkan.
- Layout diuji pada viewport 390 px dan 1440 px.
- Tidak terjadi horizontal overflow pada dua viewport tersebut.

Ini adalah bukti versi 0.2.0, bukan bukti otomatis bahwa semua perilaku UI 0.3.0 sama.

## 7. Hasil dan ukuran file render

| Output | Resolusi | FPS | Durasi | Ukuran |
|---|---:|---:|---:|---:|
| Master 16:9 | 1280×720 | 60 | 27.000 s | 15,798,679 bytes |
| TikTok 9:16 | 1080×1920 | 60 | 27.008 s | 9,473,154 bytes |

## 8. Kualitas dan engagement

Validasi teknis membuktikan karakteristik file (codec, dimensi, frame rate, audio, durasi). Ia **tidak** membuktikan engagement, retention, jumlah views, atau performa algoritma platform. Semua itu tetap harus dinilai dari hasil distribusi dan data audiens yang sah, bukan dijanjikan berdasarkan spesifikasi render.
