"""CL968 supplement 05 item 5, diagnostic after round 12 (#5902): all 55 rehearsal scenes differ from the dev scenes
in bytes while s05_compare.py finds no differing field. s05_compare.py ignores dict key order, array memory layout
and object sharing; this script reads the same pairs (read-only, nothing written) and classifies the byte difference:
  - pickle protocol byte of each file;
  - dict key order: dicts whose keys are equal as sets but differ in order (count, normalized paths);
  - arrays: dtype.str (byte order), C/F contiguity, strides differing (count, paths);
  - opcode histogram difference (pickletools.genops), memo GET counts (shared references);
  - offset of the first differing byte and the opcode name there (names only, no argument values).
usage: python -I -B s05_bytediag.py <out scenarios dir> <dev scenarios dir>   (all *.pkl in the first dir)
Prints counts and normalized paths only (dict keys that look like ids become '*'); no values, no names.
"""
import collections, os, pickle, pickletools, re, sys
import numpy as np

od, dd = sys.argv[1:3]
IDKEY = re.compile(r'^(?:[0-9a-fA-F]{6,}|\d+|[0-9a-fA-F-]{8,})$')


def nk(k):
    return ('*' if IDKEY.match(k) else k) if isinstance(k, str) else '<%s>' % type(k).__name__


def walk(a, b, path, st):
    if isinstance(a, dict) and isinstance(b, dict):
        st['dicts'] += 1
        if set(a) == set(b) and list(a) != list(b):
            st['order'][path or '<root>'] += 1
        for k in a:
            if k in b:
                walk(a[k], b[k], path + '/' + nk(k), st)
    elif isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        for x, y in zip(a, b):
            walk(x, y, path + '[]', st)
    elif isinstance(a, np.ndarray) and isinstance(b, np.ndarray):
        st['arrays'] += 1
        if a.dtype.str != b.dtype.str:
            st['dtype_str'][path] += 1
        if (a.flags.c_contiguous, a.flags.f_contiguous) != (b.flags.c_contiguous, b.flags.f_contiguous):
            st['contig'][path] += 1
        if a.strides != b.strides:
            st['strides'][path] += 1
        if a.dtype.kind == 'O':
            for x, y in zip(a.ravel().tolist(), b.ravel().tolist()):
                walk(x, y, path + '[o]', st)


def ophist(data):
    h = collections.Counter()
    pos = {}
    for op, arg, p in pickletools.genops(data):
        h[op.name] += 1
        pos[p] = op.name
    return h, pos


names = sorted(n for n in os.listdir(od) if n.endswith('.pkl'))
tot = {'order': collections.Counter(), 'dtype_str': collections.Counter(), 'contig': collections.Counter(),
       'strides': collections.Counter()}
files_with = collections.Counter()
proto = collections.Counter()
opdiff = collections.Counter()
first_ops = collections.Counter()
dicts = arrays = 0
for i, n in enumerate(names, 1):
    ba, bb = open(os.path.join(od, n), 'rb').read(), open(os.path.join(dd, n), 'rb').read()
    proto[(ba[1] if ba[:1] == b'\x80' else None, bb[1] if bb[:1] == b'\x80' else None)] += 1
    st = {'dicts': 0, 'arrays': 0, 'order': collections.Counter(), 'dtype_str': collections.Counter(),
          'contig': collections.Counter(), 'strides': collections.Counter()}
    walk(pickle.loads(ba), pickle.loads(bb), '', st)
    dicts += st['dicts']; arrays += st['arrays']
    for k in tot:
        tot[k].update(st[k])
        if st[k]:
            files_with[k] += 1
    ha, pa = ophist(ba)
    hb, pb = ophist(bb)
    for op in set(ha) | set(hb):
        if ha[op] != hb[op]:
            opdiff[op] += 1
    off = next((j for j, (x, y) in enumerate(zip(ba, bb)) if x != y), min(len(ba), len(bb)))
    near = max((p for p in pa if p <= off), default=None)
    first_ops[pa.get(near, '?')] += 1
    print('file %d: bytes equal %s, first differing offset %d of %d/%d, opcode there %s, dicts reordered %d, '
          'array dtype.str %d, contiguity %d, strides %d, memo GETs %d/%d'
          % (i, ba == bb, off, len(ba), len(bb), pa.get(near, '?'), sum(st['order'].values()),
             sum(st['dtype_str'].values()), sum(st['contig'].values()), sum(st['strides'].values()),
             ha['BINGET'] + ha['LONG_BINGET'] + ha['MEMOIZE'] * 0, hb['BINGET'] + hb['LONG_BINGET']))
print('files %d; pickle protocol (rehearsal, dev): %s' % (len(names), dict(proto)))
print('dicts visited %d, arrays visited %d' % (dicts, arrays))
for k in ('order', 'dtype_str', 'contig', 'strides'):
    print('%s: files affected %d, instances %d' % (k, files_with[k], sum(tot[k].values())))
    for p, c in tot[k].most_common(25):
        print('   %s %s: %d' % (k, p, c))
print('opcodes whose count differs (files): %s' % dict(opdiff.most_common(20)))
print('opcode at the first differing byte (files): %s' % dict(first_ops))
