#!/bin/sh
# same disorder, five resolutions: is the difference of forces the integral of the friction sum?  ring 16, window 4, c=0.2, m2=0.02
for G in 0.8 1.2 0.9 1.1; do ./droplet3 16 0.2 0.02 0.2 $G 61 15000 A_br_G$G.out 4 2>>logA.txt; done
for G in 1.0 0.8 1.2 0.9 1.1; do ./droplet3rf 16 0.2 0.02 0.2 $G 61 15000 A_rf_G$G.out 4 2>>logA.txt; done
touch doneA.flag
