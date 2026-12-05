# HANDOFF v10 — Armuzz Intro

**Tanggal handoff:** 29 Nov 2026
**Untuk:** chat / agent berikutnya
**Status:** v9 selesai & tervalidasi. v10 = penyempurnaan lanjutan.

---

## 1. Lokasi project

```
/storage/emulated/0/Documents/ProjectUniv/Armuzz_Handoff_Package_2026-11-14/
├── v9FixedFinal.mp4              16:9 1280×720 60fps
├── v9FixedFinal_9x16.mp4         9:16 1080×1920 60fps
├── exports/
│   ├── v9FixedFinal_1x1.mp4      1:1 1080×1080 (feed IG)
│   ├── v9FixedFinal.srt          subtitle
│   ├── thumb_wall.png            kandidat thumbnail
│   └── thumb_outro.png           kandidat thumbnail
├── armuzz_intro_v9/              ← SOURCE CODE
│   ├── armuzz_intro_v9.py        renderer utama (1280×720)
│   ├── armuzz_audio_v9.py        audio engine
│   ├── make_portrait.py          9:16 compositor
│   ├── make_preview.py           storyboard preview
│   ├── render_all_v9.sh          pipeline lengkap
│   ├── timing.py / warpmap.py    timing & pemetaan animasi→video
│   ├── armuzz_transitions.json   rencana transisi
│   ├── AUDIT_DEEP_V10.md         audit terakhir
│   ├── STATUS_V10.md             status & riwayat fix
│   └── RENDER_STATUS.md
└── references/AssetsReferences/  100 gambar (81 jpg, 15 jpeg, 4 png)
```

---

## 2. Arsitektur render (penting!)

```
timing.py  → grid beat 8th-note (G0=2.23s, P=0.2716s)
warpmap.py → memetakan waktu animasi (orig) ↔ waktu video
```

**Jebakan utama yang sudah dua kali menyebabkan bug:**

`warpmap` memampatkan video **11.5–17.4s menjadi ~0.14s waktu animasi**.
Segala animasi yang memakai `t` (waktu animasi) akan **membeku** di rentang itu.

Aturan:
- Untuk adegan X (11.5–21s) dan shot layar (7–9s), **wajib pakai `tv`** (waktu video).
- `_CUR_TV` di-set di `_render_single()` dan dibaca `white_scene()`.

---

## 3. Keputusan desain yang sudah final (jangan diubah tanpa alasan)

| Aspek | Nilai |
|---|---|
| Durasi | 28.5s (maks 30s) |
| FPS | 60 native, 1710 frame |
| Hook | "100% AURA. NO FAKE SMILE." + "FROM BEGINNER TO ENGINEER 😜" |
| Identitas | SOFTWARE ENGINEER · INFORMATIC ENGINEER · VIBE CODE ENG // GEN AI |
| Tagline | "Idea. Execute. Results, Special To You." |
| Kontak | Central Java, Indonesia 🇮🇩 · @armusfanz (TikTok) · Search: aryamusthofa · Follow |
| Wall | 100 foto grid 10×10, iris reveal 16.32s |
| Layar | `assets/Frame7-11ReferenceBackground.jpg` 7.2–8.9s |
| Transisi | punch (hook→editor), wipe (editor→identity), glitch (drop), iris (X→wall), slideUp/kenburns (outro) |

**Jangan:** tambah label STREAMER, ganti maskot, atau pakai `WEB DEV` sebagai label identitas.

---

## 4. Hasil audit terakhir (angka acuan)

| Metrik | 16:9 | 9:16 |
|---|---|---|
| Resolusi | 1280×720 | 1080×1920 |
| Frame / durasi | 1710 / 28.5s | 1710 / 28.5s |
| Loudness | −14.09 LUFS | (ukur ulang) |
| True peak | −1.01 dBTP | (ukur ulang) |
| Overexposed | 0 | 0 |
| Black bar | tidak ada | tidak ada |
| A/V sync drop | 27 ms | 27 ms |

**Dinamika per bagian (16:9, sampling 0.25s):**

| Rentang | avg diff |
|---|---|
| 0–2.6 hook | 22.25 |
| 2.6–9.3 editor | 23.81 |
| 9.3–11.5 identity | 25.07 |
| 11.5–16.5 X | 11.69 (dulu 1.45) |
| 16.5–21 wall | 27.12 |
| 21–28.5 outro | 7.97 (dulu 4.53) |

