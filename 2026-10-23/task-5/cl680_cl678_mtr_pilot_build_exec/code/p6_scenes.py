#!/usr/bin/env python3
"""CL680 P6: the batch-0001 scene files copied to 142 equal the 243 files, file by file.

shalist ROOT OUT.tsv        relative path <TAB> bytes <TAB> sha256 for every file under ROOT (run on each host)
compare A.tsv B.tsv         same relative paths and same SHA for every file; prints counts and the differing paths
selftest FILE WORKDIR       copies FILE twice into WORKDIR, changes one byte of the second copy; shalist + compare
                            must report exactly that file as different
usage: python -B p6_scenes.py shalist|compare|selftest ...
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def shalist(root, out):
    root = Path(root)
    rows = []
    for d, _, names in os.walk(root):
        for n in names:
            p = Path(d) / n
            rows.append((p.relative_to(root).as_posix(), os.path.getsize(p), sha_file(p)))
    rows.sort()
    with open(out, 'x', encoding='utf-8') as f:
        for r in rows:
            f.write('%s\t%d\t%s\n' % r)
    print('P6_SHALIST files=%d bytes=%d out=%s' % (len(rows), sum(r[1] for r in rows), out))


def read(path):
    return {l.split('\t')[0]: l.rstrip('\n').split('\t')[2] for l in open(path, encoding='utf-8') if l.strip()}


def compare(a, b):
    A, B = read(a), read(b)
    only_a, only_b = sorted(set(A) - set(B)), sorted(set(B) - set(A))
    diff = sorted(k for k in set(A) & set(B) if A[k] != B[k])
    print('P6_COMPARE files_a=%d files_b=%d only_a=%d only_b=%d sha_diff=%d' % (len(A), len(B), len(only_a), len(only_b), len(diff)))
    for k in (only_a + only_b + diff)[:20]:
        print('P6_DIFF', k)
    status = 'PASS' if not (only_a or only_b or diff) else 'FAIL'
    print('P6', status)
    return status, diff


def selftest(src, workdir):
    w = Path(workdir)
    (w / 'a').mkdir(parents=True)
    (w / 'b').mkdir()
    name = Path(src).name
    shutil.copyfile(src, w / 'a' / name)
    shutil.copyfile(src, w / 'b' / name)
    with open(w / 'b' / name, 'r+b') as f:
        f.seek(100)
        c = f.read(1)
        f.seek(100)
        f.write(bytes([c[0] ^ 1]))
    shalist(w / 'a', w / 'a.tsv')
    shalist(w / 'b', w / 'b.tsv')
    s_same, _ = compare(w / 'a.tsv', w / 'a.tsv')
    s_diff, diff = compare(w / 'a.tsv', w / 'b.tsv')
    ok = s_same == 'PASS' and s_diff == 'FAIL' and diff == [name]
    print('P6_SELFTEST identical=%s one_byte_changed=%s -> %s' % (s_same, s_diff, 'OK' if ok else 'BAD'))
    return 0 if ok else 1


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'shalist':
        shalist(a[2], a[3])
    elif a[1] == 'compare':
        sys.exit(0 if compare(a[2], a[3])[0] == 'PASS' else 1)
    elif a[1] == 'selftest':
        sys.exit(selftest(a[2], a[3]))
