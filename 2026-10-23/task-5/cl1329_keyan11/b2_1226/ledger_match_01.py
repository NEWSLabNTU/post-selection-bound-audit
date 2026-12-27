"""Match the two DenseTNT ledgers' manifest digests by value (research 11, 2026-12-26; PC only, reads one saved file).
Input: ledger_cmp_01_call01.txt (241 output of ledger_cmp_01.py, GBK).  Per seed: every hex value of the CL1156 manifest
and source receipt (A) that names a weight or an input, and the B manifest keys holding the same value under
$.source (top level or lineage.seeds.<that seed>); then each A hex value found nowhere in B.
usage: python -I -B ledger_match_01.py <saved output>"""
import sys

text = open(sys.argv[1], 'rb').read().decode('gbk', errors='backslashreplace')
K = {}
for line in text.splitlines():
    p = line.split(' ', 4)
    if len(p) == 5 and p[0] == 'K':
        K.setdefault((p[1], p[2]), []).append((p[3], p[4]))
for seed in ('20261006', '20261007', '20261008'):
    A = [(k, v[4:]) for k, v in K[(seed, 'A')] if v.startswith('hex ')]
    B = [(k, v[4:]) for k, v in K[(seed, 'B')] if v.startswith('hex ') and k.startswith('$.source')
         and ('.lineage.seeds.' not in k or ('.lineage.seeds.%s.' % seed) in k)]
    bv = {}
    for k, v in B:
        bv.setdefault(v, []).append(k)
    for k, v in A:
        if 'source' not in k and 'receipt' not in k:
            continue
        hit = bv.get(v)
        print('MATCH' if hit else 'NOMATCH', seed, k, v[:8], ' '.join(hit) if hit else '-')
