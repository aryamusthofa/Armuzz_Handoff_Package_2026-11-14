# 05 — DECISION LOG & CHANGELOG

## A. Keputusan dan arahan pengguna

| ID | Pernyataan / keputusan | Status |
|---|---|---|
| D-01 | Kembangkan dari Armuzz Intro v2.0, jangan mulai dari nol | Arahan eksplisit, masih berlaku |
| D-02 | Pertahankan identitas dan aset orisinal yang sudah ada kecuali diminta berubah | Prinsip kerja dari arahan pengguna dan konteks project |
| D-03 | Pengguna memberi file `X-COOL! (Super Slowed).mp3` untuk musik intro | Aset tersedia dan digunakan dalam render 0.3.0 |
| D-04 | Sinkronkan animasi terhadap lagu | Sudah diimplementasikan dalam 0.3.0 |
| D-05 | Render pada 60 FPS | Sudah diimplementasikan dan divalidasi pada output |
| D-06 | Hapus label `STREAMER` karena pengguna belum menjadi streamer | Arahan eksplisit terbaru, belum diimplementasikan |
| D-07 | `WEB DEV` terlalu spesifik; perlu kategori lebih luas | Arahan eksplisit terbaru, wording belum diputuskan |
| D-08 | Buat tampilan lebih interaktif | Arahan eksplisit terbaru, rincian belum diberikan |
| D-09 | Ganti CTA `Lagi bangun apa? Cerita di komentar.` karena membingungkan penonton awam | Arahan eksplisit terbaru, copy pengganti belum disetujui |
| D-10 | Revisi akan diberi secara lebih spesifik dan bertahap | Arahan eksplisit terbaru |

## B. Perubahan implementasi yang telah selesai pada Creator Engine 0.3.0

- Penambahan musik pengguna dengan potongan sumber dari 39 detik.
- Pulse map sekitar 103.36 BPM.
- Beat cue map dengan 8 marker.
- Renderer native 60 FPS.
- 1620 frame untuk 27 detik.
- Hero reveal diposisikan pada 15.418 detik video.
- SFX disederhanakan dan dilembutkan.
- Output horizontal + portrait.
- Portrait export full-source panel dengan background blur/dim.
- Validasi codec, resolusi, FPS, audio sample rate/channel, dan durasi.
- Dashboard/Server menunjukkan versi 0.3.0 dan Intro v2.2.
- Test audio sync, portrait, dan server diperbarui.
- Source committed ke branch fitur lokal.

## C. Perubahan yang belum dilakukan setelah kritik screenshot

Belum ada bukti bahwa source atau render sudah diperbarui untuk:
- menghapus `STREAMER`;
- mengganti `WEB DEV` dengan kategori yang lebih luas;
- membuat visual lebih interaktif sesuai arahan baru;
- mengganti CTA akhir.

Jangan menyebut hal-hal ini sudah selesai.

## D. Usulan assistant yang belum disetujui

`Ikuti perjalanan Armuzz.` pernah ditawarkan sebagai alternatif CTA. Statusnya hanya **usulan**, bukan pilihan final pengguna.

## E. Changelog pendek

### v2.0
- Source dasar dengan gerakan kamera/3D, maskot, editor fly-through, particle X, title, scene transition, procedural audio.

### Creator Engine 0.1.0
- Dashboard awal dan workflow ide/story sederhana.
- Template Hook Lab, Story Builder, checklist, localStorage project library, Markdown export.

### Creator Engine 0.2.0
- Dashboard terhubung ke local render engine.
- Local API, fixed build command, proteksi render duplikat, stages/status, download results.
- Dual-format export.
- Browser E2E berhasil pada dashboard versi ini.

### Creator Engine 0.3.0 / Intro v2.2
- Track pengguna dengan trim 39 detik.
- 60 FPS native.
- Beat sync dan SFX lebih terkendali.
- Master 16:9 dan TikTok 9:16.
- Automated validation.
- Render dan upload selesai menurut catatan sesi sebelumnya.

### Revisi berikutnya — belum diberi nomor versi
- Penghapusan STREAMER.
- Peluasan kategori WEB DEV.
- Interaktivitas visual ditingkatkan.
- CTA penutup disederhanakan agar jelas untuk audiens baru.

Nomor versi berikutnya jangan ditentukan sebelum scope revisi diketahui. Kemungkinan perubahan kecil bisa menjadi patch/minor update, tetapi keputusan versi harus mengikuti perubahan aktual.
