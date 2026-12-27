"""Section 3 of note 7d7475b5 (research 11, 2026-12-25; 241 only): two more numbers for 乙.  事后描述，非登记结果.

Per window and seed, the max-displacement action = 乙's second representative (deep_02 72d391a8 greedy: reps start at
S0, the second is the action farthest from S0 in the 30-frame Top-1 distance, first index on ties; a window whose menu is
S0 alone has no second representative, gain 0).  Gain g = e(S0) - e(a), e = the stored Top-1 error, as in 乙.
  1. g WITHOUT the floor: mean over replaceable windows and over all windows, window x seed equal weight (pooled over the
     three seeds; per seed also), the denominators of the 乙 table
  2. the share of window x seed with g > 0, same two supports
Property: per window and seed max(0, g) equals the 乙 table row's ubp<j>_2, and the floored mean equals the 乙 table's
k = 2 ub_rep_mean (B_UB line of that run's merge output) for both supports, pooled and per seed.
Must fail: substituting the third representative (gain 0 when the menu has fewer than three actions) breaks the equality
of the pooled floored means, both supports.
Inputs: the ledgers and stored errors of 乙 (deep_02 readers; DenseTNT the B ledger reader of deep_dt_b_02.py dfe7f157,
the ledger the first read scored).  乙 table: NDPNet, AutoBot, Wayformer <W>/out/<model>/chunk_*.tsv and
<W>/admin/merge_<Model>.txt (deepen run of 12-25); DenseTNT <W>/sec2/dtb02/out/densetnt/chunk_*_of_8.tsv and
merge_densetnt.txt (section 2 rerun).  DenseTNT: every number goes to <O>/densetnt/ files (0600); stdout gets digests and
byte counts.  Reads no truth, label or annotation file; the CL1156 DenseTNT stream folder is refused.
usage: python -I -B deep_sec3_01.py selftest <W> | part <W> <O> <model> <k> <K> | sum <W> <O> <model> <K>"""
import csv
import hashlib
import importlib.util
import os
import sys

import numpy as np

SEEDS = ('20261006', '20261007', '20261008')
MODELS = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')
DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
DTB_SHA = 'dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9'
A_ROOT = '/home/thsxw/womd_recv_v1/densetnt'
D = None
B = None


def load(path, want, name):
    with open(path, 'rb') as f:
        b = f.read()
    if hashlib.sha256(b).hexdigest() != want:
        raise SystemExit('STOP digest ' + name)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def need(v, msg):
    if not v:
        raise D.Stop(msg)


def greedy3(P):
    """deep_02.greedy limited to three reps (its first three reps; the loop is incremental)."""
    keep = D.MAXK
    D.MAXK = 3
    try:
        return D.greedy(P)[0]
    finally:
        D.MAXK = keep


def gains(P, e):
    g = float(e[0]) - np.asarray(e, dtype=np.float64)
    g[0] = 0.0
    reps = greedy3(P)
    r2 = reps[1] if len(reps) > 1 else 0
    r3 = reps[2] if len(reps) > 2 else 0
    return len(reps), r2, float(g[r2]), r3, float(g[r3])


def selftest_s3():
    rng = np.random.default_rng(23)
    res = []
    ok_prefix = ok_eq = True
    differs = 0
    for t in range(40):
        A = int(rng.integers(1, 40))
        P = rng.normal(size=(A, 30, 2))
        if A > 3 and t % 5 == 0:
            P[2] = P[1]
        e = rng.uniform(0, 3000, size=A)
        full = D.greedy(P)[0]
        n, r2, g2, r3, g3 = gains(P, e)
        ok_prefix &= full[:3] == greedy3(P)
        b = D.window_b(P, e, ['S0'] + ['R'] * (A - 1))
        ok_eq &= max(0.0, g2) == b['ubrep'][D.KS.index(2)]
        differs += int(max(0.0, g3) != max(0.0, g2))
    res.append(('S1 three-rep greedy equals the first three reps of the full greedy', ok_prefix, None))
    res.append(('S2 floored gain of the second rep equals window_b UB_rep(2) exactly', ok_eq, None))
    res.append(('S3 must fail: the third rep differs from UB_rep(2) on synthetic windows', differs > 0, differs))
    return res


def old_dir(W, model):
    if model == 'DenseTNT':
        return os.path.join(W, 'sec2', 'dtb02', 'out', 'densetnt'), 8
    return os.path.join(W, 'out', model.lower()), (4 if model == 'Wayformer' else 8)


def old_ub2(W, model):
    d, K = old_dir(W, model)
    out = {}
    for k in range(K):
        with open(os.path.join(d, 'chunk_%d_of_%d.tsv' % (k, K)), encoding='utf-8') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                out[int(r['z'])] = [r['ubp%d_2' % j] for j in range(3)]
    need(sorted(out) == list(range(len(out))) and len(out) == 5858, '乙 table rows')
    return out


