"""Four made-up receipts in the byte form of cl1315_wf_first/receipts.py wire(): right, one window short, no counts, and the third number first."""
import json, sys
from pathlib import Path
w = lambda x: (json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()
here = Path(__file__).parent
base = dict(seed=20261006, prelog='ab' * 32, identity='cd' * 32, roster='ef' * 32, validity='12' * 32)
for name, c in (('right', (5867, 9, 5858)), ('short', (5867, 10, 5857)), ('none', None), ('turned', (5858, 9, 5867))):
    (here / (name + '.json')).write_bytes(w(dict(base, **({} if c is None else dict(counts=c)))))
