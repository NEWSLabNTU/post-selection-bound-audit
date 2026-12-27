# Deepen batch 1 (note 8b58f774), step 0: names, shapes and types of the records and ledgers the batch would use, and
# label-free window-key / replaceable-set comparisons across the four WOMD models; no values.  Read-only, writes nothing.
# Embedded program: inv_02.py sha256 892536828289d5504787325167c5940108f287c929393757170f714396003b46
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
cd /home/thsxw || exit 3
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B - \
  NDP_k06 ids_t1 /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261006/actions.jsonl \
  NDP_k07 ids_t1 /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261007/actions.jsonl \
  NDP_k08 ids_t1 /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261008/actions.jsonl \
  DT_k06 ids_t1 /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261006/actions.jsonl \
  DT_k07 ids_t1 /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261007/actions.jsonl \
  DT_k08 ids_t1 /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/20261008/actions.jsonl \
  AB_ag csv /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/ARM_GAINS.csv \
  AB_wq csv /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/window_quantities.csv \
  AB_rc csv /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/RATIO_COMPONENTS.csv \
  AB_ns csv /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/NOISE_SCORES.csv \
  AB_pa csv /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/PROFILE_AGGREGATES.csv \
  AB_wi jsonl /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/WINNERS.jsonl \
  AB_mp jsonl /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/MAPPING.jsonl \
  AB_ce jsonl /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/CENSUS.jsonl \
  AB_ps json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/PROJECTION_SIGN.json \
  AB_fi json /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/FINAL_IDS.json \
  AB_st npz /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/store_20261006.npz \
  AB_e0 dir /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/eps0 \
  AB_e1 dir /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/eps1 \
  AB_or dir /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/original \
  AB_k06 ids_ab /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/window_quantities.csv \
  AB_k07 ids_ab /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007/window_quantities.csv \
  AB_k08 ids_ab /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008/window_quantities.csv \
  ABL_dir dir /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006 \
  ABL_hd json /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006/HEADER.json \
  ABL_ix json /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006/INDEX.json \
  ABL_id jsonl /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl \
  ABL_sh npzfirst /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006 \
  ABL_k06 ids_abidx /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006/INDEX.json \
  ABL_k07 ids_abidx /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007/INDEX.json \
  ABL_k08 ids_abidx /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008/INDEX.json \
  WF_red reduced /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/private/REDUCED.bin \
  WF_nat json /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/private/NATIVE_PRIVATE.json \
  WF_evp json /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/private/EVAL_PROFILE_PRIVATE.json \
  WF_adm json /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/private/ADMIN_PRIVATE.json \
  WF_k06 ids_wf /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/private/REDUCED.bin \
  WF_k07 ids_wf /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-07-a01/private/REDUCED.bin \
  WF_k08 ids_wf /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-08-a01/private/REDUCED.bin \
  WFL_dir dir /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger \
  WFL_hd json /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger/HEADER.json \
  WFL_ix json /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger/INDEX.json \
  WFL_sh npzfirst /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger \
  WFL_k06 ids_wfidx /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger/INDEX.json \
  WFL_k07 ids_wfidx /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s07_full_actions/ledger/INDEX.json \
  WFL_k08 ids_wfidx /home/thsxw/wf_p7_cl1020/sets/s08_full_actions/ledger/INDEX.json <<'PYEOF'
"""Deepen batch 1 (note 8b58f774), step 0: names, shapes and types of the stored first-read records and evaluation
ledgers that the batch would use, plus label-free window-key and replaceable-set comparisons across the four WOMD models
(research 11, 2026-12-25).  Read-only; writes nothing.

Version 02 of ../ruler_1225/inv_01.py (201b3bf3...), which stays as it was.  Changes: a tuple longer than MANY is
merged into one child path '[*]' like a list (inv_01 kept every position apart, so the Wayformer REDUCED header ran to
40,950 lines and was cut); kind 'npzfirst' (the first .npz of a directory in name order: arrays only, the file name is
not printed; when the directory holds none, the first subdirectory that does, whose name is printed); kinds 'ids_t1', 'ids_ab', 'ids_abidx', 'ids_wf', 'ids_wfidx' collect window keys and replaceable flags;
after the last item, CROSS lines compare the collected key lists.
What is printed: key names, type names, counts, lengths, shapes, dtypes, SHA-256 digests of files and of sorted key
lists, key-format signatures (length range, character class) and set sizes.  Never a string's content or a stored
number's value.  An audit hook refuses any open outside the named items (and, for 'npzfirst', .npz files at most one directory below
the named directory), the Python prefix and /proc; OPEN_CHECK lists what was opened.
usage: python -I -B inv_02.py <label> <kind> <path> [<label> <kind> <path> ...]
       kind: dir | json | jsonl | npz | npzfirst | reduced | csv | ids_t1 | ids_ab | ids_abidx | ids_wf | ids_wfidx"""
