#!/bin/sh
# the same five-resolution check at a weaker well (random field), fewer events
while [ ! -f doneA.flag ]; do sleep 5; done
for G in 1.0 0.8 1.2 0.9 1.1; do timeout 240 ./droplet3rf 16 0.2 0.005 0.2 $G 61 12000 C_rf_m005_G$G.out 4 2>>logC.txt; done
touch doneC.flag
