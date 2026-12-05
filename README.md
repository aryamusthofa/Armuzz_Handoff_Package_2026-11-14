# Armuzz Intro — Handoff Package

**Armuzz Creator Engine** · paket kontinuitas proyek video intro Armuzz dari v2.2 sampai v11.

Repo ini menyimpan dokumentasi, source renderer, audio engine, aset, dan hasil render supaya pekerjaan bisa dilanjutkan tanpa mulai dari nol.

<p align="center">
  <a href="DONATE.md">
    <img src="assets/qris.png" alt="Dukung Armuzz lewat QRIS" width="170">
  </a>
  <br>
  <sub><strong>Suka proyek ini?</strong> Dukung lewat QRIS — opsional dan seikhlasnya. <a href="DONATE.md">Lihat halaman donasi →</a></sub>
</p>

## Sorotan

- **v11 final** — 30 detik, 60 fps, tersedia dalam 16:9, 9:16, 1:1, dan 4:5.
- **Renderer Python** — `v11/armuzz_intro_v9.py` + `v11/armuzz_audio_v9.py`, lengkap dengan timing, warpmap, verifikasi, dan script render.
- **Remotion** — komponen promo web di `src/`, dengan panduan di [`src/README.md`](src/README.md).
- **Dokumentasi handoff** — konteks, changelog, backlog, dan prompt lanjutan di root repo.

## Review cepat

- Output final: [`v11/Armuzz_Intro_v11_16x9.mp4`](v11/Armuzz_Intro_v11_16x9.mp4)
- Renderer utama: [`v11/armuzz_intro_v9.py`](v11/armuzz_intro_v9.py)
- Audio engine: [`v11/armuzz_audio_v9.py`](v11/armuzz_audio_v9.py)
- Status teknis terbaru: [`SESI_COMPACT_2026-12-03.md`](SESI_COMPACT_2026-12-03.md)
- Riwayat versi: [`03_RELEASES_TESTS_AND_VALIDATION.md`](03_RELEASES_TESTS_AND_VALIDATION.md)

## Isi repo

| Folder | Isi |
| --- | --- |
| `v11/` | Renderer, audio, video final, laporan, dan checkpoint v11 |
| `v10new/` | Video final v10 dalam 4 rasio |
| `v10/` | Output dan laporan v10 dari repo awal |
| `armuzz_intro_v9/` | Renderer dan audio engine v9 |
| `exports/` | Hasil render tambahan |
| `assets/` | Musik, gambar referensi, dan QRIS |
| `src/` | Komponen Remotion untuk promo web |
| `docs/` | Dokumen v10 (handoff, audit, SRT) |
| `v9_reports/` | Audit, arsitektur, dan QA v9 |

> Foto referensi pribadi (`references/`) dan arsip lengkap tidak disertakan di repo publik ini.

## Mulai dari sini

1. **[README_START_HERE.md](README_START_HERE.md)** — ringkasan paket dan urutan baca.
2. **[00_MASTER_HANDOFF.md](00_MASTER_HANDOFF.md)** — konteks utama proyek.
3. **[SESI_COMPACT_2026-12-03.md](SESI_COMPACT_2026-12-03.md)** — status terbaru perbaikan v11.
4. **[07_NEW_CHAT_CONTINUATION_PROMPT.md](07_NEW_CHAT_CONTINUATION_PROMPT.md)** — prompt untuk melanjutkan di chat baru.

Detail implementasi ada di [`02_TECHNICAL_IMPLEMENTATION.md`](02_TECHNICAL_IMPLEMENTATION.md); backlog ada di [`06_BACKLOG_AND_OPEN_ITEMS.md`](06_BACKLOG_AND_OPEN_ITEMS.md).

## Menjalankan renderer

Prasyarat: Python 3 dan `ffmpeg` (plus Pillow/NumPy sesuai skrip).

```bash
cd v11
bash run_v11.sh          # master 16:9 + portrait 9:16
bash make_formats_v11.sh # turunan 1:1 dan 4:5
```

> `run_v11.sh` memakai path musik dan SFX lokal. Sesuaikan variabel `MUSIC` dan `SFX_DIR` di bagian atas skrip sebelum menjalankan.

Verifikasi output:

```bash
python3 verify_v11.py Armuzz_Intro_v11_16x9.mp4
```

## Web Studio Promo (Remotion)

Komponen promo web ada di `src/`. Beberapa file pendukung masih disimpan sebagai `.trashed-*`; langkah restore dan cara memakainya ada di [`src/README.md`](src/README.md).

```bash
# jalankan di dalam project Remotion yang sudah ada
npx remotion studio
npx remotion render ArmuzzWebPromo out/armuzz-web.mp4
```

## Dukung proyek

Kalau repo ini membantu, kamu bisa mendukung pengembangan berikutnya lewat QRIS. Dukungan **opsional dan seikhlasnya**.

<p align="center">
  <img src="assets/qris.png" alt="QRIS — Arya Musthofa Gamers Dev" width="220">
</p>

Detail dan informasi merchant: **[DONATE.md](DONATE.md)**.

## Catatan

- Aset foto pribadi (`references/`) dan arsip lengkap tidak dipublikasikan.
- Musik `X-COOL_Super_Slowed_User_Provided.mp3` disediakan pengguna; hak tetap milik pemiliknya.
- Status terakhir: v11 selesai; pekerjaan lanjutan ada di [`06_BACKLOG_AND_OPEN_ITEMS.md`](06_BACKLOG_AND_OPEN_ITEMS.md).
