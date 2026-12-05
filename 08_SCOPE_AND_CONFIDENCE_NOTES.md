# 08 — SCOPE, SOURCES & CONFIDENCE NOTES

## 1. Batas cakupan

Paket ini mendokumentasikan proyek Armuzz Intro / Creator Engine berdasarkan konteks yang tersedia saat ini, khususnya catatan rinci pekerjaan sampai Creator Engine 0.3.0 dan arahan revisi terbaru pada 14 November 2026.

Paket ini bukan dump verbatim seluruh pesan dari seluruh percakapan yang pernah ada. Ia juga bukan rekaman lengkap setiap keputusan mikro yang mungkin pernah dibicarakan tetapi tidak lagi tampak dalam konteks. Dokumentasi berupaya mempertahankan detail spesifik yang tersedia, sambil menandai batas pengetahuan.

## 2. Tingkat kepastian

### Detail yang tercatat sebagai hasil implementasi atau tes

- Versi project 0.3.0 dan intro v2.2.
- Branch dan commit terakhir yang tercatat.
- File dan fungsi source yang diubah menurut catatan implementasi.
- Trim musik pada offset 39 detik.
- Estimasi BPM 103.36 dan cue marker.
- Render output horizontal dan portrait, spesifikasi teknis dan ukuran.
- Tahap render dan hasil validator.
- Hasil 9 JS tests dan 8 Python tests.
- Upload CDN dan status HTTP 200 yang pernah dicek di sesi terdahulu.

### Arahan pengguna yang masih berlaku

- Jangan mulai dari nol; lanjutkan dari v2.0.
- Hapus streamer karena belum menjadi streamer.
- Kategori web dev harus lebih luas.
- Tampilan lebih interaktif.
- CTA lama membingungkan penonton awam dan harus diganti.
- Pengguna akan memberi detail revisi secara bertahap.

### Usulan assistant, bukan persetujuan pengguna

- CTA `Ikuti perjalanan Armuzz.`
- Beberapa contoh ide interaktivitas yang ditulis sebagai kemungkinan.

### Belum diketahui atau belum terverifikasi di sesi handoff

- Isi ZIP tambahan yang disebut pengguna.
- Apakah link output/video/source masih aktif saat ini.
- Kondisi terkini repository atau sandbox lama.
- Apakah source code yang tersedia di tempat lain sudah berubah setelah commit `be9f64d`.
- Visual QA lengkap seluruh hasil video v2.2.
- Browser E2E untuk dashboard v0.3.0.
- Wording final pengganti WEB DEV dan CTA.
- Rincian interaktivitas visual yang akan disetujui.

## 3. Ketidaksesuaian/ambiguitas yang harus dijaga

- Konsep intro vertikal 37–42 detik pernah muncul pada arahan kreatif sebelumnya, sedangkan render v2.2 aktual adalah 27 detik. Ini dua informasi yang berbeda dan tidak boleh digabung menjadi satu angka.
- `Ikuti perjalanan Armuzz.` adalah usulan assistant, bukan keputusan user.
- Link source ZIP pernah dinyatakan berhasil diunggah dan diverifikasi, tetapi percobaan mengunduh ulang pada sesi pembuatan handoff gagal. Kejadian itu tidak membatalkan catatan unggahan lama, tetapi berarti file tidak bisa dimasukkan ke ZIP handoff ini.
- Contact sheet pernah diekspor tetapi tidak diperiksa visual oleh assistant. Jangan klaim visual QA selesai.
- Browser test UI yang tercatat sukses dilakukan pada Creator Engine 0.2.0. Jangan menyamakan dengan test terbaru 0.3.0.

## 4. Privasi

Dokumen ini memasukkan nama lengkap yang terlihat pada screenshot referensi karena merupakan bagian dari desain yang sedang didokumentasikan. Jangan menampilkan detail personal lain di luar kebutuhan proyek atau memublikasikan dokumen ini tanpa pertimbangan pengguna.

## 5. Protokol saat file ZIP tambahan diterima

1. Pastikan file benar-benar terlampir dan bisa dibaca.
2. Inventaris isi ZIP tanpa mengeksekusi file yang tidak dipercaya.
3. Baca README, changelog, manifest, dan dokumen relevan.
4. Identifikasi apakah ZIP adalah source project, arsip hasil render, dokumen referensi, atau file lain.
5. Bandingkan dengan handoff ini dan catat perbedaan; jangan diam-diam menimpa satu sumber dengan sumber lain.
6. Beri status yang jelas: cocok, berbeda, lebih baru, atau belum dapat dipastikan.
