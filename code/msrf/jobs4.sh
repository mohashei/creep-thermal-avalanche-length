#!/bin/sh
# second disorder seed at two wells
timeout 300 ./msrf 32 1.6 0.0125  0.05 1.0 213 1000000 u16_m0.0125.out  5 4 400000 1 2 4 2>>log4.txt
timeout 300 ./msrf 64 1.6 0.00625 0.05 1.0 213 1000000 u16_m0.00625.out 5 4 400000 1 2 4 2>>log4.txt
touch done4.flag
