#!/bin/sh
while [ ! -f ../p1/done_p1.flag ]; do sleep 5; done
./kmc_xi4 512 0.00125 2 0.0055 2.68414e-09 600 13 1 > y_L40_T0.0055_s13.out
./kmc_xi4 512 0.00125 2 0.005 6.86642e-10 600 12 1 > y_L40_T0.005_s12.out
./kmc_xi4 512 0.00125 2 0.005 6.86642e-10 600 13 1 > y_L40_T0.005_s13.out
touch done_p2B.flag
