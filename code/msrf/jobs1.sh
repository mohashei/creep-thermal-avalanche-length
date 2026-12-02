#!/bin/sh
# random field, c=1.6, grid 0.05, hats 1 2 4 in windows of 5, resolution 1: the friction sum against the well strength
timeout 240 ./msrf 32 1.6 0.05     0.05 1.0 212 1000000 s16_m0.05.out     5 4 400000 1 2 4 2>>log1.txt
timeout 360 ./msrf 32 1.6 0.0125   0.05 1.0 212 1000000 s16_m0.0125.out   5 4 400000 1 2 4 2>>log1.txt
timeout 600 ./msrf 64 1.6 0.003125 0.05 1.0 212 1000000 s16_m0.003125.out 5 4 400000 1 2 4 2>>log1.txt
touch done1.flag
