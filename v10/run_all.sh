#!/bin/sh
# Render semua format v10; aman di-resume (lewati format yang log-nya sudah DONE)
cd /home/claude/v10; U=/mnt/user-data/uploads
run() { # fmt src out
  grep -q "^DONE" log_$1.txt 2>/dev/null && [ -s "$3" ] && return
  python3 make_v10.py "$2" "$3" "$1" facemask.npz $U/v9FixedFinal.mp4 > log_$1.txt 2>&1
}
run 16x9 $U/v9FixedFinal.mp4      Armuzz_Intro_v10_16x9.mp4
run 9x16 $U/v9FixedFinal_9x16.mp4 Armuzz_Intro_v10_9x16.mp4
run 1x1  $U/v9FixedFinal_1x1.mp4  Armuzz_Intro_v10_1x1.mp4
[ -s Armuzz_Intro_v10_4x5.mp4 ] || sh make_4x5.sh Armuzz_Intro_v10_16x9.mp4 Armuzz_Intro_v10_4x5.mp4
echo ALLDONE > done.txt
