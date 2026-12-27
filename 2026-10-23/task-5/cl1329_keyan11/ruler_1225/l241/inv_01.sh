# Ruler sheet (note e18a3493) and deepen batch 1 (note 8b58f774), step 0: names, shapes and types of the stored
# first-read records of AutoBot, Wayformer, NDPNet and DenseTNT (WOMD); no values.  Read-only, writes nothing.
# Embedded program: inv_01.py sha256 201b3bf39d715c01c1576f23fdd79954a98fe2922bc709ff94d15ec51849fbb2
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
cd /home/thsxw || exit 3
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B - \
  NDP_r dir /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted \
  NDP_d06 dir /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261006 \
  NDP_a06 jsonl /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261006/actions.jsonl \
  NDP_s06 json /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261006/seed.json \
  NDP_c06 npz /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261006/components.npz \
  NDP_d07 dir /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261007 \
  NDP_a07 jsonl /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261007/actions.jsonl \
  NDP_s07 json /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261007/seed.json \
  NDP_c07 npz /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261007/components.npz \
  NDP_d08 dir /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261008 \
  NDP_a08 jsonl /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261008/actions.jsonl \
  NDP_s08 json /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261008/seed.json \
  NDP_c08 npz /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261008/components.npz \
  DT_root dir /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1 \
  DT_r dir /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted \
  DT_d06 dir /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261006 \
  DT_a06 jsonl /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261006/actions.jsonl \
  DT_s06 json /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261006/seed.json \
  DT_c06 npz /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261006/components.npz \
  DT_d07 dir /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261007 \
  DT_a07 jsonl /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261007/actions.jsonl \
  DT_s07 json /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261007/seed.json \
  DT_c07 npz /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261007/components.npz \
  DT_d08 dir /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261008 \
  DT_a08 jsonl /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261008/actions.jsonl \
  DT_s08 json /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261008/seed.json \
  DT_c08 npz /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261008/components.npz \
  AB_seed dir /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed \
  AB_d06 dir /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006 \
  AB_g06 json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/SEED_AGGREGATES.json \
  AB_e06 json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/ENDPOINT_AGGREGATES.json \
  AB_i06 json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/INPUT_STATUS.json \
  AB_d07 dir /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007 \
  AB_g07 json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007/SEED_AGGREGATES.json \
  AB_e07 json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007/ENDPOINT_AGGREGATES.json \
  AB_i07 json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007/INPUT_STATUS.json \
  AB_d08 dir /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008 \
  AB_g08 json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008/SEED_AGGREGATES.json \
  AB_e08 json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008/ENDPOINT_AGGREGATES.json \
  AB_i08 json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008/INPUT_STATUS.json \
  AB_j dir /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint \
  AB_rd json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/READINGS.json \
  AB_rs csv /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/RESULTS.csv \
  AB_fc csv /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/FORECASTS.csv \
  AB_je json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/ENDPOINT_AGGREGATES.json \
  WF_root dir /home/thsxw/WF-MAIN-CL1313-a01 \
  WF_d06 dir /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01 \
  WF_p06 dir /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/private \
  WF_r06 reduced /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/private/REDUCED.bin \
  WF_x06 json /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/exit.json \
  WF_d07 dir /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01 \
  WF_p07 dir /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01/private \
  WF_r07 reduced /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01/private/REDUCED.bin \
  WF_x07 json /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01/exit.json \
  WF_d08 dir /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01 \
  WF_p08 dir /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01/private \
  WF_r08 reduced /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01/private/REDUCED.bin \
  WF_x08 json /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01/exit.json \
  WF_int json /home/thsxw/WF-MAIN-CL1313-a01/internal.json <<'PYEOF'
"""Step 0 of the ruler sheet (note e18a3493) and of deepen batch 1 (note 8b58f774): what the stored first-read records of
the four WOMD cells hold, as names, shapes and types only (research 11, 2026-12-25).

Read-only.  Prints, per file: size and SHA-256; for JSON / JSONL the merged key tree (path, type, count of occurrences,
and for lists the minimum / median / maximum length); for .npz the array names, shapes and dtypes; for the Wayformer
REDUCED.bin the decoded header structure (array placeholders give dtype and shape; the array bytes are not read); for
CSV the header names and the row count.  It never prints a string's content or a number's value: only key names,
type names, counts, lengths and shapes.  A dict with more than MANY keys is collapsed to one child path '*' (its
keys are not printed).  Directories are listed one level deep (name, kind, size).  Writes nothing.
usage: python -I -B inv_01.py <label> <kind> <path> [<label> <kind> <path> ...]
       (kind: dir | json | jsonl | npz | reduced | csv); an item that fails prints ERR with the exception type only."""
import hashlib
import json
import os
import statistics
import struct
import sys
from collections import defaultdict

MANY = 40
MAXLINES = 400


def tname(x):
    if x is None:
        return 'null'
    if isinstance(x, bool):
        return 'bool'
    if isinstance(x, int):
        return 'int'
    if isinstance(x, float):
        return 'float'
    if isinstance(x, str):
        return 'str'
    if isinstance(x, list):
        return 'list'
    if isinstance(x, dict):
        return 'dict'
    return 'other'


class ArrayPH:
    def __init__(self, dtype, shape):
        self.dtype, self.shape = dtype, tuple(int(d) for d in shape)


class Tup(list):
    """A tuple of the reduced format: its positions are kept apart in the paths ([0], [1], ...)."""


