#!/bin/bash
# NDPNet T1 label-free duplicate count for the CL176 tie rule (统筹 12-25 item 1). Read-only, counts only.
# Opens the three NDPNet ledgers, their manifests, LANDED_CL1169.json and the cl1137 window inputs.
# The T1 root is opened only for its code directory; restricted files and labels are refused by an audit hook.
set -u
ROOT=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
CODE=$ROOT/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "$(date '+%F %T') DUP start"
echo "LOAD $(cat /proc/loadavg)"
sha256sum "$CODE/r9_input.py" "$CODE/primitives.py"
taskset -c 8,11,15-18,21,22 nice -n 10 "$PY" -I -B - "$CODE" <<'PYEOF'
"""Counts, in each window with outside candidates, swap actions whose stored Top-1 trajectory is bit-identical.
The CL176 swap gain of an action is J(S0) - J(action), J = ADE of the stored Top-1 trajectory (reader_r2.py
score_prepared), so bit-identical Top-1 trajectories give bit-identical gains whatever the label is."""
import sys, os, hashlib, time

ROOT = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'
BUCKETS = ((2, 2), (3, 5), (6, 10), (11, 31), (32, 100), (101, 10 ** 9))
KEYS = ('eq_s0', 'g_any', 'p_any', 'g', 'p', 'col', 'row', 'mixed')


