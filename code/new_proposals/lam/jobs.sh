#!/bin/bash
# two-width clock runs; skips outputs that exist.  usage: jobs.sh tag N m2 sig W
run(){ for L in 1 10 50 150; do [ -s r_$1_s$6_l$L.cl ] || ./cusp_l$L 1 $2 $3 0.5 $4 $5 $6 11 12 r_$1_s$6_l$L; done
  [ -s z_$1_s$6.sum ] || { ./cusp_orig 0 $2 $3 0.5 $4 $5 $6 11 12 /tmp/z_$1_s$6 && cp /tmp/z_$1_s$6.sum z_$1_s$6.sum; rm -f /tmp/z_$1_s$6.av /tmp/z_$1_s$6.tr; } }
for s in 1 2 3; do run $1 $2 $3 $4 $5 $s; done