class Tree:
    def __init__(self):
        self.types = defaultdict(lambda: defaultdict(int))
        self.lens = defaultdict(list)
        self.keys = defaultdict(set)
        self.arrays = defaultdict(list)

    def add(self, x, path='$'):
        if isinstance(x, ArrayPH):
            self.arrays[path].append(x)
            return
        if isinstance(x, Tup):
            self.types[path]['tuple'] += 1
            self.lens[path].append(len(x))
            for i, v in enumerate(x):
                self.add(v, path + '[%d]' % i)
            return
        t = tname(x)
        self.types[path][t] += 1
        if t == 'dict':
            self.keys[path].add(len(x))
            if len(x) > MANY:
                for v in x.values():
                    self.add(v, path + '/*')
            else:
                for k, v in x.items():
                    self.add(v, path + '/' + json.dumps(str(k), ensure_ascii=False))
        elif t == 'list':
            self.lens[path].append(len(x))
            for v in x:
                self.add(v, path + '[]')

    def lines(self, label):
        out = []
        for path in sorted(self.types):
            ts = ' '.join('%s=%d' % (t, n) for t, n in sorted(self.types[path].items()))
            extra = ''
            if path in self.lens:
                L = sorted(self.lens[path])
                extra = ' len_min=%d len_med=%d len_max=%d' % (L[0], int(statistics.median_low(L)), L[-1])
            if path in self.keys:
                K = sorted(self.keys[path])
                extra += ' keys_min=%d keys_max=%d' % (K[0], K[-1])
            out.append('SIG %s %s %s%s' % (label, path, ts, extra))
        for path in sorted(self.arrays):
            A = self.arrays[path]
            dts = ','.join(sorted({a.dtype for a in A}))
            nd = sorted({len(a.shape) for a in A})
            dims = []
            for i in range(max(nd)):
                d = sorted(a.shape[i] for a in A if len(a.shape) > i)
                dims.append('dim%d_min=%d dim%d_med=%d dim%d_max=%d' % (i, d[0], i, int(statistics.median_low(d)), i,
                                                                        d[-1]))
            out.append('ARR %s %s count=%d dtype=%s ndim=%s %s' % (label, path, len(A), dts,
                                                                  '/'.join(map(str, nd)), ' '.join(dims)))
        return out


def digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def emit(lines, label):
    for i, l in enumerate(lines):
        if i == MAXLINES:
            print('TRUNC %s %d' % (label, len(lines) - MAXLINES), flush=True)
            break
        print(l, flush=True)


def reduced_header(path):
    """Header of a wf16/reduced.dump file: 8-byte big-endian length, then the JSON structure (arrays as
    ['a', dtype, shape]).  Returns the decoded structure with placeholders; array bytes are not read."""
    with open(path, 'rb') as f:
        size = struct.unpack('>Q', f.read(8))[0]
        head = json.loads(f.read(size))

    def dec(x):
        if type(x) != list:
            return x
        if x[0] == 'a':
            return ArrayPH(x[1], x[2])
        tag, items = x
        if tag == 'map':
            return {str(dec(k)): dec(v) for k, v in items}
        return (Tup if tag == 't' else list)(dec(y) for y in items)
    return dec(head)


def main(label, kind, path):
    st = os.stat(path, follow_symlinks=False)
    if kind == 'dir':
        names = sorted(os.listdir(path))
        print('DIR %s entries=%d' % (label, len(names)), flush=True)
        for n in names:
            p = os.path.join(path, n)
            s = os.stat(p, follow_symlinks=False)
            k = 'dir' if os.path.isdir(p) else 'link' if os.path.islink(p) else 'file'
            print('ENTRY %s %s %s bytes=%d' % (label, json.dumps(n), k, s.st_size), flush=True)
        return
    print('FILE %s bytes=%d sha256=%s' % (label, st.st_size, digest(path)), flush=True)
    t = Tree()
    if kind == 'json':
        with open(path, 'rb') as f:
            t.add(json.loads(f.read()))
    elif kind == 'jsonl':
        n = 0
        with open(path, 'rb') as f:
            for line in f:
                if line.strip():
                    t.add(json.loads(line), '$row')
                    n += 1
        print('ROWS %s %d' % (label, n), flush=True)
    elif kind == 'reduced':
        t.add(reduced_header(path))
    elif kind == 'npz':
        import numpy as np
        with np.load(path, allow_pickle=False) as z:
            for name in sorted(z.files):
                a = z[name]
                print('ARRAY %s %s dtype=%s shape=%s' % (label, json.dumps(name), a.dtype.str,
                                                        'x'.join(str(d) for d in a.shape) or 'scalar'), flush=True)
        return
    elif kind == 'csv':
        with open(path, 'r', encoding='utf-8', newline='') as f:
            head = f.readline().rstrip('\r\n')
            rows = sum(1 for line in f if line.strip())
        print('CSVCOLS %s %s' % (label, json.dumps(head.split(','), ensure_ascii=False)), flush=True)
        print('ROWS %s %d' % (label, rows), flush=True)
        return
    else:
        raise SystemExit('kind')
    emit(t.lines(label), label)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or len(a) % 3:
        raise SystemExit('triples')
    for i in range(0, len(a), 3):
        try:
            main(*a[i:i + 3])
        except Exception as e:
            print('ERR %s %s errno=%s' % (a[i], type(e).__name__, getattr(e, 'errno', None)), flush=True)
    print('END', flush=True)
PYEOF
echo "RC $?"
date '+DATE %F %T %z'
