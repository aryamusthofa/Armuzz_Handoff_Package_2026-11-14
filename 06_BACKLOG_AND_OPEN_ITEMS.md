# 06 — BACKLOG & OPEN ITEMS

Daftar berikut memisahkan pekerjaan yang sudah jelas diminta dari ide yang masih perlu arahan.

## Prioritas 1 — Revisi yang sudah diminta

1. Hapus label `STREAMER` dari seluruh bagian video, dashboard preset, copy, atau asset teks yang terkait, jika memang masih muncul.
2. Tinjau pengganti `WEB DEV`; jangan memilih istilah baru secara sepihak. Tunggu arahan kategori lebih luas dari pengguna.
3. Tinjau CTA outro. Jangan gunakan lagi `Lagi bangun apa? Cerita di komentar.` kecuali pengguna secara eksplisit membatalkan revisi.
4. Desain ulang interaksi visual agar lebih hidup namun tetap mudah dibaca dan tidak penuh efek.
5. Sesudah arahan berikutnya masuk, susun daftar scene dan timestamps yang terdampak sebelum mengubah kode.

## Prioritas 2 — Pemeriksaan kreatif/visual

- Tonton output v2.2 dan catat timestamp yang terasa kurang menarik.
- Inspeksi opening, masuknya maskot, editor fly-through, timeline sweep, pre-drop, hero reveal, reveal settle, dan outro.
- Bandingkan output horizontal dan portrait; portrait saat ini merupakan framed export dari horizontal.
- Pastikan teks tetap terbaca di layar HP dan safe area platform.
- Periksa apakah level audio pada segmen 9–12 detik perlu penanganan kreatif, tanpa merusak karakter lagu atau mengarang ulang musik.
- Pastikan tidak ada scene yang membuat identitas salah dipahami.

## Prioritas 3 — QA dan engineering

- Setelah source ZIP diberikan, verifikasi branch/commit dan `git status`.
- Jalankan test suite sebelum perubahan sebagai baseline.
- Buat test yang sesuai untuk copy/CTA jika copy disimpan sebagai config.
- Jalankan lint/syntax/test setelah perubahan.
- Render ulang output yang terdampak.
- Jalankan validator pada semua hasil.
- Lakukan visual QA pada file video/frames, bukan hanya mengandalkan validator teknis.
- Uji dashboard pada viewport mobile dan desktop bila dashboard ikut diubah.
- Pastikan URL upload baru aktif sebelum dibagikan.

## Prioritas 4 — Kemungkinan pengembangan engine (belum menjadi komitmen)

Fitur yang pernah diidentifikasi sebagai kemungkinan tahap mendatang, bukan pekerjaan yang sudah selesai:
- Script writer berbasis LLM.
- Storyboard/shot-by-shot prompt generation.
- Voiceover.
- Asset management.
- Caption sync.
- TTS lokal atau integrasi API.
- Komposisi portrait native yang berbeda.

Jangan menganggap fitur tersebut sudah tersedia. Dashboard Hook Lab yang tercatat di versi awal menggunakan 4 opsi template dan bukan live LLM.

## Hal yang masih perlu diputuskan oleh pengguna

- Kategori identitas apa yang lebih luas dan akurat daripada WEB DEV?
- Selain STREAMER, apakah label kategori ketiga akan dipakai atau dihilangkan?
- CTA final seperti apa yang terasa alami bagi penonton baru?
- Bagaimana level interaktivitas yang diinginkan: tipografi, objek, transisi, UI-like motion, atau keseluruhan storytelling?
- Apakah durasi tetap 27 detik atau diperpanjang/dipendekkan setelah revisi isi?
- ZIP tambahan mana yang ingin dijadikan referensi? Unggah agar bisa diperiksa.

## Larangan asumsi

- Jangan menganggap pengguna streamer.
- Jangan menganggap `WEB DEV` sebagai label final.
- Jangan anggap CTA `Ikuti perjalanan Armuzz.` sudah disetujui.
- Jangan menjanjikan engagement tinggi atau viral sebagai hasil pasti.
- Jangan mengubah nama atau identitas personal yang sudah diberikan.
- Jangan mulai ulang proyek dari nol.
