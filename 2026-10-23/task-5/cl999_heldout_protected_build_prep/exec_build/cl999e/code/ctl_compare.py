"""CL999E step 3 on 243: the copy run in dev mode against the dev census outputs of 12-05.
usage: python -I -B ctl_compare.py CONTROL_RUN DEV_RUN
For SAFE_HIT_KEYS.json and SAFE_WINDOW_AND_DAY_STATES.json.gz: bytes of the control equal bytes of the dev run, and the
dev run's file still has its bound digest (2ddc69f5..., fbac1787...). Self-test: the control bytes with one byte
changed must compare unequal. Prints digests and verdicts only. Exit 0 on PASS, 1 otherwise.
"""
import hashlib, sys
from pathlib import Path

ctl, dev = Path(sys.argv[1]), Path(sys.argv[2])
BOUND = {"SAFE_HIT_KEYS.json": "2ddc69f5963d7e6cf9aecf7245b39e1218326d06f32bd0e29c48ad3d6371f652",
         "SAFE_WINDOW_AND_DAY_STATES.json.gz": "fbac1787a3d0266a92e20fa5a348668a1d2d275ed12ee6ea98efcf0681414578"}
ok = True
for name, want in BOUND.items():
    a, b = (ctl / name).read_bytes(), (dev / name).read_bytes()
    same = a == b
    bound = hashlib.sha256(b).hexdigest() == want
    flipped = bytes([a[0] ^ 1]) + a[1:]
    selftest = flipped != b
    print("%s: control sha256 %s; bytes equal to dev run: %s; dev file digest equals bound: %s; self-test (one byte changed "
          "compares unequal): %s" % (name, hashlib.sha256(a).hexdigest(), "yes" if same else "no", "yes" if bound else "no",
                                     "yes" if selftest else "no"))
    ok &= same and bound and selftest
print("POSITIVE CONTROL VERDICT: %s" % ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
