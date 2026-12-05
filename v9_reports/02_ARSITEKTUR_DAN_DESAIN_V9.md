# Tahap 2 — Arsitektur Gerak, Desain Interaktif & Spesifikasi Armuzz Intro v9

**Tanggal:** 27 November 2026  
**Target Output:**
- **Master Horizontal (`Armuzz_Intro_v9_16x9.mp4`)**: `1280×720` (atau opsional HD `1920×1080`), **60 FPS native**, H.264, AAC 48 kHz stereo, durasi **`28.500s`** (1710 frame, sesuai batas ≤ 30 detik).
- **TikTok Native Portrait (`Armuzz_Intro_v9_TikTok_9x16.mp4`)**: `1080×1920`, **60 FPS native**, komposisi vertikal native (*full-screen portrait*, aman dari *safe-zone* UI TikTok kanan & bawah).

---

## 1. Perbaikan Revisi Identitas & Copywriting (100% Bebas Klaim Usang)

| Elemen | Versi Lama (v7 / v8 / v2.2) | Versi Baru (v9) | Alasan |
|---|---|---|---|
| Timeline Layers UI | `WEB DEV`, `STREAMER`, `CONTENT`, `STUDENT` | `IDENTITY // X`, `TECH BUILDER`, `INFORMATICS`, `CREATOR` | Menghapus `STREAMER` & memperluas `WEB DEV` |
| Hero Identity Pills | `WEB DEV`, `STREAMER`, `INFORMATICS` | `TECH BUILDER`, `INFORMATICS`, `CREATOR` | Akurat dengan sertifikat Software Dev, proyek Flutter/Figma, kuliah FASTIKOM UNSIQ, & aktivitas panggung |
| Opening Hook Subline | `100% CODE. 0% EDITING SOFTWARE.` | `100% CODE. NO EDITING APPS.` | Lebih ringkas, cepat terbaca dalam 1 detik di HP, dan langsung memancing rasa kagum audiens TikTok awam |
| Tagline Outro | `Code it. Stream it. Ship it.` | `Code. Create. Lead.` | Menghapus `Stream it.`, selaras dengan bukti ngoding + panggung kepemimpinan di kartu foto |
| CTA Penutup | `Comment X if you know me • Follow` / `Lagi bangun apa? Cerita di komentar.` | `Salam kenal! Tulis "X" di komen  •  Follow` | Ramah untuk penonton baru non-IT, memicu komentar 1 huruf berfriksi nol untuk algoritma VT |

*Catatan:* Identitas inti tetap dijaga utuh: ikon **X**, **`Armuzz`**, **`Arya Musthofa Roja`**, formula **`Ar(ya) + Mu(sthofa) = Armuzz`**, dan URL **`armuzzdev.infinityfreeapp.com`**.

---

## 2. Peta Alur & Storytelling Interaktif (`0.000s` – `28.500s`)

Semua titik aksi utama tetap terkunci ke *beat grid* terukur lagu `AUD-20261112-WA0942.mp3` (`G(k) = 2.23 + 0.2716 × k`):