import csv
import hashlib
import io
import json
import os
import statistics
import struct
import sys
from collections import defaultdict

MANY = 40
MAXLINES = 400
IDS = {}       # name -> list of keys in file order
REPL = {}      # name -> set of keys with at least one replacement candidate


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
    """A tuple of the reduced format: short tuples keep their positions apart ([0], [1], ...)."""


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
                self.add(v, path + ('[*]' if len(x) > MANY else '[%d]' % i))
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


def first_npz(d):
    """First .npz of d in name order; if d holds none, the first subdirectory (name order) that holds one."""
    names = sorted(n for n in os.listdir(d) if n.endswith('.npz'))
    if names:
        return os.path.join(d, names[0]), len(names)
    for sub in sorted(os.listdir(d)):
        p = os.path.join(d, sub)
        if os.path.isdir(p) and not os.path.islink(p):
            names = sorted(n for n in os.listdir(p) if n.endswith('.npz'))
            if names:
                print('NPZDIR %s' % json.dumps(sub), flush=True)
                return os.path.join(p, names[0]), len(names)
    raise FileNotFoundError('no npz')


def keyfmt(keys):
    """Format signature of a key list without its content."""
    t = sorted({tname(k) for k in keys})
    if t != ['str']:
        return 'types=' + '/'.join(t)
    L = sorted(len(k) for k in keys)
    cls = set()
    for k in keys:
        cls.add('hex' if k and all(c in '0123456789abcdef' for c in k) else
                'digits' if k.isdigit() else 'other')
    return 'str len_min=%d len_max=%d class=%s' % (L[0], L[-1], '/'.join(sorted(cls)))


def setsha(keys):
    return hashlib.sha256('\n'.join(sorted(str(k) for k in set(keys))).encode('utf-8')).hexdigest()


def ordsha(keys):
    return hashlib.sha256('\n'.join(str(k) for k in keys).encode('utf-8')).hexdigest()


def register(name, keys, repl=None):
    IDS[name] = list(keys)
    if repl is not None:
        REPL[name] = {k for k, r in zip(keys, repl) if r}


