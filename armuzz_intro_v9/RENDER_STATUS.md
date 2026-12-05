# RENDER LOG — v9FixedFinal

**Mulai:** 28 Nov 2026, 18:52 WIB
**Perintah:** `bash ~/render_final.sh` (nohup + wake-lock)
**PID:** 24970
**Log:** `~/.preview-logs/render.log`

---

## Perubahan yang masuk ke render ini

| # | Perbaikan | Detail |
|---|---|---|
| 1 | **Stuck 12.0–16.5s** | particle drift orbital, beat-pulse 8th-note, push-in kamera 1.00→1.09, scan sweep |
| 2 | **Stuck 23.25–27.75s** | CTA pulse ±3.5%, cutout breath 0.018 + sway 6px, light sweep outro |
| 3 | **Layar monitor 7.0–9.3s** | pakai `assets/Frame7-11ReferenceBackground.jpg` (VS Code, `flutter run`), slow zoom + brightness 1.16 |
| 4 | **Kamera diperlambat** | yaw max 57→18°/s, pitch 58→34°/s, roll 16→5°/s, pan 691→<400 px/s |
| 5 | **Foto di awal–tengah** | haze wall 18% (hook), 12% (identity), 6 thumb pinned (editor) |
| 6 | **Transisi bervariasi** | iris reveal X→Wall, glitch-cut di drop, punch hook→editor |
| 7 | Wall 100 foto | mulai 16.32s, iris 0.80s |
| 8 | Canvas tidak kosong | grid + label `COMP 01 · 1280×720 · 60 FPS` |

---

## Tahapan

- [x] [1/4] Audio — RMS `0.166–0.228`, peak `0.89`
- [ ] [2/4] Video 16:9 (1710 frame, 60fps)
- [ ] [3/4] Mux → `v9FixedFinal.mp4`
- [ ] [4/4] Portrait → `v9FixedFinal_9x16.mp4`

---

## Cara pantau

```bash
tail -f ~/.preview-logs/render.log
```

Kalau Termux putus, proses tetap jalan karena `nohup` + `setsid`.
Kalau benar-benar mati: `bash ~/render_final.sh` (akan menolak kalau masih ada render lain).

---

## Setelah selesai — checklist QA

1. `ffprobe` resolusi/durasi/fps kedua file
2. Cek stuck ulang (diff antar frame 0.75s) — target tidak ada < 2.0
3. Cek 9:16 tidak ada black bar
4. Cek 100 foto masih utuh di wall
5. Cek outro kontak terbaca
6. Cek audio sync di detik 11.46 (drop)

---

## Preview (tetap hidup)

- `http://127.0.0.1:5173` — TSX build (player + sparkline + beat grid + Transition Lab)
- `http://127.0.0.1:8765` — storyboard HTML
- Restart: `bash ~/start_preview.sh`
