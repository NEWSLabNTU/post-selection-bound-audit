"""Batch 2 of the main board (2) note 47004812 section 2, the side question (research 11, 2026-12-26; 241, read only):
are the two DenseTNT ledgers (CL1156 /home/thsxw/womd_recv_v1/densetnt and B /home/thsxw/womd_recv_v1/densetnt_b_cl1308)
the same weights and the same inputs?  Reads, per seed, each ledger's manifest (and the CL1156 source receipt) only;
prints JSON key paths with string values (names, at most 160 characters) and hex digests; every number is hidden
('-'), lists show their length.  Then, per seed, the source fields both manifests share, equal or not.  No stream byte,
no window index, no truth.  Writes nothing."""
import hashlib
import json
import os
import re

SEEDS = ('20261006', '20261007', '20261008')
A = '/home/thsxw/womd_recv_v1/densetnt'
B = '/home/thsxw/womd_recv_v1/densetnt_b_cl1308'
HEX = re.compile(r'^[0-9a-f]{40,128}$')


def flat(x, p, out):
    if isinstance(x, dict):
        for k in sorted(x):
            flat(x[k], p + '.' + str(k), out)
    elif isinstance(x, list):
        out[p] = 'list[%d]' % len(x)
        if len(x) <= 8 and all(isinstance(v, (str, dict, list)) for v in x):
            for i, v in enumerate(x):
                flat(v, '%s[%d]' % (p, i), out)
    elif isinstance(x, str):
        out[p] = ('hex ' + x) if HEX.match(x) else ('str ' + x[:160])
    elif isinstance(x, bool) or x is None:
        out[p] = repr(x)
    else:
        out[p] = 'num -'


def load(path):
    with open(path, 'rb') as f:
        b = f.read()
    print('FILE', path, 'sha256', hashlib.sha256(b).hexdigest(), 'bytes', len(b), flush=True)
    return json.loads(b)


def main():
    for s in SEEDS:
        fa, fb = {}, {}
        ma = load(os.path.join(A, 'densetnt_%s_manifest.json' % s))
        flat(ma, '$', fa)
        ra = load(os.path.join(A, 'densetnt_%s_source_receipt.json' % s))
        flat(ra, '$receipt', fa)
        mb = load(os.path.join(B, 'densetnt_%s_manifest.json' % s))
        flat(mb, '$', fb)
        for tag, f in (('A', fa), ('B', fb)):
            for k in sorted(f):
                print('K', s, tag, k, f[k], flush=True)
        for k in sorted(set(fa) & set(fb)):
            if k.startswith('$.source') and (f'{fa[k]}'.startswith('hex') or f'{fa[k]}'.startswith('str')):
                print('CMP', s, k, 'equal' if fa[k] == fb[k] else 'differ', flush=True)
        for k in sorted(set(fb) - set(fa)):
            if k.startswith('$.source'):
                print('ONLY_B', s, k, flush=True)
        for k in sorted(set(fa) - set(fb)):
            if k.startswith('$.source'):
                print('ONLY_A', s, k, flush=True)
    print('DONE', flush=True)


if __name__ == '__main__':
    main()
