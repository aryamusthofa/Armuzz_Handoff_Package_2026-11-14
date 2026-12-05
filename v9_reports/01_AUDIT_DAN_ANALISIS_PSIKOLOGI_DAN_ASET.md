# Tahap 1 — Audit Menyeluruh: Aset Foto, Audio/SFX, Fondasi v7/v8 & Psikologi Retensi VT

**Tanggal:** 27 November 2026  
**Workspace:** `/storage/emulated/0/Documents/ProjectUniv/Armuzz_Handoff_Package_2026-11-14`  
**Target:** Mempersiapkan **Armuzz Intro v9** (kelanjutan inkremental v7 & v8) yang lebih halus (60 FPS + *subtle motion blur*), lebih interaktif, bebas label usang (`STREAMER`, `WEB DEV`), berdurasi ≤ 30 detik, dan dioptimalkan untuk retensi & *engagement* TikTok (VT).

---

## 1. Kesiapan Lingkungan & Tooling (Terverifikasi)

| Komponen | Versi / Spesifikasi | Status |
|---|---|---|
| Python | `3.14.10` | Siap |
| `python-numpy` / `python-pillow` / `python-scipy` | `2.5.5` / `13.0.0` / `1.18.1` | Terpasang & terverifikasi |
| FFmpeg & FFprobe | `9.1` (`libx264`, `aac`, `loudnorm`) | Terpasang & terverifikasi |
| Hardware | 8 CPU cores, ~7.6 GiB RAM | Cukup untuk render paralel per chunk |
| Tipografi Lokal | `Roboto` (Regular, Medium, Bold, Black) & `NotoSerif` (Regular, Bold) di `/system/fonts/` | Terverifikasi dimuat `PIL.ImageFont` |

---

## 2. Audit Teknis & Visual: Fondasi v7 & v8

Berdasarkan inspeksi kode (`armuzz_intro_project_lengkap.zip`), metadata `ffprobe`, dan inspeksi frame visual langsung:

### Spesifikasi v7 vs v8 Saat Ini
- **`armuzz_intro_v7.mp4`**: `1280×720`, `30 fps`, H.264, AAC 96 kHz stereo, durasi `26.000s`, audio `AUD-20261112-WA0942.mp3` dari detik 0 + SFX sintesis v3.
- **`armuzz_intro_v8_16x9.mp4`**: `1280×720`, `30 fps`, H.264, AAC 96 kHz stereo, durasi `27.000s`, 5 kartu polaroid di `CARD_T` + eksperimen *loop* di akhir.

### Temuan Masalah di v7 & v8 yang Harus Diperbaiki di v9
1. **Tabrakan Visual Kartu Polaroid & Teks Hero (`v8_175.png` / detik ~17.5s)**: Kartu Polaroid pertama (`armuzz`) muncul tepat menutupi tulisan `X Armuzz` dan `Arya Musthofa Roja` saat teks hero masih terang di tengah layar.
2. **Tabrakan Loop Outro (`v8_266.png` / detik ~26.6s)**: Di v8, efek glitch `WHO IS ARMUZZ?` muncul menimpa teks penutup (`Hi, I'm Armuzz` / URL / CTA) sebelum outro selesai memudar, sehingga terlihat bertumpuk.
3. **Identitas Tidak Akurat & Terlalu Sempit**:
   - Label `STREAMER` masih muncul di **Timeline UI**, **Hero Chip**, **Polaroid ke-3**, dan tagline **`Code it. Stream it. Ship it.`**.
   - Label `WEB DEV` masih dipakai (terlalu sempit dibanding keahlian aktual di foto referensi).
4. **Kartu Foto Masih Monoton**: 5 kartu di v7/v8 hanyalah *crop* dari satu foto yang sama (`cutout_raw.png` + `mascot_arya.png`).
5. **Motion 30 FPS Tanpa Motion Blur**: Pada sapuan kamera 3D cepat (detik 2–11) dan hentakan kartu (17.4–19.6s), gerakan 30 FPS terasa agak patah/strobing.
6. **Kekosongan Audio 0.0–1.3s**: Hasil ukur waveform `AUD-20261112-WA0942.mp3` menunjukkan RMS `0.00000` pada `0.0–1.3s` dan baru masuk di `1.4s` sebelum hit pertama `2.23s`. Pada video TikTok, 1.3 detik pertama yang sepi sangat berbahaya bagi retensi.
7. **CTA Penutup Terlalu Kaku / Kurang Mengundang Penonton Awam**: `Comment X if you know me • Follow` dan `Lagi bangun apa? Cerita di komentar.` kurang ramah bagi penonton yang baru pertama kali melihat akun Armuzz.

