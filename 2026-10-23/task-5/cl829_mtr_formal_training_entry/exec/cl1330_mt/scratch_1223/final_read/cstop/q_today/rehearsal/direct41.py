"""The same made-up ledgers read with plain numpy and given straight to staged_r10, mtr_sink40: no store41, ledger41, common41, no parent.
What the formal entry wrote must be the same bytes. Test only; one process per seed and one thread per library, as the entry does: with
more threads the matrix product of the 20,000 means splits otherwise and ends of intervals move in the last digit (records/diag05.txt).
Usage: direct41.py <data folder> <root of a finished run> <new folder>          compares, and then once more with one truth value moved by 1 mm"""
import hashlib
import json
import math
import os
import subprocess
import sys
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'code'))
SEEDS = (20261006, 20261007, 20261008)
ONE = dict(os.environ, **{k: '1' for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS')})
H = lambda b: hashlib.sha256(b).hexdigest()
J = lambda p: json.loads(Path(p).read_bytes())
canon = lambda x: (json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()


class Plain:
    """A folder with nothing but files."""

    def __init__(self, folder):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True)

    def begin_exclusive(self, seed, arm):
        f = open(self.folder / arm, 'xb')

        def seal(token):
            f.close()
            assert H((self.folder / arm).read_bytes()) == token
            return token
        return NS(write=f.write, seal_and_verify=seal, abandon=f.close)

    def failed(self, *a):
        print('failed', a)


GENERATED = None                                         # generated41.Generated, where the shards are not on disk


def opened(path, pin):
    return np.load(BytesIO(GENERATED.get(path, pin)) if GENERATED else path)


def made(data):
    global GENERATED
    f = Path(data) / 'generated.json'
    if f.exists():
        import generated41
        GENERATED = generated41.Generated(**J(f))
        return GENERATED.entries()
    return J(Path(data) / 'parts.json')


def load(parts):
    ins = parts['inputs']
    windows = J(ins['input']['path'])['windows']
    chosen = J(ins['selection']['path'])['windows']
    stage = [json.loads(x) for x in Path(ins['stage']['path']).read_text('utf-8').splitlines()]
    by = {r['scenario_id']: r for r in stage}
    lexical = {s: k for k, s in enumerate(sorted(by, key=lambda x: x.encode()))}
    out = []
    from fit29 import native
    for w, s in zip(windows, chosen):
        m = w['meta']
        slots, outs, r = tuple(m['slot_ids']), tuple(m['cand_ids']), by[m['window_id']]
        obj = {x['track_id']: x for x in r['context'] + r['outside']}
        st = dict(r, context=[obj[k] for k in slots[1:] if k is not None], outside=[obj[k] for k in outs], L=len(outs), context_occupancy=sum(k is not None for k in slots) - 1)
        z = opened(Path(ins['npz_root']) / w['file'], w['sha256'])
        out.append(NS(sid=m['window_id'], ego=m['target_id'], superset_index=s['superset_index'], lexical=lexical[m['window_id']], slots=slots, outs=outs,
                      physical=native.menu(slots, outs), stage=st, objects=st, selected_ids=None,
                      history=dict(s0_obj_trajs=z['s0_obj_trajs'], s0_obj_trajs_mask=z['s0_obj_trajs_mask'])))
    return out


def shards(spec):
    root = Path(spec['root'])
    for row in (json.loads(x) for x in (root / 'LEDGER.jsonl').read_text().splitlines()):
        z = opened(root / row['file'], row['sha256'])
        yield {k: z[k] for k in z.files if k != 'side_json'}


def cv(m, rule):
    h, seen = m.history['s0_obj_trajs'][0, :, :2].astype(float), m.history['s0_obj_trajs_mask'][0]
    if rule == 'last_two_valid':
        k = [j for j in range(21) if seen[j]]
        pair = k[-2:] if len(k) > 1 else None
    else:
        k = [j for j in range(1, 21) if seen[j] and seen[j - 1]]
        pair = [k[-1] - 1, k[-1]] if k else None
    if pair is None:
        return None
    v = (h[pair[1]] - h[pair[0]]) / ((pair[1] - pair[0]) * .1)
    return h[20] + v * (.1 * np.arange(1, 31))[:, None]


def context(m):
    """Eighteen columns from the definitions in fit29/features_v1.py, written once more."""
    a, seen = m.history['s0_obj_trajs'], m.history['s0_obj_trajs_mask']
    speed = float(np.hypot(float(a[0, 20, 35]), float(a[0, 20, 36])))
    if not m.outs:
        return np.zeros(18), speed

    def pieces(i):
        k = np.flatnonzero(seen[i])
        p = a[i, k, :2].astype(float)
        d = np.diff(p, axis=0)
        long = math.fsum(np.hypot(*x) for x in d)
        v = float(np.hypot(*(d[-1] / (.1 * (k[-1] - k[-2]))))) if len(k) > 1 else 0.
        return k, p, long, v
    rows = []
    for i in range(1, 32):
        k, p, long, v = pieces(i)
        T = .1 * (k[-1] - k[0])
        d = np.hypot(p[:, 0], p[:, 1])
        u = (p[-1] - p[0]) / T if T else np.zeros(2)
        rows.append([p[-1, 0], p[-1, 1], u[0], u[1], d[-1], d.min(), math.fsum(d) / len(d), *a[i, k[-1], 6:9], v, long / T if T else 0., *a[i, k[-1], 33:35], len(k) / 21, T])
    _, _, long, v = pieces(0)
    return np.array([math.fsum(c) / 31 for c in zip(*rows)] + [v, long]), speed


def one(data, run, out, seed, moved):
    import staged_r10 as staged
    parts, release = made(data), J(Path(run) / 'admin/RELEASE.json')
    ms = load(parts)
    n = len(ms)
    ids, origin = tuple(m.sid for m in ms), tuple(m.superset_index for m in ms)
    index = H(canon([ids, origin, tuple(m.lexical for m in ms), [[m.slots, m.outs] for m in ms]]))
    from fit29 import items18_k31
    cuts = tuple(items18_k31.history_tertile_cuts(m.stage for m in ms))
    L, seeds = parts['ledgers'][str(seed)], parts['labels']['seeds'][str(seed)]
    z = opened(seeds['truth']['path'], seeds['truth']['sha256'])
    assert [str(x) for x in z['ids']] == list(ids)
    y = z['y'].astype(float)
    if moved:
        y[3, 7, 0] += .001
    marks = J(seeds['annotations']['path'])
    for m in ms:
        m.selected_ids = set(marks[m.sid]['selected']) if m.sid in marks else set()
    fit = J(parts['tables'][str(seed)]['fit']['path'])
    table = np.array(fit['cuts'], float), np.array(fit['values'], float)
    rule, tol = release['science']['cv_rule'], tuple(float(x) for x in release['science']['tolerance'])
    draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, size=(20000, n)).astype(np.int16)
    win = lambda x: x['traj'][np.arange(len(x['probs'])), x['probs'].argmax(1)] if len(x['probs']) else np.zeros((0, 30, 2), np.float32)
    F = ((m, raw, y[i], cv(m, rule), win(o)) for i, (m, raw, o) in enumerate(zip(ms, shards(L['F']), shards(L['O']))))
    second = ((m, raw, *context(m), y[i]) for i, (m, raw) in enumerate(zip(ms, shards(L['F']))))
    view = NS(seed=seed, model='MTR', cuts=cuts, table=table, tolerance=tol, stream=F, independent=second)
    cert = NS(seed=seed, ordered=ids, stream=zip(ms, shards(L['C'])))
    order = ((m.sid, [k for k in m.slots[1:] if k is not None], win(o)) for m, o in zip(ms, shards(L['O_CERT'])))
    actions = sum(len(m.physical) for m in ms)
    binding = NS(seed=seed, counts=(n, actions, sum(sum(k is not None for k in m.slots) - 1 for m in ms)), index=index, F=L['F']['receipt'], C=L['C']['receipt'],
                 O=L['O']['closed'], O_CERT=L['O_CERT']['closed'])
    r = staged.seed_stage(seed, ids, origin, view, draws, cert, order, Plain(Path(out) / str(seed)), binding)
    (Path(out) / ('%d.json' % seed)).write_bytes(canon(dict(handed=staged.handed(r), open=staged.unfinished(r), ids=ids, index=index)))


def joint(out):
    import mtr_parent29
    import mtr_sink40 as sink
    import paper29
    import staged_r10 as staged
    from fit29 import dual
    out = Path(out)
    st = {s: J(out / ('%d.json' % s)) for s in SEEDS}
    ids, index = tuple(st[SEEDS[0]]['ids']), st[SEEDS[0]]['index']
    draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, len(ids), size=(20000, len(ids))).astype(np.int16)
    parts = {s: staged.restore(x['handed'], lambda arm, s=s: (out / str(s) / arm).read_bytes(), index) for s, x in st.items()}
    result = staged.combined(parts, ids, draws, index)
    staged.beside(result, parts, ids)
    pairs = staged.paired(result, parts, draws)
    folder = out / 'joint'
    folder.mkdir()
    keep = NS(put=lambda p, b: (open(p, 'xb').write(b), H(b))[1], sync=lambda r: None, checked=lambda p, h: None,
              verified_private_aggregate_root=lambda: folder, bind_aggregate_member=lambda a, b: True)
    ticks = iter(range(1, 10 ** 6))
    print(sink.finish(result, dual.COLUMNS, paper29, mtr_parent29, keep, keep, lambda: next(ticks), offered=SEEDS, paired=pairs)[:2])


