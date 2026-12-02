#!/bin/sh
# run_all.sh -- all enumerations and checks quoted in step5_weak_form_attempt.md.  About one minute in total.
cd /home/claude/work/lemma5
python3 -I cusp_exact.py brute 100            > brute.out
python3 -I claimF.py 400                      > claimF.out
python3 -I gridF.py 3000                      > gridF.out
python3 -I drive.py 8 0.5  0.03 0.5 3.0 2 600 > drive_c0.5.out
python3 -I drive.py 8 0.15 0.03 0.5 3.0 3 600 > drive_c0.15.out
python3 -I drive.py 8 2.0  0.03 0.5 3.0 4 400 > drive_c2.out
python3 -I pushpull.py 150                    > pushpull.out
python3 -I sts_check.py 6 0.5 0.1 0.5 2.0 5 4000 > sts_check.out
