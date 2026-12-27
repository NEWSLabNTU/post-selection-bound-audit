"""The two folder lists of nas_copy.py.   usage: python -I -B make_lists.py OUT_DIR      NAS_LIST_S06.json: 8 zero segments, order ledger, twin; NAS_LIST_S08.json: the rows of 08 that 241 may get (those it did not get are not there)"""
import json
import sys
from pathlib import Path

R, N = "/home/thsxw/mtr_formal_241/cl1138_gpu1", "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205"
SEG = ["seg_%04d_%04d" % (lo, min(lo + 750, 5858)) for lo in range(0, 5858, 750)]
s06 = [["%s/out/s06_zero/zero/%s" % (R, g), "%s/s06_noise_zero_20261214/zero/%s" % (N, g)] for g in SEG] + [["%s/out/s06_%s/ledger" % (R, k), "%s/s06_%s_20261214/ledger" % (N, k)] for k in ("order", "ordercert")]
s08 = [["%s/s08/out/s08_zero/zero/%s" % (R, g), "%s/s08_noise_zero_20261214/zero/%s" % (N, g)] for g in SEG]
for n, x in (("S06", s06), ("S08", s08)):
    (Path(sys.argv[1]) / ("NAS_LIST_%s.json" % n)).write_bytes((json.dumps(x, indent=1) + "\n").encode())
    print("LIST", n, len(x))
