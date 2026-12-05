# 00 — MASTER HANDOFF: ARMUZZ INTRO & CREATOR ENGINE

## 1. Ringkasan status dalam satu pandangan

| Aspek | Status terakhir yang tercatat |
|---|---|
| Proyek | Armuzz Intro v2.2, dibangun melalui Armuzz Creator Engine 0.3.0 |
| Arah pengerjaan | Iterasi dari fondasi v2.0; bukan membuat ulang dari nol |
| Versi engine | 0.3.0 |
| Versi video | Intro v2.2 |
| Branch source | `feature/intro-music-sync-60fps` |
| Commit terakhir | `be9f64d feat: sync Armuzz intro to user track at 60fps` |
| Git status terakhir | Bersih setelah commit (`## feature/intro-music-sync-60fps`) |
| Durasi output | Sekitar 27 detik |
| Frame rate | 60 FPS native pada master dan portrait |
| Output horizontal | 1280×720 H.264 + AAC stereo 48 kHz |
| Output portrait/TikTok | 1080×1920 H.264 + AAC stereo 48 kHz |
| Musik | Potongan file pengguna mulai detik 39, sepanjang sekitar 27 detik |
| Render terakhir | Selesai; build code 0 dan validator seluruh cek yang dilaporkan bernilai true |
| Upload hasil | Master, TikTok, dan ZIP source 0.3.0 memiliki URL CDN tercatat; status terakhir dilaporkan HTTP 200 |
| Revisi paling baru | Hapus label `STREAMER`, perluas `WEB DEV`, buat visual lebih interaktif, ganti CTA penutup yang membingungkan |
| Revisi terbaru sudah diimplementasikan? | **Belum**. Ini adalah arahan baru setelah render v2.2 selesai. |

## 2. Tujuan proyek

Membuat video intro/identitas personal Armuzz yang menarik untuk penonton baru, jelas, mudah dipahami, dan punya kekuatan visual serta ritme yang baik. Video bukan sekadar daftar informasi personal atau kumpulan label pekerjaan. Ia harus mengenalkan sosok/identitas Armuzz melalui storytelling visual.

Kualitas yang dituju:
- Pembukaan cepat menarik perhatian tanpa membuat identitas membingungkan.
- Identitas utama mudah ditangkap oleh orang yang belum mengenal Armuzz.
- Visual, gerak kamera, transisi, teks, dan musik terasa terencana.
- Interaksi visual lebih hidup, bukan hanya elemen statis yang muncul satu per satu.
- Penutup punya pesan yang dipahami audiens umum, termasuk penonton non-IT.
- Hasil teknis rapi dan cocok untuk distribusi horizontal maupun vertikal.
- Engagement menjadi sasaran kreatif, tetapi tidak ada klaim bahwa viral/views/engagement dapat dijamin.

## 3. Prinsip kerja dan preferensi pengguna

1. **Jangan mulai dari nol.** Fondasi Armuzz Intro v2.0 harus dikembangkan secara inkremental.
2. **Jaga aset orisinal.** Jangan mengganti maskot, simbol, atau karakter desain utama tanpa arahan.
3. **Jangan menambahkan klaim identitas yang tidak benar.** Contoh terbaru: pengguna belum menjadi streamer, jadi label `STREAMER` tidak boleh digunakan.
4. **Hindari spesifikasi identitas terlalu sempit.** `WEB DEV` dianggap terlalu spesifik sebagai label identitas dan perlu diganti dengan kategori yang lebih luas setelah pengguna memberi arahan.
5. **Ramah penonton baru.** Hindari bahasa/CTA yang hanya dipahami orang IT.
6. **Jangan mengunci copy usulan sebagai final.** Pengguna menyatakan masih akan memberi revisi lebih spesifik secara bertahap.
7. **Utamakan hasil nyata dan laporan jujur.** Bedakan file yang sudah benar-benar dirender/diunggah/diuji dari ide atau rencana.
8. **Iterasi, bukan improvisasi liar.** Revisi harus menjaga bagian yang sudah disetujui dan hanya mengubah yang diminta.

## 4. Sumber dan asal fondasi

- Fondasi awal berasal dari source ZIP `Armuzz Intro v2.0` yang pernah diberikan melalui tautan CDN.
- Source v2.0 diekstrak dalam lingkungan kerja terdahulu ke `/home/user/armuzz_engine/source`.
- Aset dasar yang diketahui: `mascot_arya.png` dan `armuzz_symbol.svg`.
- Renderer awal: `armuzz_intro.py`.
- Audio helper awal: `armuzz_audio.py`.
- Script render chunk: `render_all.sh`.
- Source v2.0 dipertahankan dalam folder `legacy-intro-v2/` di dalam project versi Creator Engine.
- Pengguna secara eksplisit meminta agar proyek yang sudah ada dikembangkan dari v2.0, bukan membangun ulang dari awal.

