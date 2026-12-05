# Armuzz Intro (video motion dari kode)

Python murni: Pillow (gambar per frame) + numpy/scipy (partikel, kamera 3D, audio) + FFmpeg (encode).

## Kebutuhan
pip install pillow numpy scipy rembg onnxruntime   (rembg hanya untuk potong foto)
FFmpeg terpasang. Font Inter (set INTER_DIR kalau lokasinya beda) dan FreeSerif/DejaVu Serif.

## Alur
1. python3 make_cutout.py fotomu.jpg   -> cutout_raw.png   (sudah disertakan)
2. python3 make_mascot.py              -> mascot_arya.png  (sudah disertakan)
3. sh render_all.sh [musik.mp3]        -> armuzz_intro.mp4
Tes cepat satu frame: python3 armuzz_intro.py still 5.0 16.8  (hasil di folder stills/)

## Peta kode (armuzz_intro.py)
- build_static()      UI editor 2560x1440 digambar sekali (menu, toolbar, panel, timeline)
- Cam + warp_sheet()  kamera 3D: proyeksi 4 sudut lembar UI, lalu transform perspektif PIL
- KT / KV / CF        keyframe kamera (posisi, zoom, yaw, pitch, roll) dihaluskan PchipInterpolator
- HOPS / mascot_state()  jalur lompat maskot + squash & stretch (billboard di layar)
- scene_frame()       isi viewer: kanvas putih -> glow -> gelap -> partikel X -> teks penutup
- particles_layer()   16.000 partikel membentuk huruf X lalu bubar
- typed_text()        teks muncul per huruf dengan blur-in
- post()              bloom, vignette, grain

## armuzz_audio.py
Semua suara disintesis (whoosh, pop, klik, bel, dentuman, riser, drum, pad). Bagian musik latar bisa
diganti file sendiri: python3 armuzz_audio.py out.wav musik.mp3

## Catatan glitch detik 10-15 (SUDAH DIPERBAIKI di v4)
Penyebab: make_cam() dulu mengecilkan sudut kamera dengan faktor 0.9 berulang saat sudut lembar UI lewat di belakang kamera,
sehingga sudut berubah dalam langkah diskret dan layar loncat antar-frame. Sekarang faktor k dicari lewat bisection,
jadi berubah kontinu terhadap waktu.

## v5: musik, beat, hook
- timing.py: lagu X-COOL = 103.4 BPM (beat 0.58 dtk); lagu dimulai di 35.99 dtk agar drop lagu (51.19) = reveal video (15.19).
- Maskot mendarat tepat di beat (LAND/TAKE). Hook "WHO IS ARMUZZ?" 0-2.5 dtk, CTA di akhir.
- armuzz_audio.py: SFX natural (klik/ketik, whoosh, pop, dentuman) + reverb + jeda sebelum drop. Pakai: sh render_all.sh /path/X-COOL.mp3

## v6: lagu AUD-20261112-WA0942 (dari detik 0)
- warpmap.py: peta waktu animasi -> video, dikunci ke grid lagu (8th-note 0.2716 dtk, hit pertama 2.23, drop 11.464). Durasi video 24 dtk.
- Kartu foto menghantam di hit lagu (CARD_T). Foto lain: ganti isi _build_cards() / tambah cutout.
- Audio: python3 armuzz_audio_v3.py out.wav lagu.mp3 ; lalu mux dengan ffmpeg (lihat render_all.sh).
