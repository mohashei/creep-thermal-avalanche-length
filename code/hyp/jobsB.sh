#!/bin/sh
# resolution 1, ring 32, window 5: the friction sum against the well strength
for m in 0.08 0.04 0.01 0.005 0.0025; do timeout 300 ./droplet3rf 32 0.2 $m 0.2 1.0 61 60000 B_rf_m$m.out 5 2>>logB.txt; done
for m in 0.08 0.04 0.01; do timeout 300 ./droplet3 32 0.2 $m 0.2 1.0 61 60000 B_br_m$m.out 5 2>>logB.txt; done
touch doneB.flag
