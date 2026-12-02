#!/bin/sh
timeout 600 ./msrf 128 1.6 0.0015625 0.05 1.0 212 1000000 s16_m0.0015625.out 5 4 400000 1 2 4 2>>log3.txt
touch done3.flag
