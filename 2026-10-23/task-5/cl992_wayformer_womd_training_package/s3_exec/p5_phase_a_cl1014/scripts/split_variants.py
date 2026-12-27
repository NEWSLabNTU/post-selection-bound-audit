"""Write each variant's 'V_<v> {record_key, digests}' lines of a diagnostic console to OUTDIR/P4X_DIAG_<v>.jsonl.
usage: python -I -B split_variants.py CONSOLE OUTDIR"""
import collections, hashlib, os, sys
rows = collections.defaultdict(list)
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('V_'):
        v, rest = line.split(' ', 1)
        rows[v[2:]].append(rest)
for v, r in sorted(rows.items()):
    p = os.path.join(sys.argv[2], 'P4X_DIAG_%s.jsonl' % v)
    data = ''.join(r).encode()
    with open(p, 'xb') as h: h.write(data)
    print(v, len(r), hashlib.sha256(data).hexdigest(), p)
