#!/bin/sh
timeout 300 ./msrf 32 1.6 0.025    0.05 1.0 212 1000000 s16_m0.025.out    5 4 400000 1 2 4 2>>log2.txt
timeout 480 ./msrf 64 1.6 0.00625  0.05 1.0 212 1000000 s16_m0.00625.out  5 4 400000 1 2 4 2>>log2.txt
timeout 240 ./msrf 32 1.6 0.0125   0.05 1.0 212 1000000 w6_m0.0125.out    6 4 400000 1 2 4 2>>log2.txt
touch done2.flag
