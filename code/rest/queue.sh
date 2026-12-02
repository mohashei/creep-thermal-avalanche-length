#!/bin/bash
cd /home/claude/work/rest
export LMAX=1200
BRUTE=6 nice ./restlemma 3 0.2 0.1 0.2 1.0 0 101 600 3000 100 0.1 200 > R1.out 2>&1
nice ./restlemma 4 1.0 0.1 0.2 1.0 0 102 150 3000 100 0.1 200 > R2.out 2>&1
BRUTE=6 nice ./restlemma 3 0.2 0.2 0.2 1.0 1 103 600 3000 100 0.1 200 > R3.out 2>&1
KEEP=1 nice ./restlemma 6 0.5 0.1 0.2 1.0 0 104 60 1000 100 0.1 200 > R4.out 2>&1
FIRST=1 OBS=B1.obs nice ./restlemma 3 0.2 0.1 0.2 1.0 0 201 6000 4000 100 0.1 300 > B1.out 2>&1
FIRST=1 OBS=B3.obs nice ./restlemma 3 0.2 0.2 0.2 1.0 1 203 6000 4000 100 0.1 300 > B3.out 2>&1
touch queue.done
