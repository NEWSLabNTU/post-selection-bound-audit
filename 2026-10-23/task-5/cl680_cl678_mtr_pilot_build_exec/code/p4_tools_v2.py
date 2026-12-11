#!/usr/bin/env python3
"""CL680 P4 (v2; supersedes p4_tools.py efaeecfe only in floatdiff, which now accepts 0-d arrays; see
records/p4_fix_reason.md): compare the MTR products built on two hosts without moving the whole product.

digest H5 OUT.jsonl.gz      per (group, field): kind, dtype, shape, sha256 of the C-order bytes (run on each host)
compare A.jsonl.gz B.jsonl.gz OUT_DIR
                            key sets; per field shape/dtype; int/bool/str/bytes fields must be byte-identical;
                            float fields: identical or listed in float_mismatch.txt (group<TAB>field) for 'extract'.
                            Writes p4_table.tsv (per field: groups compared, shape/dtype diffs, byte diffs).
                            Verdict SAME only if everything is byte-identical; otherwise DIFFERENT (stop and report).
extract H5 LIST OUT.npz     the listed float arrays (only for the mismatching groups) for transfer.
floatdiff A.npz B.npz       per field: elements compared, elements not bitwise equal, max absolute difference.
selftest H5 WORKDIR         copies 3 groups into WORKDIR/a.h5 and WORKDIR/b.h5, flips the last mantissa bit of one
                            float element and changes one integer element in b.h5; both must be reported.
No tolerance anywhere (dispatch CL678 P4).  Prints counts, digests and difference statistics, never array values.
"""
import gzip
import hashlib
import json
import sys
from pathlib import Path

import numpy as np


def kind(arr):
    k = arr.dtype.kind
    return {'f': 'float', 'c': 'float', 'i': 'int', 'u': 'int', 'b': 'bool', 'S': 'str', 'U': 'str', 'O': 'str'}.get(k, 'other:' + k)


def digest(h5_path, out):
    import h5py
    n = 0
    with h5py.File(h5_path, 'r') as h, gzip.open(out, 'xt', encoding='utf-8') as f:
        for g in sorted(h.keys()):
            for name in sorted(h[g].keys()):
                a = h[g][name][()]
                a = np.asarray(a)
                b = np.ascontiguousarray(a).tobytes() if a.dtype.kind != 'O' else repr(a.tolist()).encode()
                f.write(json.dumps({'g': g, 'f': name, 'kind': kind(a), 'dtype': a.dtype.str, 'shape': list(a.shape),
                                    'sha': hashlib.sha256(b).hexdigest()}) + '\n')
                n += 1
    print('P4_DIGEST rows=%d file=%s' % (n, out))


def load(path):
    with gzip.open(path, 'rt', encoding='utf-8') as f:
        return {(r['g'], r['f']): r for r in map(json.loads, f)}


def compare(a_path, b_path, out_dir):
    A, B = load(a_path), load(b_path)
    out = Path(out_dir)
    out.mkdir()
    ga, gb = {g for g, _ in A}, {g for g, _ in B}
    rows_only_a, rows_only_b = sorted(set(A) - set(B)), sorted(set(B) - set(A))
    table, floats, verdict = {}, [], 'SAME'
    for key in sorted(set(A) & set(B)):
        ra, rb = A[key], B[key]
        t = table.setdefault(key[1], {'kind': ra['kind'], 'groups': 0, 'shape_or_dtype_diff': 0, 'byte_diff': 0})
        t['groups'] += 1
        if (ra['dtype'], ra['shape'], ra['kind']) != (rb['dtype'], rb['shape'], rb['kind']):
            t['shape_or_dtype_diff'] += 1
        elif ra['sha'] != rb['sha']:
            t['byte_diff'] += 1
            if ra['kind'] == 'float':
                floats.append(key)
    if ga != gb or rows_only_a or rows_only_b or any(t['shape_or_dtype_diff'] or t['byte_diff'] for t in table.values()):
        verdict = 'DIFFERENT'
    with open(out / 'p4_table.tsv', 'x', encoding='utf-8') as f:
        f.write('field\tkind\tgroups\tshape_or_dtype_diff\tbyte_diff\n')
        for name, t in sorted(table.items()):
            f.write('%s\t%s\t%d\t%d\t%d\n' % (name, t['kind'], t['groups'], t['shape_or_dtype_diff'], t['byte_diff']))
    with open(out / 'float_mismatch.txt', 'x', encoding='utf-8') as f:
        for g, name in floats:
            f.write('%s\t%s\n' % (g, name))
    print('P4_KEYS groups_a=%d groups_b=%d only_a=%d only_b=%d rows_only_a=%d rows_only_b=%d' % (
        len(ga), len(gb), len(ga - gb), len(gb - ga), len(rows_only_a), len(rows_only_b)))
    for name, t in sorted(table.items()):
        print('P4_FIELD %s kind=%s groups=%d shape_or_dtype_diff=%d byte_diff=%d' % (
            name, t['kind'], t['groups'], t['shape_or_dtype_diff'], t['byte_diff']))
    print('P4_VERDICT', verdict, 'float_mismatch_rows', len(floats))
    return verdict


