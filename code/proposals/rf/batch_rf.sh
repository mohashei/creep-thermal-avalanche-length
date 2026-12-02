#!/bin/bash
# random-field (independent force per grid cell, r.m.s. 1.58) version of code/droplet/batchA.sh and batchB.sh
run(){ timeout $8 ./droplet2rf $1 $2 $3 0.2 1.0 $4 $5 $6 $7 2>>log_rf.txt; }
run 1 0.2 0.02 11 30000 rf_N1.out 1 120
run 2 0.2 0.02 12 30000 rf_N2.out 2 120
run 3 0.2 0.02 13 30000 rf_N3.out 3 200
run 4 0.2 0.02 14 30000 rf_N4.out 4 300
run 6 0.2 0.02 15 16000 rf_N6.out 6 400
run 16 0.2 0.02 16 30000 rf_N16_W5.out 5 500
run 32 0.2 0.02 17 30000 rf_N32_W5.out 5 500
run 16 0.2 0.005 23 6000 rf_m005_N16_W5.out 5 400
run 4 0.4 0.02 21 30000 rf_c4_N4.out 4 300
run 16 0.4 0.02 22 20000 rf_c4_N16_W5.out 5 500