Tautan sumber awal yang pernah tercatat:
`https://d2ol7oe51mr4n9.cloudfront.net/user_3LumxG8yZRcULMFNqYaX50laPD0/63809e00-5673-41f1-b790-dc6cbbc92a28.zip`

## 5. Perjalanan versi yang diketahui

### Armuzz Intro v2.0 — fondasi

Versi yang sudah memiliki adegan kamera 3D, animasi maskot, fly-through editor, reveal partikel berbentuk X, judul, transisi adegan, dan sistem audio/SFX prosedural. Ini adalah dasar yang dipertahankan.

### Creator Engine 0.1.0 — dashboard awal

Dari catatan implementasi terdahulu: dashboard lokal dengan Idea Lab, Hook Lab (4 opsi template, bukan LLM live), Story Builder, checklist kesiapan draft, project library berbasis localStorage, export Markdown, serta aset identitas Armuzz.

### Creator Engine 0.2.0 — koneksi dashboard ke production engine

Fitur yang tercatat:
- Node API server.
- Tombol Production Engine pada dashboard.
- Local render API yang menjalankan build command tetap/fixed.
- Proteksi terhadap render duplikat.
- Status tahapan produksi dan tautan unduhan output.
- Pipeline output dua format.
- Browser end-to-end test pernah dilakukan pada versi ini: tombol dashboard memicu render sungguhan sampai selesai, tautan hasil muncul, tidak ada JS page errors, dan tampilan diuji di lebar 390 px serta 1440 px tanpa horizontal overflow.

### Creator Engine 0.3.0 / Armuzz Intro v2.2 — status terbaru yang ter-render

Fokus utama perubahan:
- Sinkronisasi ke musik pengguna.
- Native 60 FPS dengan 1620 frame untuk 27 detik.
- Timing hero reveal dipindahkan ke `15.418` detik pada timeline video.
- Pengurangan SFX klik/chime acak agar audio tidak terasa ramai.
- Perbaikan export horizontal dan portrait.
- Penambahan validasi output.
- Dashboard diberi label Creator Engine 0.3.0 dan Intro v2.2.

## 6. Arahan revisi terbaru dari pengguna (14 November 2026)

Pengguna melihat screenshot hasil/adegan identitas dan menyampaikan:

- Ia belum menjadi streamer; label `STREAMER` harus dihilangkan karena dapat membuat orang salah paham.
- `WEB DEV` jangan terlalu spesifik; kategori tersebut perlu dibuat lebih luas.
- Tampilan harus terasa lebih interaktif.
- Copy penutup `Lagi bangun apa? Cerita di komentar.` dianggap membingungkan bagi penonton awam yang belum mengenal pengguna. Kalimat akhir harus lebih mudah dipahami.
- Pengguna punya revisi lebih rinci yang akan diberikan bertahap.
- Pengguna mengatakan saat itu tidak bisa mengunggah file tambahan karena terkena limit upload; komunikasi revisi bisa dilanjutkan lewat teks.

Pada respons setelah itu sempat diusulkan kalimat `Ikuti perjalanan Armuzz.`. **Itu hanya usulan sementara dari assistant, bukan persetujuan final pengguna.** Jangan anggap CTA final sebelum pengguna menyetujuinya.

## 7. Keadaan operasional saat handoff

Render 0.3.0 sudah selesai pada lingkungan kerja terdahulu. Paket dokumentasi ini tidak membawa lingkungan sandbox aktif atau proses render aktif. Untuk mengubah source, percakapan baru perlu mengakses/ menerima source ZIP atau workspace yang relevan. Jangan mengaku masih memiliki sesi sandbox lama hanya karena path atau commit tercantum di dokumen.

Path project yang tercatat di lingkungan sebelumnya:
`/home/user/armuzz_engine/package/Armuzz_Creator_Engine_0.2.0`

Branch:
`feature/intro-music-sync-60fps`

Commit terakhir:
`be9f64d`

## 8. Instruksi paling penting bagi percakapan baru

- Mulai dengan membaca seluruh file handoff ini.
- Minta/terima ZIP tambahan yang disebut pengguna dan inspeksi isinya sebelum menjadikannya sumber kebenaran.
- Jika pengguna mengunggah ZIP source, identifikasi struktur, versi, README, commit/version metadata, dan perubahan lokal sebelum menyentuh file.
- Jangan menimpa source atau menghapus aset lama.
- Jangan mengubah seluruh video hanya berdasarkan satu screenshot; tunggu atau gunakan arahan revisi spesifik pengguna secara bertahap.
- Catat revisi sebagai requirement, tandai usulan sebagai usulan, kemudian implementasikan secara inkremental.
- Jalankan tes yang relevan setelah perubahan kode dan periksa hasil render secara visual bila alat dan file output tersedia.
