#!/bin/sh
# same margin rate th*v = 9.901e-7 and same T, dt at three well curvatures and two ring sizes: is the level x_U the same?
while [ ! -f done_p3.flag ]; do sleep 5; done
../p1/cusp_orig 0 256 0.01 0.5 0 130 1 1 1 z256m10
../p1/cusp_orig 0 128 0.003 0.5 0 400 1 1 1 z128m3
../p1/cusp_orig 0 256 0.001 0.5 0 1200 1 1 1 z256m1
./lang 256 0.01 0.5 1e-3 1e-4 0.02 110 1 1 M_N256_m0.01
./lang 128 0.003 0.5 1e-3 3.3103e-4 0.02 365 1 1 M_N128_m0.003
./lang 256 0.001 0.5 1e-3 9.911e-4 0.02 1100 1 1 M_N256_m0.001
touch done_p3b.flag
