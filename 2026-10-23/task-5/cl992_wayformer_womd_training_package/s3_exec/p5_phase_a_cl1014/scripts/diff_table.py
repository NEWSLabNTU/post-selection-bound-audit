"""Full per-record list of differing fields between two digest sources (compare_digests.py prints at most 40 lines).
usage: python -I -B diff_table.py REFERENCE CANDIDATE"""
import sys, collections
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__file__), 'p5code_r2'))
from compare_digests import load
ref, cand = load(sys.argv[1]), load(sys.argv[2])
by = collections.OrderedDict()
for k in sorted(ref):
    d = [f for f in sorted(ref[k]) if cand.get(k, {}).get(f) != ref[k][f]]
    by[k] = d
print('RECORDS', len(by), 'WITH_DIFF', sum(1 for d in by.values() if d), 'FIELDS_DIFF', sum(len(d) for d in by.values()))
for k, d in by.items():
    print('REC', k, 'differing=%d' % len(d), ','.join(d) if d else '-')
