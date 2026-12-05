# Tahap 3 — Progres Build & QA Report v9

**Tanggal:** 27 November 2026
**Status:** 🔄 Rendering in progress

---

## 1. File yang Dibangun

| File | Deskripsi | Status |
|---|---|---|
| `timing.py` | Grid beat lagu (G0=2.23, P=0.2716), DROP, LAND, TAKE | ✅ Tested |
| `warpmap.py` | Peta waktu animasi↔video, 28.5s, 5 shutter hits | ✅ Tested |
| `armuzz_audio_v9.py` | Mixer audio: lagu + 20+ tipe SFX sintetis + sampled SFX | ✅ Audio exported |
| `armuzz_intro_v9.py` | Render engine utama: 60fps, motion blur adaptif, 5 kartu foto real | ✅ Stills validated |
| `render_all_v9.sh` | Pipeline render otomatis | ✅ Ready |

## 2. Perubahan dari v7/v8

### Identitas (Confirmed by User)
| Elemen | v7/v8 | v9 |
|---|---|---|
| Timeline Layers | WEB DEV, STREAMER, CONTENT, STUDENT | SOFTWARE ENG, INFORMATIC ENG, VIBE CODE, IDENTITY // X |
| Identity Pills | WEB DEV, STREAMER, INFORMATICS | SOFTWARE ENGINEER, INFORMATIC ENGINEER, VIBE CODE ENG // GEN AI |
| Tagline | Code it. Stream it. Ship it. | Idea. Execute. Results, Special To You. |
| CTA | Comment X if you know me • Follow | Salam kenal! Tulis "X" di komen • Follow |
| Opening Hook | 100% CODE. 0% EDITING SOFTWARE. | 100% AURA. NO FAKE SMILE. FROM BEGINNER TO ENGINEER |

### Teknis
- **FPS**: 30 → **60** (native, bukan interpolasi)
- **Durasi**: 27.0s → **28.5s**
- **Partikel**: 16000 → **18000**
- **Kartu Foto**: 4 (gradient+cutout) → **5 foto real** dari `references/AssetsReferences/`
- **Motion Blur**: Tidak ada → **Adaptif 3-subsample temporal blend** (shutter ~130°)
- **Cutout Finale**: Tidak ada → **Arya berjas UNSIQ** dengan red rim glow + breathing camera
- **HUD**: Tidak ada → **RENDER 60FPS / v9.0 // PURE PYTHON** di pojok kanan atas
- **Opening Dead Zone**: 0.0-1.3s diam → **Cinematic impact + riser + glitch fill**
- **Hero-Card Overlap Bug**: FIXED — hero fades 16.65-17.35s, kartu masuk 17.44s
- **Loop-End Glitch Bug**: FIXED — clean fade to black 27.7-28.5s

### 5 Kartu Foto Real-Life
1. `TECH // FLUTTER & UI-UX` — VS Code + Flutter (IMG_20260113_084345_037.jpg)
2. `DIENG CYBER • SANGAT BAIK` — Sertifikat internship (890.jpg)
3. `INFORMATICS • UNSIQ` — Kampus UNSIQ (IMG_20260420_140403_895.jpg)
4. `ON STAGE • SPEAKER` — Red carpet auditorium (UMC (451 of 562).jpg)
5. `NOT JUST BEHIND A SCREEN.` — Kepalan tangan di lautan mahasiswa (UMC (193 of 225).jpg) **[center hero, 1.25x scale]**

## 3. Validasi Stills (8 Keyframes)

| Waktu | Adegan | Hasil |
|---|---|---|
| t=0.5s | Hook "WHO IS ARMUZZ?" + glitch + HUD | ✅ Clean, layers terlihat |
| t=2.0s | 3D editor fly-through, maskot visible | ✅ Perspektif bersih |
| t=11.5s | DROP — shockwave ring expanding | ✅ Efek dramatis |
| t=16.5s | Hero identity — pills visible | ✅ Teks terbaca, partikel X |
| t=17.5s | Card 1 muncul, hero sudah fade | ✅ **BUG FIXED** — tidak ada overlap |
| t=22.0s | Outro mulai — intro text muncul | ✅ Layout bersih |
| t=25.0s | Full outro + cutout Arya berjas UNSIQ | ✅ Tagline + cutout + glow |
| t=27.0s | Menjelang loop bridge | ✅ Fade ke gelap dimulai |

## 4. Audio Validasi

| Segment | RMS | Peak | Catatan |
|---|---|---|---|
| 0-3s | 0.147 | 0.81 | Opening impact fill ✅ (bukan diam) |
| 3-6s | 0.213 | 0.69 | Fly-through + whoosh |
| 6-9s | 0.206 | 0.67 | Glow activation |
| 9-12s | 0.233 | 0.92 | Build-up → DROP |
| 12-15s | 0.285 | 0.88 | Hero reveal + sparkle |
| 15-18s | 0.258 | 0.66 | Card gallery hits |
| 18-21s | 0.277 | 0.90 | Cards continue + downlifter |
| 21-24s | 0.236 | 0.66 | Outro typing |
| 24-27s | 0.230 | 0.63 | CTA + fade |
| 27-28s | 0.171 | 0.62 | Loop bridge fade |

**Tidak ada segment dengan RMS=0 (dead zone tereliminasi).**

## 5. Render Status

- **Target**: 1710 frames (28.5s × 60fps)
- **Format**: H.264, CRF 18, yuv420p, `-movflags +faststart`
- **Audio**: PCM 48kHz stereo → akan di-mux ke AAC 192kbps
- **Estimasi waktu**: ~1-3 jam (mobile hardware, 8 cores)

---

**Langkah Berikutnya:**
1. ⏳ Tunggu render selesai
2. Mux audio + video → `Armuzz_Intro_v9_16x9.mp4`
3. Convert ke 9:16 TikTok → `Armuzz_Intro_v9_TikTok_9x16.mp4`
4. Final QA: ffprobe + keyframe validation
