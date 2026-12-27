"""Derive the S2 attribution tool for the MIG: a run without any divergence is reported, not raised (amendment f675e90e section 2
item 2).  usage: python -B make_attr_mig.py SRC DST"""
import hashlib
import sys
b = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(b).hexdigest() == '94bdb6383833539597f6c8e651d845b7c09b2d5fe7af860e4439d5f4a7464faa'
old = b"    if not report['observed_difference']:\n        raise ValueError('S2 did not observe a divergence to attribute')\n    print(json.dumps(report, sort_keys=True), flush=True)\n"
assert b.count(old) == 1
n = b.replace(old, b"    print(json.dumps(report, sort_keys=True), flush=True)  # MIG: no divergence is recorded, not a failure\n")
open(sys.argv[2], 'wb').write(n)
print(hashlib.sha256(n).hexdigest())