def compare(run, out, expected_same):
    bad = 0
    for s in SEEDS:
        there = {}
        for f in J(Path(run) / ('admin/HANDED_%d.json' % s))['folders']:
            there.update({p.name: H(p.read_bytes()) for p in Path(f).iterdir()})
        here = {p.name: H(p.read_bytes()) for p in (Path(out) / str(s)).iterdir()}
        same = {k: there.get(k) == here.get(k) for k in sorted(set(there) | set(here))}
        ok = all(same.values()) if expected_same else not any(same.values())
        bad += not ok
        print('ok  ' if ok else 'FAIL', s, 'records with the same bytes', sum(same.values()), 'of', len(same), '| expected', 'all' if expected_same else 'none', '|', [k for k, v in same.items() if v != expected_same])
    last = sorted((Path(run) / 'admin').glob('JOINT_step_*'))[-1]
    a, b = Path(J(last)['folder']), Path(out) / 'joint'
    for p in sorted(a.iterdir()):
        x, z = p.read_bytes(), (b / p.name).read_bytes()
        same = x == z
        if p.name == 'MTR_F_EXIT.json':
            x, z = json.loads(x), json.loads(z)
            print('     exit record differs in', [k for k in x if x[k] != z.get(k)])
            same = [k for k in x if x[k] != z.get(k) and 'time' not in k and 'clock' not in k and '_ns' not in k] == []
        ok = same == expected_same or not expected_same
        bad += not ok
        print('ok  ' if ok else 'FAIL', p.name, 'same' if same else 'different')
    return bad


if __name__ == '__main__':
    if sys.argv[1] == 'one':
        one(*sys.argv[2:5], int(sys.argv[5]), sys.argv[6] == 'moved')
        sys.exit()
    if sys.argv[1] == 'joint':
        joint(sys.argv[2])
        sys.exit()
    data, run, out = sys.argv[1:4]
    import programs41
    print(programs41.text(), flush=True)
    bad = 0
    for name in ('same', 'moved'):
        me = [sys.executable, '-B', '-s', __file__]
        ps = [subprocess.Popen(me + ['one', data, run, out + '/' + name, str(s), name], env=ONE) for s in SEEDS]
        assert [p.wait() for p in ps] == [0] * 3
        assert subprocess.run(me + ['joint', out + '/' + name], env=ONE).returncode == 0
        bad += compare(run, out + '/' + name, name == 'same')
    print('failed=%d' % bad)
    sys.exit(bool(bad))