def main(label, kind, path):
    if kind == 'dir':
        names = sorted(os.listdir(path))
        print('DIR %s entries=%d' % (label, len(names)), flush=True)
        for n in names[:MAXLINES]:
            p = os.path.join(path, n)
            s = os.stat(p, follow_symlinks=False)
            k = 'dir' if os.path.isdir(p) else 'link' if os.path.islink(p) else 'file'
            print('ENTRY %s %s %s bytes=%d' % (label, json.dumps(n), k, s.st_size), flush=True)
        if len(names) > MAXLINES:
            print('TRUNC %s %d' % (label, len(names) - MAXLINES), flush=True)
        return
    if kind == 'npzfirst':
        p, count = first_npz(path)
        print('NPZFIRST %s of=%d bytes=%d' % (label, count, os.stat(p).st_size), flush=True)
        path, kind = p, 'npz'
    else:
        st = os.stat(path, follow_symlinks=False)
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
    elif kind == 'ids_t1':
        ids, idx, rep = [], [], []
        with open(path, 'rb') as f:
            for line in f:
                if line.strip():
                    d = json.loads(line)
                    ids.append(d['id'])
                    idx.append(d['index'])
                    rep.append(len(d['outside']) >= 1)
        register(label + '.id', ids, rep)
        register(label + '.index', idx, rep)
        print('IDSRC %s rows=%d' % (label, len(ids)), flush=True)
        return
    elif kind == 'ids_ab':
        with open(path, 'r', encoding='utf-8', newline='') as f:
            rows = list(csv.DictReader(f))
        register(label + '.window_id', [r['window_id'] for r in rows], [int(r['L_w']) >= 1 for r in rows])
        print('IDSRC %s rows=%d' % (label, len(rows)), flush=True)
        return
    elif kind == 'ids_abidx':
        with open(path, 'rb') as f:
            rows = json.loads(f.read())
        register(label + '.scenario_id', [r['scenario_id'] for r in rows])
        register(label + '.superset_index', [int(r['superset_index']) for r in rows])
        print('IDSRC %s rows=%d' % (label, len(rows)), flush=True)
        return
    elif kind == 'ids_wf':
        z = reduced_header(path)
        b7, rows = z[11], z[9]
        register(label + '.b7_0', [x[0] for x in b7], [int(x[1]) >= 1 for x in b7])
        if rows is not None and all(isinstance(r, (list, tuple)) and r and isinstance(r[0], (str, int)) for r in rows):
            register(label + '.rows_0', [r[0] for r in rows])
        print('IDSRC %s rows=%d' % (label, len(b7)), flush=True)
        return
    elif kind == 'ids_wfidx':
        with open(path, 'rb') as f:
            rows = json.loads(f.read())['windows']
        fields = sorted({k for r in rows for k, v in r.items() if isinstance(v, (str, int)) and not isinstance(v, bool)})
        for k in fields:
            if all(k in r for r in rows):
                register(label + '.' + k, [r[k] for r in rows],
                         [len(r['candidate_ids']) >= 1 for r in rows] if 'candidate_ids' in rows[0] else None)
        print('IDSRC %s rows=%d fields=%s' % (label, len(rows), json.dumps(fields)), flush=True)
        return
    else:
        raise SystemExit('kind')
    emit(t.lines(label), label)


def cross():
    groups = defaultdict(list)
    for name, keys in IDS.items():
        s = setsha(keys)
        groups[s].append(name)
        print('IDS %s n=%d distinct=%d set=%s order=%s %s' % (name, len(keys), len(set(keys)), s[:16], ordsha(keys)[:16],
                                                            keyfmt(keys)), flush=True)
    reps = sorted((v[0], k) for k, v in groups.items())
    for k, v in sorted(groups.items(), key=lambda kv: kv[1][0]):
        print('SAMESET %s' % ' '.join(v), flush=True)
    sets = {name: set(map(str, IDS[name])) for name, _ in reps}
    for i, (a, _) in enumerate(reps):
        for b, _ in reps[i + 1:]:
            n = len(sets[a] & sets[b])
            if n:
                print('X %s %s inter=%d' % (a, b, n), flush=True)
    for name in sorted(REPL):
        print('REPL %s n=%d set=%s' % (name, len(REPL[name]), setsha(REPL[name])[:16]), flush=True)


def guard(items):
    allowed_files, allowed_dirs = set(), set()
    for label, kind, path in items:
        ap = os.path.abspath(path)
        if kind in ('dir', 'npzfirst'):
            allowed_dirs.add(ap)
        else:
            allowed_files.add(ap)
    opened = set()
    prefixes = tuple(p + os.sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}) + ('/proc/', '/dev/')

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if ap.startswith(prefixes):
            return
        inside = any(ap.startswith(d + os.sep) and ap.count(os.sep) <= d.count(os.sep) + 2 for d in allowed_dirs)
        if ap in allowed_files or ap in allowed_dirs or inside and ap.endswith('.npz'):
            opened.add(ap)
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)
    return opened


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or len(a) % 3:
        raise SystemExit('triples')
    items = [tuple(a[i:i + 3]) for i in range(0, len(a), 3)]
    opened = guard(items)
    try:
        open('/home/thsxw/__inv02_probe_not_named__', 'rb')
        print('STOP probe accepted', flush=True)
        sys.exit(6)
    except PermissionError:
        print('PROBE refused', flush=True)
    for it in items:
        try:
            main(*it)
        except Exception as e:
            print('ERR %s %s errno=%s' % (it[0], type(e).__name__, getattr(e, 'errno', None)), flush=True)
    cross()
    print('OPEN_CHECK opened=%d named_files=%d' % (len(opened), sum(1 for i in items if i[1] not in ('dir', 'npzfirst'))),
          flush=True)
    print('END', flush=True)
PYEOF
echo "RC $?"
date '+DATE %F %T %z'
