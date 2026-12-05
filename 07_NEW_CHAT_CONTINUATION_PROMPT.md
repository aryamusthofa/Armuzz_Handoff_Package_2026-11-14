# 07 — PROMPT UNTUK CHAT BARU

Salin bagian berikut ke percakapan baru bersama file ZIP handoff ini. Jika ada ZIP tambahan yang disebut sebelumnya, unggah juga ZIP tambahan itu di chat baru.

---

Kita melanjutkan proyek **Armuzz Intro v2.2 / Armuzz Creator Engine 0.3.0** dari dokumentasi handoff yang saya lampirkan. Baca seluruh dokumentasi di ZIP terlebih dahulu, khususnya `00_MASTER_HANDOFF.md`, `01_CREATIVE_BRIEF_AND_IDENTITY.md`, `02_TECHNICAL_IMPLEMENTATION.md`, `03_RELEASES_TESTS_AND_VALIDATION.md`, `04_ASSETS_AND_DELIVERABLES.md`, `05_DECISION_LOG_AND_CHANGELOG.md`, dan `06_BACKLOG_AND_OPEN_ITEMS.md`.

**Jangan mulai dari nol.** Proyek ini berasal dari Armuzz Intro v2.0 dan telah dikembangkan sampai Creator Engine 0.3.0 / Intro v2.2. Pertahankan fondasi, struktur, aset, dan logika yang sudah ada. Sebelum mengubah kode, inspeksi source ZIP terbaru yang saya unggah, pahami struktur dan versi aktual, lalu cocokkan dengan dokumentasi handoff. Jangan berasumsi path sandbox lama masih aktif.

Revisi terbaru yang sudah pasti:
1. Saya belum menjadi streamer, jadi hapus label `STREAMER` dan jangan menggantinya dengan klaim status yang belum saya konfirmasi.
2. `WEB DEV` terlalu spesifik; kategori penggantinya harus lebih luas, tetapi jangan memilih wording final tanpa arahan saya.
3. Tampilan harus lebih interaktif dan hidup secara visual, tetapi jangan membuatnya ramai atau menambahkan efek tanpa tujuan.
4. CTA akhir `Lagi bangun apa? Cerita di komentar.` harus diganti karena penonton awam yang belum mengenal saya dapat bingung. `Ikuti perjalanan Armuzz.` pernah diusulkan, tetapi belum saya setujui; jangan anggap itu final.
5. Saya akan memberi revisi lebih spesifik secara bertahap. Catat arahan saya dan jangan mengunci keputusan kreatif yang belum saya setujui.

Kondisi teknis 0.3.0 yang tercatat:
- Native 60 FPS, 1620 frame untuk 27 detik.
- Musik pengguna dipotong dari detik 39 selama 27 detik.
- Analisis sekitar 103.36 BPM; marker hero reveal 15.418 detik timeline video.
- Output master 1280×720 60 FPS, 27.000 detik.
- Output portrait 1080×1920 60 FPS, 27.008 detik.
- Keduanya H.264 + AAC stereo 48 kHz dan lolos validator yang dilaporkan sebelumnya.
- Test sebelumnya 9 JavaScript + 8 Python lulus; browser E2E tercatat untuk versi 0.2.0, bukan bukti otomatis untuk 0.3.0.
- Commit terakhir yang tercatat `be9f64d` pada branch `feature/intro-music-sync-60fps`, tetapi verifikasi ulang pada source ZIP yang benar-benar tersedia.

Tautan video hasil lama, source ZIP 0.3.0, dan musik tercatat di `04_ASSETS_AND_DELIVERABLES.md`. Jangan menyatakan URL masih aktif tanpa memeriksa ulang. ZIP source 0.3.0 tidak ikut tertanam dalam handoff dokumentasi ini; saya dapat mengunggahnya terpisah.

Cara bekerja:
- Jaga backup dan jangan merusak versi lama.
- Bekerja inkremental dari source yang benar.
- Untuk perubahan logic, pakai test-driven workflow: pahami kebutuhan, buat/perbarui test, implementasikan, jalankan tes, lalu validasi hasil.
- Setelah perubahan kreatif, lakukan inspeksi visual output nyata jika memungkinkan.
- Bedakan dengan jelas apa yang sudah selesai, apa yang baru ide, dan apa yang belum dapat diverifikasi.
- Jangan menjanjikan engagement/views/viral; fokus pada kualitas hook, clarity, pacing, retention design, dan kualitas teknis.

Mulai dengan mengonfirmasi secara ringkas apa yang terbaca dari file ZIP/source yang tersedia dan sebutkan keadaan project yang benar-benar berhasil diverifikasi. Setelah itu lanjutkan revisi tanpa mengulang pertanyaan yang jawabannya sudah ada di dokumen.

---