Zona statis ≥1s: **tidak ada** (setelah optimasi).

---

## 5. Bug yang sudah diperbaiki (jangan diulang)

1. **Letterbox 9:16** → diganti compositor portrait native.
2. **X membeku** → motion dipindah ke `tv`.
3. **Layar muncul di 6.3–7.6s** (harusnya 7–9s) → `sc_a` pakai `tv`.
4. **HUD menimpa UI** → dihapus.
5. **Glitch hook dobel** → kondisi `t > 1.85` dibuang.
6. **Kata terpotong (RMUZZ)** → kamera & font disesuaikan.
7. **Label kartu tertutup** → band di dalam foto.
8. **Cutout tepi putih** → `_clean_cutout()`.
9. **Outro statis** → Ken Burns + sweep + CTA pulse + sway.
10. **Portrait outro statis** → `_kenburns()` + `_sweep()` di `make_portrait.py`.

---

## 6. Cara render

```bash
# semua (16:9 lalu 9:16)
bash ~/render_final.sh
# atau manual
cd <project>/armuzz_intro_v9
bash render_all_v9.sh

# hanya 9:16 (dari master 16:9 yang sudah ada)
python3 make_portrait.py ../v9FixedFinal.mp4 ../v9FixedFinal_9x16.mp4

# still untuk cek cepat
python3 armuzz_intro_v9.py still 7.6 13.5 26.6
python3 make_portrait.py ../v9FixedFinal.mp4 --still 26.6 out.png
```

Estimasi: 16:9 ≈ 18–20 menit, 9:16 ≈ 9–10 menit (HP ini).

---

## 7. Cara verifikasi (wajib sebelum bilang "selesai")

```python
# diff antar frame (target: tidak ada < 2.0 selama > 1s)
ffmpeg -ss T -i file.mp4 -frames:v 1 -vf scale=320:180 ...
# loudness
ffmpeg -i file.mp4 -af loudnorm=I=-14:TP=-1.5:print_format=json -f null -
# black bar: cek luminance tepi (harus > 10)
# sync: onset audio vs puncak diff visual (target < 40ms)
```

---

## 8. Yang belum dikerjakan (kandidat v10)

| # | Ide | Butuh render? | Catatan |
|---|---|---|---|
| 1 | Blur/gelapkan pantulan wajah di layar VS Code | ya | area kanan layar 7–9s |
| 2 | Kaki cutout pakai sandal → crop/bayangan | ya | aset asli |
| 3 | Maskot "melayang" 3–8s → bayangan lebih tegas | ya | konsep 3D |
| 4 | Caption burn-in (bukan SRT eksternal) | ya | untuk autoplay tanpa suara |
| 5 | Hook 9:16: tambah pattern interrupt di 1.5s | ya | retensi |
| 6 | Loop seamless (frame terakhir = frame awal) | ya | untuk replay TikTok |
| 7 | Versi 4:5 (feed IG) | tidak | ffmpeg saja |
| 8 | Voice-over | ya | belum ada |
| 9 | Thumbnail A/B final | tidak | kandidat sudah ada |
| 10 | 4K export | tidak disarankan | source 720p |

---

## 9. Aturan kerja (dari user)

- **Jangan mulai dari nol.** Lanjutkan v9.
- **Jangan render tanpa konfirmasi** (kecuali disuruh).
- **Bukti angka, bukan klaim.** Selalu ukur sebelum menyatakan selesai.
- **Subagent hanya provider free** (nvidia-free / xkiro / opencode-free). Kalau kena limit → fallback.
- **Laporan wajib .MD.**
- Bahasa komunikasi: Indonesia santai, tanpa basa-basi.

---

## 10. Prompt siap pakai untuk chat baru

```
Lanjutkan project Armuzz Intro di
/storage/emulated/0/Documents/ProjectUniv/Armuzz_Handoff_Package_2026-11-14

Baca dulu: armuzz_intro_v9/AUDIT_DEEP_V10.md, STATUS_V10.md, dan HANDOFF_V10.md.

Aturan:
- jangan render tanpa konfirmasi
- selalu verifikasi dengan angka (diff frame, loudness, kecerahan tepi)
- subagent hanya provider free
- laporan .MD

Tugas pertama: <isi di sini>
```