def table_k2(W, model):
    if model == 'DenseTNT':
        p = os.path.join(W, 'sec2', 'dtb02', 'out', 'densetnt', 'merge_densetnt.txt')
    else:
        p = os.path.join(W, 'admin', 'merge_%s.txt' % model)
    t = {}
    with open(p, encoding='utf-8') as f:
        for line in f:
            x = line.split()
            if len(x) >= 6 and x[0] == 'B_UB' and x[1] == model and x[4] == 'k=2':
                need(x[5].startswith('ub_rep_mean='), 'B_UB format')
                t[(x[2], x[3])] = float(x[5].split('=', 1)[1])
    need(len(t) == 8, '乙 table k=2 lines')
    return t


def reader(model, seed, cfg, canon, mine):
    if model == 'DenseTNT':
        return B.b_reader(model, seed, cfg, canon, mine)
    if model == 'NDPNet':
        return D.t1_reader(model, seed, cfg, canon, mine)
    if model == 'AutoBot':
        return D.ab_reader(seed, cfg, canon, mine)
    return D.wf_reader(seed, cfg, canon, mine)


def part(W, O, model, k, K, cfg):
    canon = D.canonical(cfg)
    repl = [D.align(r, canon) for r in D.seed_recs(model, cfg)][0].repl
    mine = set(range(k, len(canon), K))
    old = old_ub2(W, model)
    readers = [reader(model, s, cfg, canon, mine) for s in SEEDS]
    od = os.path.join(O, model.lower())
    os.makedirs(od, mode=0o700, exist_ok=True)
    p = os.path.join(od, 's3_%d_of_%d.tsv' % (k, K))
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    nwin = mism = 0
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        f.write('\t'.join(('z', 'repl', 'j', 'A', 'reps', 'rep2', 'g2', 'rep3', 'g3')) + '\n')
        for items in zip(*readers):
            need(len({it[0] for it in items}) == 1, 'seed readers out of step')
            z = items[0][0]
            for j, (_, kinds, keys, P, e, H) in enumerate(items):
                n, r2, g2, r3, g3 = gains(P, e)
                mism += int(max(0.0, g2) != float(old[z][j]))
                f.write('\t'.join(D.fmt(v) for v in (z, int(repl[z]), j, len(P), n, r2, g2, r3, g3)) + '\n')
            nwin += 1
    need(nwin == len(mine), 'chunk window count')
    need(mism == 0, 'floored gain of the second rep differs from the 乙 table row')
    print('PART done', model, k, K, flush=True)
    return 0


def summ(W, O, model, K):
    rows = []
    for k in range(K):
        with open(os.path.join(O, model.lower(), 's3_%d_of_%d.tsv' % (k, K)), encoding='utf-8') as f:
            rows += [(int(r['z']), int(r['j']), r['repl'] == '1', float(r['g2']), float(r['g3']))
                     for r in csv.DictReader(f, delimiter='\t')]
    rows.sort(key=lambda r: (r[0], r[1]))
    need([(r[0], r[1]) for r in rows] == [(z, j) for z in range(5858) for j in range(3)], 's3 rows')
    tab = table_k2(W, model)
    sink = D.Sink(O, 's3_sum_' + model.lower())
    eq_bad = mf_bad = 0
    for sup in ('all', 'repl'):
        for seed in list(SEEDS) + ['pooled']:
            sel = [r for r in rows if (sup == 'all' or r[2]) and (seed == 'pooled' or r[1] == SEEDS.index(seed))]
            g2 = np.array([r[3] for r in sel])
            g3 = np.array([r[4] for r in sel])
            fl = float(np.mean([max(0.0, x) for x in g2]))
            f3 = float(np.mean([max(0.0, x) for x in g3]))
            t = tab[(sup, seed)]
            eq = abs(fl - t) <= 1e-9 * max(1.0, abs(t))
            eq3 = abs(f3 - t) <= 1e-9 * max(1.0, abs(t))
            eq_bad += int(not eq)
            if seed == 'pooled':
                mf_bad += int(eq3)
            sink.put(model, 'S3 %s %s %s n=%d gain_mean_unfloored=%s share_gain_pos=%s floored_mean=%s table_k2=%s '
                            'equal=%s third_floored=%s third_equal=%s (事后描述，非登记结果)' % (
                                model, sup, seed, len(sel), D.fmt(g2.mean()), D.fmt(float((g2 > 0).mean())),
                                D.fmt(fl), D.fmt(t), 'yes' if eq else 'no', D.fmt(f3), 'yes' if eq3 else 'no'))
    sink.close()
    print('SUM', model, 'checks', 'passed' if eq_bad == 0 and mf_bad == 0 else 'failed', flush=True)
    need(eq_bad == 0, 'floored mean differs from the 乙 table k=2')
    need(mf_bad == 0, 'must-fail: the third representative kept the equality')
    return 0