def extract(h5_path, list_path, out):
    import h5py
    pairs = [l.rstrip('\n').split('\t') for l in open(list_path, encoding='utf-8') if l.strip()]
    arrays = {}
    with h5py.File(h5_path, 'r') as h:
        for g, name in pairs:
            arrays['%s|%s' % (g, name)] = h[g][name][()]
    with open(out, 'xb') as f:
        np.savez(f, **arrays)
    print('P4_EXTRACT arrays=%d file=%s' % (len(arrays), out))


def floatdiff(a_npz, b_npz):
    A, B = np.load(a_npz), np.load(b_npz)
    per = {}
    for k in sorted(set(A.files) | set(B.files)):
        field = k.split('|', 1)[1]
        t = per.setdefault(field, {'arrays': 0, 'elements': 0, 'not_bitwise_equal': 0, 'max_abs_diff': 0.0, 'missing': 0})
        if k not in A.files or k not in B.files:
            t['missing'] += 1
            continue
        a, b = np.ascontiguousarray(np.atleast_1d(A[k])), np.ascontiguousarray(np.atleast_1d(B[k]))  # v2: 0-d arrays
        t['arrays'] += 1
        t['elements'] += a.size
        ne = a.view(np.uint8).reshape(a.shape + (-1,)) != b.view(np.uint8).reshape(b.shape + (-1,))
        t['not_bitwise_equal'] += int(ne.any(axis=-1).sum())
        d = np.abs(a.astype(np.float64) - b.astype(np.float64))
        if d.size:
            t['max_abs_diff'] = max(t['max_abs_diff'], float(np.nanmax(d)))
    for field, t in sorted(per.items()):
        print('P4_FLOATDIFF %s arrays=%d elements=%d not_bitwise_equal=%d max_abs_diff=%.6g missing=%d' % (
            field, t['arrays'], t['elements'], t['not_bitwise_equal'], t['max_abs_diff'], t['missing']))
    return per


def selftest(h5_path, workdir):
    import h5py
    w = Path(workdir)
    w.mkdir()
    with h5py.File(h5_path, 'r') as src:
        groups = sorted(src.keys())[:3]
        for name in ('a.h5', 'b.h5'):
            with h5py.File(w / name, 'x') as dst:
                for g in groups:
                    src.copy(src[g], dst, name=g)
    with h5py.File(w / 'b.h5', 'r+') as h:
        g = groups[1]
        f_name = next(n for n in sorted(h[g].keys()) if h[g][n].dtype.kind == 'f' and h[g][n].size > 0)
        i_name = next(n for n in sorted(h[g].keys()) if h[g][n].dtype.kind in 'iu' and h[g][n].size > 0)
        a = h[g][f_name][()]
        flat = a.reshape(-1).copy()
        bits = flat.view(np.uint32 if a.dtype.itemsize == 4 else np.uint64)
        bits[0] ^= 1
        h[g][f_name][...] = flat.reshape(a.shape)
        b = h[g][i_name][()]
        bf = b.reshape(-1).copy()
        bf[0] = bf[0] + 1
        h[g][i_name][...] = bf.reshape(b.shape)
    print('P4_SELFTEST mutated group=%s float_field=%s int_field=%s' % (groups[1], f_name, i_name))
    digest(w / 'a.h5', w / 'a.jsonl.gz')
    digest(w / 'b.h5', w / 'b.jsonl.gz')
    same = compare(w / 'a.jsonl.gz', w / 'a.jsonl.gz', w / 'cmp_same')
    diff = compare(w / 'a.jsonl.gz', w / 'b.jsonl.gz', w / 'cmp_diff')
    table = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(w / 'cmp_diff/p4_table.tsv', encoding='utf-8')}
    reported = table[f_name][4] == '1' and table[i_name][4] == '1'
    extract(w / 'a.h5', w / 'cmp_diff/float_mismatch.txt', w / 'a.npz')
    extract(w / 'b.h5', w / 'cmp_diff/float_mismatch.txt', w / 'b.npz')
    per = floatdiff(w / 'a.npz', w / 'b.npz')
    fd_ok = per.get(f_name, {}).get('not_bitwise_equal') == 1 and per[f_name]['max_abs_diff'] > 0
    ok = same == 'SAME' and diff == 'DIFFERENT' and reported and fd_ok
    print('P4_SELFTEST identical=%s mutated=%s float_and_int_reported=%s floatdiff_one_element=%s -> %s' % (
        same, diff, reported, fd_ok, 'OK' if ok else 'BAD'))
    return 0 if ok else 1


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'digest':
        digest(a[2], a[3])
    elif a[1] == 'compare':
        sys.exit(0 if compare(a[2], a[3], a[4]) == 'SAME' else 1)
    elif a[1] == 'extract':
        extract(a[2], a[3], a[4])
    elif a[1] == 'floatdiff':
        floatdiff(a[2], a[3])
    elif a[1] == 'selftest':
        sys.exit(selftest(a[2], a[3]))
