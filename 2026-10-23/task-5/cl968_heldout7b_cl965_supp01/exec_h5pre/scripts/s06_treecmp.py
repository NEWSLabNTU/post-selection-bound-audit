"""CL968 supplement 06: compare two s06_treesnap.py snapshots (read-only).
usage: python -I -B s06_treecmp.py same LABEL SNAP_A SNAP_B
         every line equal (entry set, sizes, times, digests); prints '<LABEL> VERDICT: PASS|FAIL'
       python -I -B s06_treecmp.py copy LABEL SNAP_SRC SNAP_DST
         same set of directories, files and symlinks (by relative path), and every file equal in size and sha256
         (both snapshots must carry sha256); times are not compared; prints '<LABEL> VERDICT: PASS|FAIL'
       python -I -B s06_treecmp.py info LABEL SNAP_A SNAP_B
         like 'same' but reports the differences only (prints '<LABEL> CHANGED ENTRIES: n', no verdict)
Prints counts and at most 12 relative paths of differing entries (the job passes output through the name filter).
"""
import sys

mode, label, fa, fb = sys.argv[1:5]


def read(p):
    d = {}
    for line in open(p, encoding='utf-8'):
        f = line.rstrip('\n').split('\t')
        d[(f[0], f[1])] = f[2:]
    return d


A, B = read(fa), read(fb)
only_a = sorted(set(A) - set(B), key=lambda k: k[1])
only_b = sorted(set(B) - set(A), key=lambda k: k[1])
common = sorted(set(A) & set(B), key=lambda k: k[1])
if mode in ('same', 'info'):
    changed = [k for k in common if A[k] != B[k]]
    kinds = {}
    for k in changed:
        kinds[k[0]] = kinds.get(k[0], 0) + 1
    print('%s: entries %d / %d; only in first %d; only in second %d; changed %d %s'
          % (label, len(A), len(B), len(only_a), len(only_b), len(changed), kinds))
    for k in (only_a + only_b + changed)[:12]:
        tag = 'only-first' if k in only_a else 'only-second' if k in only_b else 'changed'
        extra = ''
        if tag == 'changed':
            extra = ' %s -> %s' % (' '.join(A[k][:3]), ' '.join(B[k][:3]))
        print('  %s %s %s%s' % (tag, k[0], k[1], extra))
    n = len(only_a) + len(only_b) + len(changed)
    if mode == 'same':
        print('%s VERDICT: %s' % (label, 'PASS' if n == 0 else 'FAIL'))
    else:
        print('%s CHANGED ENTRIES: %d' % (label, n))
elif mode == 'copy':
    bad, nosha, nf, nbytes = [], 0, 0, 0
    for k in common:
        if k[0] == 'F':
            nf += 1
            sa, sb = A[k][0], B[k][0]
            ha, hb = A[k][3], B[k][3]
            if ha == '-' or hb == '-':
                nosha += 1
            if sa != sb or ha != hb or ha == '-':
                bad.append(k)
            else:
                nbytes += int(sa)
        elif k[0] == 'L' and A[k][0] != B[k][0]:
            bad.append(k)
    print('%s: files compared %d (%d bytes equal in size and sha256); mismatched %d; without sha256 %d; '
          'only in source %d; only in copy %d' % (label, nf, nbytes, len(bad), nosha, len(only_a), len(only_b)))
    for k in (only_a + only_b + bad)[:12]:
        print('  %s %s %s' % ('only-source' if k in only_a else 'only-copy' if k in only_b else 'mismatch', k[0], k[1]))
    ok = not bad and not only_a and not only_b and nosha == 0 and nf > 0
    print('%s VERDICT: %s' % (label, 'PASS' if ok else 'FAIL'))
else:
    print('STOP: unknown mode'); sys.exit(2)
