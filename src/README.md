# Armuzz Web Studio Promo (Remotion)

1080x1920 · 30 fps · 960 frames = 32 detik · loop mulus ke frame 0

## Status folder

`src/` adalah potongan komponen dari project Remotion. Beberapa file pendukung masih disimpan dengan awalan `.trashed-1797649601-`:

- `config.ts` — konfigurasi utama (identity, brand, timeline, audio)
- `index.ts`, `utils.ts`, `themes.ts` — helper project

Pulihkan dulu sebelum dipakai:

```bash
cd src
for f in .trashed-1797649601-*; do
  mv "$f" "${f#.trashed-1797649601-}"
done
```

## Pakai di project Remotion yang sudah ada

1. Salin isi `src/` (setelah restore) ke project Remotion.
2. Pastikan project punya dependency `remotion`, `react`, dan `react-dom`.
3. `Root.tsx` mendaftarkan komposisi `ArmuzzWebPromo` (1080x1920, 30 fps, 960 frame).
4. Taruh `music.mp3` dan `pop.mp3` di folder `public/`, atau set `AUDIO_FILE` / `SFX_FILE` ke `null` di `config.ts`.
5. Preview: `npx remotion studio` · Render: `npx remotion render ArmuzzWebPromo out/armuzz-web.mp4`

## Yang paling sering diedit (di config.ts)

- `IDENTITY` — nama, panggilan, jurusan, asal, PKL, hobi, motto
- `BRAND` — nama studio + URL demo
- `TL` — durasi tiap scene (total harus tetap 960 frame, atau ubah `DURATION`)
- `POP_FRAMES` — frame bunyi efek "pop"
- `AUDIO_FILE` / `SFX_FILE` — file audio di folder `public/`