| Rentang Waktu (`tv`) | Anchor / Beat | Adegan & Interaktivitas Visual v9 | Tujuan Psikologis (VT) |
|---|---|---|---|
| **`0.000 – 2.230s`** | `0.00s`, `0.55s`, `G(0)=2.230s` | **Opening Hook + Quick Silhouette Flash**: Kilatan mikro siluet/foto cepat (SMK → kode → panggung) + glitch RGB tipis + `WHO IS ARMUZZ?` + `100% CODE. NO EDITING APPS.` + HUD `RENDER 60FPS`. | *Pattern Interrupt* instan pada detik 0.1 & *Curiosity Gap* |
| **`2.230 – 6.200s`** | `G(0), G(2), G(4), G(6), G(8), G(10)` | **Reactive 3D Editor Fly-Through**: Maskot Arya melompat antar ikon *toolbar*. Setiap pendaratan memicu **spring squash ikon + shockwave ripple merah**. Di dalam *Viewer*, muncul **Peta Geo-Location Indonesia → Wonosobo** (terinspirasi referensi peta `images (43)/(45)`), lalu bertransisi ke **preview live Flutter VS Code & Figma UI/UX**! | *Micro-dopamine* tiap ~0.54s agar penonton tidak bosan di zona rawan *scroll* 3–6 detik |
| **`6.200 – 9.300s`** | `G(15)=6.304s` | **Effects & Glow Activation**: Maskot mendarat di preset `Glow`; panel kanan menyala + slider efek bergerak hidup; teks `ARMUZZ` menyala bersama preview kartu sertifikat & kampus di panel kiri. | Menunjukkan proses "kode menjadi visual" secara interaktif |
| **`9.300 – 11.464s`** | `G(24)=8.748s`, `G(32)=10.921s` | **Timeline Scrub & Tension Build**: Kamera meluncur menyusuri timeline baru (`TECH BUILDER`, `INFORMATICS`, `CREATOR`); setiap melewati diamond *keyframe*, diamond menyala memancarkan percikan kilau; *viewer* menampilkan pratinjau `"Code. Create. Lead."` sebelum kamera menyelam masuk. | Membangun tensi menuju *drop* |
| **`11.464 – 16.650s`** | **`G(34)=11.464s` (DROP!)** | **Hero X Particle Reveal & Identity**: *Shockwave* merah + *flash* + *impact camera shake* (redaman cepat). **18.000 partikel** membentuk simbol **X** dengan cincin HUD berdenyut mengikuti bass. Muncul bertahap: `X Armuzz` → `Arya Musthofa Roja` → `Ar(ya) + Mu(sthofa) = Armuzz` → 3 pill spring-pop (`TECH BUILDER`, `INFORMATICS`, `CREATOR`). **Pada `16.65–17.35s`, teks hero memudar/zoom-out bersih** agar tidak bertabrakan dengan kartu foto! | *Payoff* identitas berstatus tinggi yang rapi dan mudah dibaca |
| **`17.440 – 22.100s`** | **5 Shutter Hits:** `17.440`, `17.984`, `18.522`, `19.069`, `19.608s` | **5-Beat Real-Life Proof Gallery**: Setiap klik *shutter* memicu kilatan kamera + bingkai *viewfinder* + hantaman kartu kaca gelap dengan foto nyata dari `references/AssetsReferences/`:<br>1. `TECH // FLUTTER & UI-UX` (`IMG_20260113_084345_037` & `IMG_20260126_164401_000`)<br>2. `DIENG CYBER • SANGAT BAIK` (`890.jpg` + badge `RPL-17`)<br>3. `INFORMATICS • UNSIQ` (`IMG_20260420_140403_895`)<br>4. `ON STAGE • SPEAKER` (`UMC (451 of 562).jpg`)<br>5. **CENTER HERO:** `UMC (193 of 225).jpg` (kepalan tangan di tengah lautan mahasiswa) — `"NOT JUST BEHIND A SCREEN."` | *Plot twist* emosional & pembuktian otentik yang memicu rasa kagum & *respect* |
| **`22.100 – 27.700s`** | `G(73)=22.057s` – `27.70s` | **Personal Cutout Finale + CTA**: Cutout bersih **Arya berjas UNSIQ** (`IMG_20260826_114347_061.png`, dengan efek *glow rim* merah halus & pernapasan kamera lambat) tampil bersama `[X] Hi, I'm Armuzz`, **`Code. Create. Lead.`**, `Arya Musthofa Roja`, `armuzzdev.infinityfreeapp.com`, dan tombol pill berdenyut **`Salam kenal! Tulis "X" di komen  •  Follow`**. | Koneksi personal manusiawi + ajakan komentar & *follow* yang jelas bagi audiens umum |
| **`27.700 – 28.500s`** | Loop Bridge | **Clean Loop Collapse**: Seluruh elemen outro mengecil mulus ke gelap (`28.15s`), diikuti kilas *scanline* X tipis (`28.20–28.50s`) **tanpa menumpuk teks di atas outro**, siap menyambung mulus kembali ke `0.000s`. | Memicu *replay* otomatis di TikTok tanpa cacat visual |

---

## 3. Arsitektur Teknis Kehalusan Motion & Motion Blur

1. **60 FPS Native (`1710 frame` untuk `28.5s`)**:
   - Seluruh kurva kamera (`PchipInterpolator`), lompatan maskot, spring physics tombol/pill, partikel, dan tipe huruf dievaluasi pada `t = frame / 60.0`.
   - Tidak ada interpolasi frame sintetis FFmpeg (`minterpolate`) yang berisiko menimbulkan artefak leleh (*warping*) pada teks kecil.
2. **Adaptive Sub-Frame Temporal Motion Blur (Tipis & Presisi)**:
   - Untuk memberikan nuansa sinematik (*shutter angle* ~130°, tidak kabur berlebihan) tanpa mengorbankan ketajaman teks statis:
     - Engine menghitung kecepatan gerak kamera & overlay pada frame `i`.
     - Saat berada pada jendela gerak cepat (sapuan kamera 3D `2.1–14.8s`, hantaman kartu `17.3–20.1s`, transisi whip `21.7–22.3s`, loop collapse `27.7–28.5s`), frame dirender sebagai campuran berbobot **3 sub-sample waktu** (`t - 0.36*dt`, `t`, `t + 0.36*dt` dengan bobot `[0.22, 0.56, 0.22]`).
     - Saat adegan tenang/membaca teks (`WHO IS ARMUZZ?` lock, `Hero Identity` settle, `Outro` baca CTA), render tetap tajam 100% tanpa blur berlebih.
3. **Resampling & Anti-Aliasing Berkualitas Tinggi**:
   - `ImageOps.exif_transpose()` wajib diterapkan pada semua foto referensi agar orientasi portrait/landscape (`IMG_1434.JPG`, `IMG_8124.JPG`) tidak miring.
   - Transformasi kartu dan sprite maskot memakai `Image.BICUBIC` / `Image.LANCZOS`.
4. **Dukungan Dual-Layout (`16:9` & `9:16` Native)**:
   - Kamera 3D, *viewport* proyeksi, ukuran UI *cards*, posisi teks Hero, dan posisi Cutout Outro dihitung secara parametrik terhadap dimensi kanvas `(W, H)`:
     - `16x9`: `1280×720` (kontinuitas langsung dengan v7/v8).
     - `9x16`: `1080×1920` (komposisi vertikal sejati dengan *safe-margin* TikTok: atas ≥ 150px, bawah ≥ 340px, kanan ≥ 140px).

---

**Status Tahap 2:** Selesai.  
**Langkah Berikutnya (Tahap 3):** Kurasi, pemotongan presisi, sintesis pelapis, dan *mastering* audio + SFX v9 (`28.500s`, 48 kHz stereo, `-14 LUFS`).
