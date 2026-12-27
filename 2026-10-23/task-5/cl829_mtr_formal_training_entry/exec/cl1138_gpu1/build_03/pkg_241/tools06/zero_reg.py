"""CL1017-35: the zero-amplitude check on the 32 windows, unchanged program of the seed (zero_n2_s0X.main), with the N2
construction replaced by the registered arithmetic of noise_reg.py. Environment CURVE_SEED names the seed.
Usage: runtime/bin/python -Bu tools/zero_reg.py MODE RUNTIME PICKS_JSON OUT_DIR [LIMIT]     (as zero_n2_s0X.py)
Prints the seed program's ZERO_N2_* lines and ZERO_REG_CODE with the digests and the number of calls of the new construction.
"""
import json
import sys

argv, sys.argv = sys.argv, sys.argv[:1]
import noise_reg as r
sys.argv = argv
b, z = r.b, r.z
try:
    z.main()
except b.Refused as exc:
    print("ZERO_N2_REFUSED", str(exc), flush=True)
    sys.exit(3)
assert b.n2_perturb is r.n2_perturb and r.CALLS["n2_perturb"] > 0
print("ZERO_REG_CODE", json.dumps({"calls_of_registered_n2_perturb": r.CALLS["n2_perturb"], "seed": b.SEED,
                                    "noise_reg.py": b.sha256_file(r.__file__), "noise_curve.py": b.sha256_file(r.c.__file__)}), flush=True)
