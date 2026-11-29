#!/bin/sh
cd /home/claude/v10
U=/mnt/user-data/uploads
python3 make_v10.py $U/v9FixedFinal.mp4 Armuzz_Intro_v10_16x9.mp4 16x9 facemask.npz $U/v9FixedFinal.mp4 > log_16x9.txt 2>&1
python3 make_v10.py $U/v9FixedFinal_9x16.mp4 Armuzz_Intro_v10_9x16.mp4 9x16 facemask.npz $U/v9FixedFinal.mp4 > log_9x16.txt 2>&1
python3 make_v10.py $U/v9FixedFinal_1x1.mp4 Armuzz_Intro_v10_1x1.mp4 1x1 facemask.npz $U/v9FixedFinal.mp4 > log_1x1.txt 2>&1
sh make_4x5.sh Armuzz_Intro_v10_16x9.mp4 Armuzz_Intro_v10_4x5.mp4
echo ALLDONE > done.txt