def guard(W, O, cfg):
    sep = os.sep
    pre = [os.path.abspath(O) + sep] + [os.path.abspath(p) + sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    pre += [sep + 'proc' + sep, sep + 'dev' + sep, sep + 'sys' + sep, os.path.abspath(cfg['T1_CODE']) + sep,
            os.path.join(cfg['T1_STREAMS'], 'ndpnet') + sep, B.DT_ROOT + '/code/', B.B_ROOT + '/',
            os.path.join(W, 'out') + sep, os.path.join(W, 'sec2', 'dtb02', 'out', 'densetnt') + sep]
    pre += [os.path.abspath(c['dir']) + sep for c in cfg['AUTOBOT'].values()]
    pre += [os.path.abspath(d) + sep for d in cfg['WF_LEDGERS'].values()]
    files = {os.path.abspath(cfg['WF_F']), B.CLOSE_PATH}
    files |= {os.path.join(W, 'admin', 'merge_%s.txt' % m) for m in MODELS if m != 'DenseTNT'}
    files |= {os.path.abspath(os.path.join(cfg['T1_INPUTS'], p)) for p in (
        'inputs/windows.jsonl', 'inputs/indexes/cache/WINDOWS.jsonl', 'k31_a.jsonl')}
    for root in (cfg['NDP_ROOT'], cfg['DT_ROOT']):
        for s in SEEDS:
            files |= {os.path.abspath(os.path.join(root, 'restricted', s, x)) for x in ('actions.jsonl', 'seed.json')}
    for s in SEEDS:
        files |= {os.path.abspath(p) for p in D.ab_files(cfg['AB_ROOT'], s)}
        files.add(os.path.abspath(D.wf_path(cfg['WF_ROOT'], s)))
    pre = tuple(pre)
    opened = set()
    words = D.TRUTH_WORDS

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if any(w in ap.lower() for w in words):
            raise PermissionError('guard refused a truth-word path')
        if ap.startswith(A_ROOT + sep):
            raise PermissionError('guard refused the CL1156 stream folder')
        if ap in files or ap.startswith(pre):
            opened.add(ap)
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)
    return opened


def main(argv):
    global D, B
    mode, W = argv[0], os.path.abspath(argv[1])
    D = load(os.path.join(W, 'deep_02.py'), DEEP_SHA, 'deep02')
    B = load(os.path.join(W, 'sec2', 'deep_dt_b_02.py'), DTB_SHA, 'deepdtb02')
    B.D = D
    with open(os.path.abspath(__file__), 'rb') as f:
        me = hashlib.sha256(f.read()).hexdigest()
    print('PROGRAM', os.path.basename(__file__), me, 'deep_02', DEEP_SHA, 'deep_dt_b_02', DTB_SHA, 'numpy',
          np.__version__, 'python', sys.version.split()[0], flush=True)
    res = D.selftest() + B.selftest_prop() + selftest_s3()
    bad = [r for r in res if not r[1]]
    for name, ok, info in bad:
        print('SELFTEST FAIL', name, repr(info)[:160], flush=True)
    if bad:
        print('STOP selftest')
        return 3
    print('SELFTEST %d/%d PASS' % (len(res), len(res)), flush=True)
    if mode == 'selftest':
        return 0
    cfg = dict(D.CFG)
    O = os.path.abspath(argv[2])
    need(os.path.isdir(O) and (os.stat(O).st_mode & 0o077) == 0, 'out folder 0700')
    model = argv[3]
    need(model in MODELS, 'model')
    opened = guard(W, O, cfg)
    for probe in ('/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__', '/home/thsxw/__deep_probe_not_named__',
                  A_ROOT + '/densetnt_20261006_manifest.json'):
        try:
            open(probe, 'rb')
            print('STOP probe accepted')
            return 6
        except PermissionError:
            print('PROBE refused', flush=True)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    if mode == 'part':
        if model == 'DenseTNT':
            B.LEDGERS = B.read_close()
        rc = part(W, O, model, int(argv[4]), int(argv[5]), cfg)
    elif mode == 'sum':
        rc = summ(W, O, model, int(argv[4]))
    else:
        print('STOP mode')
        return 2
    print('OPEN_CHECK opened=%d truth_word_paths=%d cl1156=%d' % (
        len(opened), sum(1 for p in opened if any(w in p.lower() for w in D.TRUTH_WORDS)),
        sum(1 for p in opened if p.startswith(A_ROOT + os.sep))), flush=True)
    return rc


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except SystemExit:
        raise
    except Exception as e:
        if D is not None and isinstance(e, D.Stop):
            print('STOP', str(e)[:300], flush=True)
            sys.exit(4)
        print('ERROR', type(e).__name__, str(e)[:200], flush=True)
        sys.exit(1)