---

## 3. Audit & Kurasi 32 Aset di `references/AssetsReferences/`

Seluruh 32 gambar telah dibuka, diperiksa secara visual, dan dicek orientasi EXIF-nya:

### A. Aset Cutout & Profil Utama (Siap Pakai Langsung)
- `IMG_20251030_124427_868-fotor-bg-remover-2025110675256.png` (`3024×4032`, RGBA transparan): Foto Arya berseragam putih abu-abu SMK Negeri 1 Wonosobo, bersedekap rapi.
- `IMG_20260826_114347_061.png` (`4500×6000`, RGBA transparan): Foto Arya berjas almamater hijau tosca **UNSIQ**, pose berdiri tegas dan bersih.
- `grok_image_x85f4ke.jpg` (`480×640`): Pose kreatif retro membaca buku di antara kaset & radio vintage (cocok sebagai kartu sisi *creative/thinker*).

### B. Bukti Keahlian IT, Software & UI/UX (Menggantikan `WEB DEV` yang sempit)
- `IMG_20260113_084345_037.jpg` (`3456×4608`): Laptop ThinkPad menampilkan **VS Code** (proyek `NEMU FLUTTER` dengan Dart, integrasi API pembayaran Midtrans) dalam sesi Zoom *Magang Inovasi Training*.
- `IMG_20260126_164401_000.jpg` (`3456×4608`): Laptop ThinkPad menampilkan **Figma UI/UX Mobile** (*Business Media UI/UX*) bersama catatan tulisan tangan **MySQL & MariaDB** (RDBMS, DDL/DML/DCL).
- `890.jpg` (`2000×1273`): **Sertifikat Magang Industri PT Dieng Cyber Indonesia** — *Software Developer, Hardware, Networking & Training*, predikat **SANGAT BAIK** (SMK Negeri 1 Wonosobo).
- `logo-dieng-cyber-hd-scaled.png` (`2560×726`, RGBA): Logo PT Dieng Cyber Indonesia.
- `IMG_20260112_101757_568.jpg`, `IMG_20260113_144339_769.jpg`, `IMG_20260206_191450_197.jpg`, `IMG_8124.JPG` (catatan: `IMG_8124.JPG` memiliki EXIF `ori=8`, wajib `ImageOps.exif_transpose()`): Foto keseharian laptop ThinkPad (booting/keluar/dimasukkan tas).