def count_window(rows, n, L):
    """rows: physical-order list of (key, xy, scores, top). Counts within the n*L swap block only."""
    if tuple(rows[0][0]) != ('S0', -1, -1):
        raise ValueError('S0 first')
    R = rows[1 + n:1 + n + n * L]
    want = [('R', i, j) for i in range(1, n + 1) for j in range(L)]
    if [tuple(k) for k, _, _, _ in R] != want:
        raise ValueError('swap block order')
    s0 = rows[0][1][rows[0][3]].tobytes()
    groups = {}
    for p, (k, xy, sc, top) in enumerate(R):
        groups.setdefault(xy[top].tobytes(), []).append(p)
    out = dict.fromkeys(KEYS, 0)
    out['gmax'] = 0
    for b, ps in groups.items():
        if b == s0:
            out['eq_s0'] += len(ps)
        if len(ps) < 2:
            continue
        out['g_any'] += 1
        out['p_any'] += len(ps)
        if b == s0:
            continue
        out['g'] += 1
        out['p'] += len(ps)
        out['gmax'] = max(out['gmax'], len(ps))
        slots = {q // L for q in ps}
        cands = {q % L for q in ps}
        if len(cands) == 1:
            out['col'] += 1
        elif len(slots) == 1:
            out['row'] += 1
        else:
            out['mixed'] += 1
    return out


def selftest(break_one=False):
    import numpy as np
    rng = np.random.default_rng(7)
    n, L = 3, 2

    def traj():
        return rng.normal(size=(30, 2))

    def window(top_of, plan, s0top=0):
        """plan: dict position -> trajectory used at the stored top mode; other modes random."""
        A = traj()
        xy0 = rng.normal(size=(6, 30, 2))
        xy0[s0top] = A
        rows = [(('S0', -1, -1), xy0, None, s0top)]
        rows += [(('D', i, -1), rng.normal(size=(6, 30, 2)), None, 0) for i in range(1, n + 1)]
        p = 0
        for i in range(1, n + 1):
            for j in range(L):
                xy = rng.normal(size=(6, 30, 2))
                t = top_of.get(p, 0)
                xy[t] = plan[p](A) if p in plan else traj()
                rows.append((('R', i, j), xy, None, t))
                p += 1
        rows += [(('O', i, -1), rng.normal(size=(6, 30, 2)), None, 0) for i in range(1, n + 1)]
        return rows

    B, C, E = traj(), traj(), traj()
    same = lambda T: (lambda A: T.copy())
    s0 = lambda A: A.copy()
    cases = [
        ('distinct', window({}, {}), dict(eq_s0=0, g_any=0, p_any=0, g=0, p=0, col=0, row=0, mixed=0, gmax=0)),
        ('column', window({}, {1: same(B), 3: same(B)}), dict(g=1, p=2, col=1, row=0, mixed=0, gmax=2)),
        ('row', window({}, {4: same(C), 5: same(C)}), dict(g=1, p=2, col=0, row=1, mixed=0, gmax=2)),
        ('equal_S0', window({}, {0: s0, 2: s0, 5: s0}), dict(eq_s0=3, g_any=1, p_any=3, g=0, p=0)),
        ('single_S0', window({}, {4: s0}), dict(eq_s0=1, g_any=0, g=0)),
        ('mixed', window({}, {0: same(E), 3: same(E), 4: same(E)}), dict(g=1, p=3, mixed=1, gmax=3)),
        ('top_mode_only', window({2: 3, 3: 1}, {2: same(B), 3: same(B)}), dict(g=1, p=2, col=0, row=1, mixed=0)),
        ('other_modes_ignored', window({0: 0, 1: 0}, {}), dict(g=0, p=0)),
    ]
    # other_modes_ignored: make a non-top mode identical across two positions; it must not count.
    rows = cases[-1][1]
    rows[1 + n + 0][1][4] = B
    rows[1 + n + 1][1][4] = B
    res = []
    for k, (name, rows, exp) in enumerate(cases):
        if break_one and k == 1:
            exp = dict(exp, col=0)
        got = count_window(rows, n, L)
        bad = {x: (got[x], v) for x, v in exp.items() if got[x] != v}
        res.append((name, not bad, bad))
    bad_rows = window({}, {})
    bad_rows[1 + n], bad_rows[2 + n] = bad_rows[2 + n], bad_rows[1 + n]
    try:
        count_window(bad_rows, n, L)
        res.append(('order_refused', False, 'no error'))
    except ValueError as e:
        res.append(('order_refused', str(e) == 'swap block order', str(e)))
    return res


def report_selftest(res):
    for name, ok, info in res:
        print('SELFTEST', name, 'PASS' if ok else 'FAIL', '' if ok else info)
    return all(ok for _, ok, _ in res)


def sha_file(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def main(code):
    if not report_selftest(selftest()):
        print('SELFTEST_RESULT FAIL')
        return 3
    print('SELFTEST_RESULT PASS')
    opened = []
    allowed = (code + '/', sys.prefix + '/', sys.base_prefix + '/')

    def hook(event, args):
        if event != 'open' or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if ('restricted' in ap or 'C_TRAIN' in ap or 'densetnt' in ap.lower()
                or (ap.startswith(ROOT + '/') and not ap.startswith(code + '/'))):
            raise PermissionError('guard refused an open')
        if not ap.startswith(allowed):
            opened.append(ap)

    sys.addaudithook(hook)
    sys.path.insert(0, code)
    import numpy as np
    import resource
    import r9_input as A
    import primitives as P
    print('CODE r9_input', sha_file(A.__file__), 'primitives', sha_file(P.__file__), 'numpy', np.__version__)
    menu, ordered = A.roster(A.H / 'inputs/windows.jsonl', A.H / 'inputs/indexes/cache/WINDOWS.jsonl',
                             A.H / 'k31_a.jsonl', True)
    union = set()
    for seed in A.SEEDS:
        t = time.perf_counter()
        st, pin = A.real_stream('NDPNet', seed)
        tot = dict.fromkeys(KEYS, 0)
        w = dict(L=0, swaps=0, dup_any=0, dup=0, dup_L1=0, dup_L2=0, eq_s0=0, gmax=0, pmax=0)
        hist = [0] * len(BUCKETS)
        for m in ordered:
            L = len(m['outside'])
            if not L:
                continue
            n = len(m['slots']) - 1
            c = count_window(st.window(m), n, L)
            w['L'] += 1
            w['swaps'] += n * L
            for x in KEYS:
                tot[x] += c[x]
            w['eq_s0'] += bool(c['eq_s0'])
            w['dup_any'] += bool(c['g_any'])
            if c['g']:
                union.add(m['id'])
                w['dup'] += 1
                w['dup_L1' if L == 1 else 'dup_L2'] += 1
                w['gmax'] = max(w['gmax'], c['gmax'])
                w['pmax'] = max(w['pmax'], c['p'])
                for b, (lo, hi) in enumerate(BUCKETS):
                    if lo <= c['p'] <= hi:
                        hist[b] += 1
        print('SEED', seed, 'windows_with_L', w['L'], 'swap_positions', w['swaps'])
        print('SEED', seed, 'windows_any_duplicate', w['dup_any'], 'groups', tot['g_any'], 'positions', tot['p_any'])
        print('SEED', seed, 'windows_duplicate_not_S0', w['dup'], 'L1', w['dup_L1'], 'L2plus', w['dup_L2'],
              'groups', tot['g'], 'positions', tot['p'], 'largest_group', w['gmax'], 'most_positions_in_a_window', w['pmax'])
        print('SEED', seed, 'group_kinds_not_S0 column', tot['col'], 'row', tot['row'], 'mixed', tot['mixed'])
        print('SEED', seed, 'windows_by_positions_not_S0',
              ' '.join('%d-%s:%d' % (lo, 'up' if hi > 10 ** 6 else hi, h) for (lo, hi), h in zip(BUCKETS, hist)))
        print('SEED', seed, 'windows_with_a_swap_equal_to_S0', w['eq_s0'], 'positions', tot['eq_s0'])
        print('SEED', seed, 'seconds', round(time.perf_counter() - t, 1),
              'rss_KiB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)
    print('UNION windows_duplicate_not_S0_in_any_seed', len(union))
    print('OPENED', sorted(set(opened)))
    return 0


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] in ('selftest', 'selftest-break'):
        ok = report_selftest(selftest(sys.argv[1] == 'selftest-break'))
        print('SELFTEST_RESULT', 'PASS' if ok else 'FAIL')
        sys.exit(0 if ok else 3)
    try:
        sys.exit(main(os.path.abspath(sys.argv[1])))
    except Exception as e:
        print('ERROR', type(e).__name__, str(e)[:200])
        sys.exit(1)
PYEOF
echo "rc=$?"
echo "$(date '+%F %T') DUP end"
