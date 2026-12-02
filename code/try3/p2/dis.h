// disorder shared by cusp.c and lang.c: equal parabolic wells, spacing uniform in [DLO,DHI], deterministic in (site, well)
#include <stdint.h>
#ifndef DLO
#define DLO 0.8
#define DHI 1.2
#endif
static inline double u01(uint64_t seed, uint64_t i, uint64_t n){
  uint64_t z = seed*0xD6E8FEB86659FD93ULL + (i+1)*0x9E3779B97F4A7C15ULL + (n+0x100000)*0xC2B2AE3D27D4EB4FULL;
  z ^= z>>30; z *= 0xBF58476D1CE4E5B9ULL; z ^= z>>27; z *= 0x94D049BB133111EBULL; z ^= z>>31;
  return ((z>>11)+0.5)/9007199254740992.0; }
static inline double spacing(uint64_t seed, int i, int64_t n){ return DLO + (DHI-DLO)*u01(seed, i, (uint64_t)(n+0x40000)); }
static inline double offset0(uint64_t seed, int i){ return u01(seed^0xABCDEF, i, 7); }