### C. Pendidikan & Transformasi (SMK → Universitas / Informatika)
- `RPL-17.jpg` (`3480×2324`): Pelepasan/Wisuda ke-56 **SMK Negeri 1 Wonosobo** (19 Mei 2026), menerima ijazah memakai beskap & blangkon Jawa.
- `IMG_20260420_140403_895.jpg` (`3456×4608`): Berdiri mengenakan jas almamater di depan monumen emas **UNSIQ** (Universitas Sains Al-Qur'an).
- `images (13).jpeg` (`588×330`): Logo **FASTIKOM UNSIQ** (Fakultas Teknik & Ilmu Komputer).

### D. Aksi Panggung, Leadership & Public Speaking (Menggantikan `STREAMER` dengan Realita Nyata)
- `UMC (193 of 225).jpg` (`3814×2543`): **Aset paling kuat** — Arya berdiri di tengah lautan mahasiswa mengangkat satu kepalan tangan tinggi ke udara bersama ratusan peserta.
- `UMC (451 of 562).jpg` (`3936×2624`): **Aset sangat dinamis** — Arya berlari di karpet merah auditorium disambut barisan mahasiswa, dengan layar LED raksasa menayangkan dirinya di belakang.
- `UMC (179 of 225).jpg` (`3817×2545`): Berdiri memberi hormat di tengah ribuan mahasiswa.
- `UMC (188 of 225).jpg` (`3451×2301`): Memimpin interaksi massa dengan spanduk merah di belakang.
- `UMC (416 of 562).jpg` (`3936×2624`) & `DSC07028.JPG` (`3936×2624`): Menjadi MC/pembicara panggung di auditorium besar.
- `UMC (75 of 225).jpg` (`3915×2610`): Kolaborasi panggung acara BNI (`rejeki wondr BNI`).
- `IMG_1434.JPG` (`ori=6`, wajib `exif_transpose()` menjadi `2160×3840`): MC acara warga/kemerdekaan.

### E. Referensi Gaya Grafis & Peta (`images (41)–(45)`, `(18)`, `(53)–(54)`)
- `images (41)–(45).jpeg`: Referensi gaya visual **Globe / Peta Indonesia menyala merah** (dengan pin/label `X` dan tema `RUMAH / Indonesia`) serta peta ASEAN/dunia (`ISOLINEA`, `Earth`). Ini sangat cocok diintegrasikan ke dalam *UI Editor / Geo-Location HUD* di intro (misalnya *zoom-in* asal **Indonesia → Wonosobo** atau ikon globe interaktif di HUD!).

---

## 4. Audit Audio & Bahan SFX dari Storage Perangkat

### A. Musik Utama
1. **`AUD-20261112-WA0942.mp3`** (`185.06s`, sumber asli v7):
   - Tempo ~110.5 BPM (`8th-note` = `0.2716s`).
   - Karakter sangat enerjik, modern, cocok untuk TikTok.
   - Titik kunci terukur:
     - `0.00–1.35s`: senyap (`rms=0.000`) → peluang diisi *cinematic opening impact + riser* buatan + SFX agar detik ke-0 langsung menggebrak.
     - `2.230s`: Hit pertama.
     - `9.5–11.2s`: Penurunan energi (*build-up tension*).
     - `11.464s`: **DROP UTAMA** (`rms` melonjak drastis ke `~0.50`).
     - `17.440, 17.984, 18.522, 19.069, 19.608s`: **5 klik shutter kamera asli** di dalam lagu (terukur tepat tiap 1/2 beat!).
     - `27.0–29.0s`: Energi tetap mantap hingga `28.0s`, lalu melandai alami di `28.0–29.5s` (ideal untuk durasi v9 di **28.5 detik**, tetap ≤ 30 detik!).
2. **`X-COOL_Super_Slowed_User_Provided.mp3`** (`130.22s`, aset handoff v2.2): Vibe lebih gelap/slowed, akan tetap disimpan sebagai opsi cadangan atau referensi *bass sub-layer*.

### B. Bahan SFX Terpilih dari `/storage/emulated/0/Download/` (Sudah Didengar Langsung)
Dari puluhan file di `Download/` dan `Music/`, berikut SFX yang **serius, bersih, non-cringe, dan cocok** untuk dipadukan dengan sintesis DSP:
- **`53b1bab6-a8c3-4a1a-82db-7110ce1c29ef_6KNDGWD.mp3`** (`4.65s`, stereo 44.1 kHz): Efek *cinematic bass impact + metallic mechanical click + shimmer* (sangat mahal, cocok untuk transisi *Hero Drop* dan *Opening Hit*).
- **`vine-boom.mp3`** (`1.25s`, stereo 44.1 kHz): Sub-bass thump pendek dan padat untuk aksen pukulan teks hook & transisi.
- **`core-sound-effect.mp3`** (`0.70s`, stereo 44.1 kHz): Bass drop singkat bertenaga untuk *impact* micro-scene.
- **`shocked-sound-effect.mp3`** (`1.42s`, stereo 44.1 kHz): Impact dramatis tajam untuk aksen kejutan visual.
- **`undertakers-bell_2UwFCIe.mp3`** (`4.21s`, stereo 44.1 kHz): Dentuman bel gelap berat (bisa diambil transient/resonansinya tipis untuk momen klimaks).
- **`loading-lost-connection-green-screen-with-sound-effect-2_K8HORkT.mp3`** (`2.69s`, stereo 44.1 kHz): Suara sinyal digital/koneksi putus (di-chop tipis untuk *glitch pattern interrupt* 0–1s dan loop bridge).
- **`1-108.mp3`** (`2.12s`, stereo 44.1 kHz): Rentetan pop mekanis cepat (bisa dipotong per transient untuk suara ketikan/ikon interaktif).
- **`galaxy-meme.mp3`** (`18.98s`, stereo 48 kHz): Hanya bagian sapuan *riser/whoosh* kosmiknya bila diperlukan untuk transisi ambient.
- **`bone-crack.mp3`** (`1.07s`, stereo 44.1 kHz): Klik *snap* tajam (bisa dipakai sangat tipis sebagai layer *mechanical shutter snap* saat kartu foto menghantam).

*Catatan*: File meme suara vokal (seperti teriakan/suara tokoh/meme komedi) **tidak dipilih** karena akan merusak kesan elegan & profesional brand Armuzz.

---

## 5. Analisis Psikologi Retensi TikTok (VT) untuk Meledakkan Views

Agar video intro personal tidak langsung di-*swipe* dalam 2 detik dan mampu mendorong *completion rate*, *rewatch*, komentar, serta *follow*:

1. **0.0–1.5s — Pattern Interrupt Audio-Visual Instan**:
   - Jangan biarkan 1 detik pertama sepi! Kombinasikan dentuman pembuka + glitch sinyal digital + kilatan mikro 3 wujud cepat (siluet SMK → kode → panggung) sebelum terkunci di **"WHO IS ARMUZZ?"** + **"100% CODE. NO EDITING APPS."**.
   - Psikologi: memicu *Curiosity Gap* ("Siapa dia?" + "Seriusan ini dibikin cuma pakai kode?!").
2. **2.2–11.4s — Anti-Boring Pacing (Micro-Reward Setiap 1.0–1.5s)**:
   - Di TikTok, segmen panjang tanpa perubahan informasi visual adalah pembunuh retensi.
   - Setiap lompatan maskot pada beat **memicu reaksi UI interaktif**: ikon *toolbar* memantul, *ripple* merah menyebar, kode/UI di *viewer* langsung berganti menampilkan bukti nyata (VS Code Flutter, Figma UI/UX, Peta Indonesia/Wonosobo, Preview Glow) dan timeline playhead mengaktifkan kilau *keyframe* saat dilewati.
3. **11.46s — High-Dopamine Payoff & Authority Building**:
   - Hentakan drop musik tepat bersamaan dengan ledakan partikel **X**, *shockwave*, *camera shake*, dan kemunculan identitas akurat: **`Armuzz` (`Arya Musthofa Roja`)**, rumus **`Ar(ya) + Mu(sthofa) = Armuzz`**, dan 3 pilar yang jujur & luas: **`TECH BUILDER`** • **`INFORMATICS`** • **`CREATOR`**.
4. **17.44–22.0s — Contrast Twist ("Plot Twist" Pembuktian Nyata)**:
   - Penonton mengira "anak IT cuma di depan laptop". Tepat pada 5 klik *shutter* kamera asli lagu, 5 kartu interaktif menghantam layar membentuk perjalanan nyata: **(1) Ngoding Flutter & UI/UX → (2) Lulusan SMK & Sertifikat Industri Dieng Cyber → (3) Mahasiswa UNSIQ → (4) MC/Speaker Panggung Besar → (5) Foto Ikonik Kepalan Tangan di Lautan Mahasiswa!**
   - Efek psikologis: *respect + surprise* — penonton merasa mengenal sosok nyata di balik kode, bukan sekadar nama abstrak.
5. **22.0–28.5s — Clarity Outro, Zero-Friction CTA & Seamless Loop**:
   - Cutout bersih **Arya berjas UNSIQ** tampil berdampingan dengan tipografi elegan: **`Code. Create. Lead.`** (menggantikan `Stream it`).
   - CTA mudah bagi siapa saja (bukan cuma anak IT): **`Kenalan yuk — tulis "X" di komen  •  Follow`** (memberi aksi komentar 1-huruf yang sangat ringan untuk mendorong algoritma komentar VT + ajakan *follow*).
   - **0.7 detik terakhir (27.8–28.5s)** melakukan *clean zoom-collapse* ke gelap + *glitch whip* tanpa tabrakan teks, siap *loop* mulus kembali ke frame `0.00s`.

---

**Status Tahap 1:** Selesai & terverifikasi.  
**Langkah Berikutnya (Tahap 2):** Merancang arsitektur teknis **Armuzz Intro v9** (`28.5s`, 60 FPS native, *adaptive subtle motion blur*, format Master 16:9 & TikTok Native 9:16, serta pemetaan keyframe & aset lengkap).
