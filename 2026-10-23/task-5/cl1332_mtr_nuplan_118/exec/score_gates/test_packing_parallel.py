"""On real windows: the accepted serial comparison and packing_parallel.py give the same bytes; a wrong pair is refused.
usage: PYTHONPATH=bundle python -B test_packing_parallel.py FORMAL_INDEX FSHA CERT_INDEX CSHA OTHER_CERT_INDEX OSHA NEW_DIR"""
import hashlib
import sys
from pathlib import Path

import packing_parallel as par
from wfledger import packing as K

N, v, out = 24, sys.argv[1:7], Path(sys.argv[7])
out.mkdir()
Whole = K.Ledger


class First(Whole):
    def __init__(self, *a):
        super().__init__(*a)
        self.windows = self.windows[:N]


K.Ledger = First
K.compare_ledgers(v[0], v[1], v[2], v[3], out / 'serial')
K.Ledger = Whole
par.main([v[0], v[1], v[2], v[3], str(out / 'parallel'), '8', str(N)])
same = all((out / 'serial' / f).read_bytes() == (out / 'parallel' / f).read_bytes() for f in ('DIFFERENCES.jsonl', 'RECEIPT.json'))
refused = 0
for bad in ([v[0], v[1], v[4], v[5]], [v[2], v[3], v[0], v[1]]):
    try:
        par.main([*bad, str(out / 'must_not_exist'), '2', '2'])
    except ValueError:
        refused += 1
ok = same and refused == 2 and not (out / 'must_not_exist').exists()
print('PACKING_TEST', 'PASS' if ok else 'FAIL', 'same bytes', same, 'refused', refused, 'of 2', hashlib.sha256((out / 'parallel/DIFFERENCES.jsonl').read_bytes()).hexdigest(), flush=True)
sys.exit(0 if ok else 3)
