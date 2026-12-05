# Armuzz Web Studio Promo (Remotion)

1080x1920 · 30 fps · 960 frames = 32 detik · loop mulus ke frame 0

## Pakai di project Remotion yang sudah ada
1. Salin folder `src/` ini ke project (ganti/hapus file promo lama).
2. Di `Root.tsx` project-mu, daftarkan komposisi:
   `<Composition id="ArmuzzWebPromo" component={ArmuzzWebPromo} durationInFrames={960} fps={30} width={1080} height={1920} />`
3. Taruh `music.mp3` dan `pop.mp3` di folder `public/` (atau set `AUDIO_FILE` / `SFX_FILE` ke `null` di `src/config.ts`).
4. Preview: `npx remotion studio` · Render: `npx remotion render ArmuzzWebPromo out/armuzz-web.mp4`

## Yang paling sering diedit (semua di src/config.ts)
- `IDENTITY`  : nama, panggilan, jurusan, asal, PKL, hobi, motto
- `BRAND`     : nama studio + URL demo
- `TL`        : durasi tiap scene (total harus tetap 960 frame, atau ubah DURATION)
- `POP_FRAMES`: frame bunyi efek "pop"
