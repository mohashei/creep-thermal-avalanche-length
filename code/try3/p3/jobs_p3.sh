#!/bin/sh
# Langevin ring of 64 (and 256), m2=0.01, c=0.5: dependence of the displacement of the trace on the time step
for dt in 0.1 0.05 0.02 0.01; do for sn in 1 2; do ./lang 64 0.01 0.5 1e-3 1e-4 $dt 110 1 $sn L_T1e-3_v1e-4_dt${dt}_s$sn; done; done
for dt in 0.1 0.05 0.02; do ./lang 64 0.01 0.5 1e-3 1e-5 $dt 110 1 1 L_T1e-3_v1e-5_dt${dt}_s1; done
for dt in 0.005 0.002; do ./lang 64 0.01 0.5 1e-3 1e-4 $dt 110 1 1 L_T1e-3_v1e-4_dt${dt}_s1; done
./lang 64 0.01 0.5 1e-3 1e-5 0.01 110 1 1 L_T1e-3_v1e-5_dt0.01_s1
touch done_p3.flag
