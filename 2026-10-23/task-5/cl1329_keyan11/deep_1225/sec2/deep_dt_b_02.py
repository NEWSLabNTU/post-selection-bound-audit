"""Section 2 of note 7d7475b5 (research 11, 2026-12-25; 241 only): DenseTNT 乙 and 丙 on the ledger the first read scored.

Why: the DenseTNT first read (DenseTNT-CL1330-T1-a01) took its DenseTNT stream from the bridge binding
(main_candidate_CL1318.py line 93 -> bridge/reader.py DenseBinding.real_stream -> verified_stream, root
/home/thsxw/womd_recv_v1/densetnt_b_*, bridge/transfer.py lines 127-133); its configuration takes the ledgers of the B4
close (pair24.py line 138; ident(close) = activation24.CLOSE, pair24.py line 132).  deep_02 (72d391a8) and deep_diag_01
read the CL1156 stream in /home/thsxw/womd_recv_v1/densetnt through r9_input.real_stream('DenseTNT').  This program reads
the B ledger, with the per-window checks of the first read's reader (DT tree r9_input.py f1f19dbf Stream.window: span,
ordinals, finiteness, top = first maximum, window bytes digest and key digest from the bound window index), and runs
deep_02's own 乙 and 丙 code on it (deep_02 loaded by digest; only its DenseTNT reader is replaced).

Modes (W = /home/thsxw/cl1329_deep_1225, holding deep_02.py; O = an existing empty 0700 output folder)
  selftest <W>            deep_02's selftest and the property counter's synthetic checks
  bind <W> <O>            identity chain only (digests, no model output): B4 close record file digest and its body
                          identity = CLOSE; per seed the B manifest digest = the close's manifest_sha, the manifest's
                          stream / index / footer digests, sizes, checkpoint and source attempt; the window index digest
  led <W> <O> <k> <K>     deep_02 led_part('DenseTNT') on the B ledger, windows z % K == k.  In the same pass, per action
                          other than O: the note's property (for every two modes p < q, |mode_ade[p] - mode_ade[q]| <=
                          1000 * mean over the 30 frames of ||xy_p - xy_q|| + 1e-3 mm), stream top = record top1, and
                          action_ade = mode_ade[top1] (1e-8 mm).  Must fail, once per chunk: in the first action whose
                          largest error gap exceeds 1e-3 mm, copying mode q's trajectory onto mode p raises the count.
                          Counts -> O/densetnt/prop_<k>_of_<K>.json (0600)
  propsum <W> <O> <K>     sums the K property files -> O/densetnt/prop_all.json; STOP unless 0 violations, 0 top
                          differences, 0 self-consistency differences, all windows, and the must-fail case in every chunk
  merge <W> <O> <K>       deep_02 merge_part('DenseTNT') (its checks unchanged)
Exit: 0 checks passed; 4 a check stopped (reason on the last line); 1 error.  Every DenseTNT value goes to a 0600 file
under O/densetnt; the caller sends stdout and stderr to 0600 files.  Reads no truth, label or annotation file.
Version 02 (2026-12-25): the B source anchor's attempt is checked per seed against the names in the B3 intake records
(06 DT-B1-CL1307-a01, 07 DT-B1-CL1322-07-a01, 08 DT-B1-CL1322-08-a01); version 01 required the 06 name for every seed and
stopped at seed 07 in bind (ssh #12124), before any model output was read.
usage: python -I -B deep_dt_b_02.py selftest <W> | bind <W> <O> | led <W> <O> <k> <K> | propsum <W> <O> <K> |
       merge <W> <O> <K>"""
import hashlib
import importlib.util
import json
import math
import os
import sys
from pathlib import Path

import numpy as np

SEEDS = ('20261006', '20261007', '20261008')
DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
DT_ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
DT_CODE = DT_ROOT + '/code/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
R9_SHA = 'f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1'
PRIM_SHA = 'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb'
B_ROOT = '/home/thsxw/womd_recv_v1/densetnt_b_cl1308'
A_ROOT = '/home/thsxw/womd_recv_v1/densetnt'
CLOSE_PATH = '/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B4/0-B4-close'
CLOSE_FILE_SHA = 'c2804f067504e5df5472bc87fc8d2aeed1e9551038a8a0257b1e645f9643aae5'
CLOSE_IDENT = '833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44'
WEIGHTS = {'20261006': '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce',
           '20261007': '9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156',
           '20261008': '205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d'}
B1_ATTEMPT = {'20261006': 'DT-B1-CL1307-a01', '20261007': 'DT-B1-CL1322-07-a01', '20261008': 'DT-B1-CL1322-08-a01'}
N, ROWB, NWIN = 3299254, 2933, 5858
SIZE = N * ROWB
TOL = 1e-3
D = None
LEDGERS = None
PROP = {}
MUST = {'done': False, 'detected': False, 'gap_over_tol': False}


def load_deep(W):
    p = os.path.join(W, 'deep_02.py')
    with open(p, 'rb') as f:
        b = f.read()
    if hashlib.sha256(b).hexdigest() != DEEP_SHA:
        raise SystemExit('STOP deep_02 digest')
    spec = importlib.util.spec_from_file_location('deep02', p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules['deep02'] = mod
    spec.loader.exec_module(mod)
    return mod


def need(v, msg):
    if not v:
        raise D.Stop(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def ident(x):
    """profile13.ident of the DT tree."""
    return sha(json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False).encode())


def read_bytes(p):
    with open(p, 'rb') as f:
        return f.read()


def names(seed):
    p = 'densetnt_' + seed
    return p + '_first30.bin', p + '_windows.jsonl', p + '_manifest.json'


# ------------------------------------------------------------------------------------------------ property
def prop_action(xy, ma):
    """(number of mode pairs p < q with |ma_p - ma_q| > d(p, q) + TOL, largest excess in mm)."""
    dist = 1000.0 * np.sqrt(((xy[:, None] - xy[None]) ** 2).sum(-1)).mean(-1)
    gap = np.abs(ma[:, None] - ma[None])
    iu = np.triu_indices(len(ma), 1)
    ex = (gap - dist)[iu]
    return int((ex > TOL).sum()), float(ex.max())


def mustfail(xy, ma):
    """Copy the trajectory of q onto p for the pair with the largest error gap; the count must rise."""
    gap = np.abs(ma[:, None] - ma[None])
    p, q = np.unravel_index(int(np.argmax(gap)), gap.shape)
    if gap[p, q] <= TOL:
        return None
    before = prop_action(xy, ma)[0]
    xy2 = xy.copy()
    xy2[p] = xy2[q]
    return prop_action(xy2, ma)[0] > before


def selftest_prop():
    rng = np.random.default_rng(11)
    res = []
    xy = rng.normal(size=(6, 30, 2))
    gt = rng.normal(size=(30, 2))
    ma = 1000.0 * np.sqrt(((xy - gt) ** 2).sum(-1)).mean(-1)
    res.append(('P1 errors computed on the trajectories: no violation', prop_action(xy, ma)[0] == 0,
                prop_action(xy, ma)))
    res.append(('P2 must fail: a copied trajectory with unchanged errors is detected', mustfail(xy, ma) is True,
                mustfail(xy, ma)))
    xy3 = xy + rng.normal(scale=0.5, size=xy.shape)
    res.append(('P3 must fail: errors from other trajectories give a violation', prop_action(xy3 * 0.01, ma)[0] > 0,
                prop_action(xy3 * 0.01, ma)))
    many = 0
    for _ in range(200):
        x = rng.normal(size=(6, 30, 2)) * rng.uniform(0.01, 5)
        g = rng.normal(size=(30, 2))
        many += prop_action(x, 1000.0 * np.sqrt(((x - g) ** 2).sum(-1)).mean(-1))[0]
    res.append(('P4 200 random actions on their own trajectories: 0 violations', many == 0, many))
    return res


# ------------------------------------------------------------------------------------------------ B ledger
def r9():
    if DT_CODE not in sys.path:
        sys.path.insert(0, DT_CODE)
    import r9_input as A
    need(os.path.dirname(os.path.abspath(A.__file__)) == DT_CODE, 'DT reader path')
    need(sha(read_bytes(A.__file__)) == R9_SHA and sha(read_bytes(A.r.__file__)) == PRIM_SHA, 'DT reader digests')
    return A


def read_close():
    b = read_bytes(CLOSE_PATH)
    need(sha(b) == CLOSE_FILE_SHA, 'B4 close file digest')
    x = json.loads(b)
    need(x['step'] == 'B4-close' and x['seed'] == 0, 'B4 close record')
    need(x['hash'] == ident(x['body']) == CLOSE_IDENT, 'B4 close body identity')
    L = x['body']['ledgers']
    need(sorted(L) == list(SEEDS), 'B4 close seeds')
    return L


def b_stream(seed):
    A = r9()
    e = LEDGERS[seed]
    f, ix, mf = names(seed)
    need(e['file'] == B_ROOT + '/' + f and e['manifest'] == mf and e['checkpoint'] == WEIGHTS[seed], 'close entry')
    mb = read_bytes(os.path.join(B_ROOT, mf))
    need(sha(mb) == e['manifest_sha'], 'B manifest digest')
    meta = json.loads(mb)
    need((meta['model'], meta['seed'], meta['file']) == ('densetnt', int(seed), f), 'B manifest identity')
    need(meta['stream_sha256'] == e['payload'] and meta['index_sha256'] == e['index_sha']
         and meta['footer_sha256'] == e['footer_sha'], 'B manifest digests against the close')
    need((meta['bytes'], meta['rows'], meta['windows'], meta['row_bytes']) == (SIZE, N, NWIN, ROWB), 'B sizes')
    need(meta['source']['checkpoint_sha256'] == WEIGHTS[seed] and meta['source']['attempt'] == B1_ATTEMPT[seed],
         'B source anchor')
    path = Path(B_ROOT) / f
    need(path.stat().st_size == SIZE, 'B file size')
    ib = read_bytes(os.path.join(B_ROOT, ix))
    need(sha(ib) == e['index_sha'], 'B window index digest')
    wins, pos = [], 0
    for line in ib.splitlines():
        z = json.loads(line)
        need(z['start'] == pos, 'B index span')
        wins.append((z['window_id'], z['start'], z['rows'], z['key_sha256'], z['bytes_sha256']))
        pos += z['rows']
    need(len(wins) == NWIN and pos == N, 'B index size')
    return A.Stream('DenseTNT', int(seed), path, WEIGHTS[seed], wins), e, sha(mb)


def b_reader(model, seed, cfg, canon, mine):
    """deep_02.t1_reader for DenseTNT on the B ledger, plus the property counts of the note."""
    need(model == 'DenseTNT', 'B reader model')
    A = r9()
    if getattr(b_reader, 'menu', None) is None:
        b_reader.menu = A.roster(A.H / 'inputs/windows.jsonl', A.H / 'inputs/indexes/cache/WINDOWS.jsonl',
                                 A.H / 'k31_a.jsonl', True)[0]
    menu = b_reader.menu
    need(set(menu) == set(canon), 'T1 roster set')
    st, _, _ = b_stream(seed)
    c = PROP.setdefault(seed, dict(windows=0, windows_viol=0, actions=0, actions_viol=0, mode_pairs=0, pairs_viol=0,
                                   max_excess_mm=None, topdiff=0, selfcons=0))
    with open(os.path.join(cfg['DT_ROOT'], 'restricted', seed, 'actions.jsonl'), 'rb') as f:
        for z, line in enumerate(f):
            if z not in mine:
                continue
            d = json.loads(line)
            need(d['id'] == canon[z], 'T1 window order')
            m = menu[d['id']]
            amap = {tuple(a): float(v) for a, v in zip(d['actions'], d['action_ade'])}
            ridx = {tuple(a): i for i, a in enumerate(d['actions'])}
            keep = [x for x in st.window(m) if x[0][0] != 'O']
            keys = [tuple(x[0]) for x in keep]
            need(len(keys) == sum(1 for a in d['actions'] if a[0] != 'O') and all(k in amap for k in keys),
                 'T1 ledger keys against actions.jsonl')
            wv = 0
            for x, k in zip(keep, keys):
                i = ridx[k]
                xy = np.asarray(x[1], dtype=np.float64)
                ma = np.asarray(d['mode_ade'][i], dtype=np.float64)
                need(xy.shape == (6, 30, 2) and ma.shape == (6,), 'shapes')
                t1 = int(d['top1'][i])
                v, mx = prop_action(xy, ma)
                c['actions'] += 1
                c['mode_pairs'] += 15
                c['pairs_viol'] += v
                c['actions_viol'] += int(v > 0)
                c['max_excess_mm'] = mx if c['max_excess_mm'] is None else max(c['max_excess_mm'], mx)
                c['topdiff'] += int(int(x[3]) != t1)
                c['selfcons'] += int(abs(float(ma[t1]) - float(d['action_ade'][i])) > 1e-8)
                wv += v
                if not MUST['done']:
                    r = mustfail(xy, ma)
                    if r is not None:
                        MUST.update(done=True, detected=bool(r), gap_over_tol=True)
            c['windows'] += 1
            c['windows_viol'] += int(wv > 0)
            P = np.stack([np.asarray(x[1], dtype=np.float64)[x[3]] for x in keep])
            e = np.array([amap[k] for k in keys])
            l, n = len(d['outside']), len(d['slots']) - 1
            v = d['action_ade']
            H = max(0.0, float(v[0]) - min(float(x) for x in v[1 + n:1 + n + n * l])) if l else 0.0
            yield z, [k[0] for k in keys], keys, P, e, H


def write_dt(out, name, obj):
    d = os.path.join(out, 'densetnt')
    os.makedirs(d, mode=0o700, exist_ok=True)
    b = (json.dumps(obj, sort_keys=True, allow_nan=False) + '\n').encode('utf-8')
    fd = os.open(os.path.join(d, name), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(b)
    print('DT_FILE', name, len(b), sha(b), flush=True)


def prop_sum(out, K):
    tot, must = {}, []
    for k in range(K):
        with open(os.path.join(out, 'densetnt', 'prop_%d_of_%d.json' % (k, K)), encoding='utf-8') as f:
            x = json.load(f)
        need((x['k'], x['K']) == (k, K) and sorted(x['seeds']) == list(SEEDS), 'property file %d' % k)
        must.append(x['mustfail'])
        for s, c in x['seeds'].items():
            t = tot.setdefault(s, dict(windows=0, windows_viol=0, actions=0, actions_viol=0, mode_pairs=0,
                                       pairs_viol=0, max_excess_mm=None, topdiff=0, selfcons=0))
            for key in t:
                if key == 'max_excess_mm':
                    t[key] = c[key] if t[key] is None else max(t[key], c[key])
                else:
                    t[key] += c[key]
    ok = all(t['windows'] == NWIN and t['pairs_viol'] == 0 and t['topdiff'] == 0 and t['selfcons'] == 0
             for t in tot.values()) and len(tot) == 3
    mf = all(m['done'] and m['detected'] for m in must)
    write_dt(out, 'prop_all.json', dict(K=K, seeds=tot, mustfail_every_chunk=mf, property_holds=ok))
    need(mf, 'property must-fail case not detected')
    need(ok, 'property on the B ledger')
    print('PROPSUM checks passed', flush=True)
    return 0


# ------------------------------------------------------------------------------------------------ guard and main
def guard(out, cfg):
    sep = os.sep
    pre = [os.path.abspath(out) + sep] + [os.path.abspath(p) + sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    pre += [sep + 'proc' + sep, sep + 'dev' + sep, sep + 'sys' + sep, DT_ROOT + '/code/', B_ROOT + '/']
    files = {CLOSE_PATH}
    files |= {os.path.join(cfg['T1_INPUTS'], p) for p in ('inputs/windows.jsonl', 'inputs/indexes/cache/WINDOWS.jsonl',
                                                           'k31_a.jsonl')}
    for root in (cfg['NDP_ROOT'], cfg['DT_ROOT']):
        for s in SEEDS:
            files |= {os.path.join(root, 'restricted', s, x) for x in ('actions.jsonl', 'seed.json')}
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
    global D, LEDGERS
    mode, W = argv[0], os.path.abspath(argv[1])
    D = load_deep(W)
    me = sha(read_bytes(os.path.abspath(__file__)))
    print('PROGRAM', os.path.basename(__file__), me, 'deep_02', DEEP_SHA, 'numpy', np.__version__, 'python',
          sys.version.split()[0], flush=True)
    res = D.selftest() + selftest_prop()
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
    need(cfg['DT_ROOT'] == DT_ROOT, 'DT root')
    out = os.path.abspath(argv[2])
    need(os.path.isdir(out) and (os.stat(out).st_mode & 0o077) == 0, 'out folder 0700')
    opened = guard(out, cfg)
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
    if mode in ('bind', 'led'):
        LEDGERS = read_close()
    if mode == 'bind':
        print('BIND close_file', CLOSE_FILE_SHA, 'close_ident', CLOSE_IDENT, flush=True)
        r9()
        for s in SEEDS:
            _, e, msha = b_stream(s)
            print('BIND seed', s, 'payload', e['payload'], 'manifest', msha, 'index', e['index_sha'], 'footer',
                  e['footer_sha'], 'checkpoint', e['checkpoint'], 'file', e['file'], flush=True)
        print('BIND checks passed', flush=True)
        rc = 0
    elif mode == 'led':
        k, K = int(argv[3]), int(argv[4])
        D.t1_reader = b_reader
        try:
            rc = D.led_part('DenseTNT', out, k, K, cfg)
        finally:
            write_dt(out, 'prop_%d_of_%d.json' % (k, K), dict(k=k, K=K, seeds=PROP, mustfail=MUST))
    elif mode == 'propsum':
        rc = prop_sum(out, int(argv[3]))
    elif mode == 'merge':
        rc = D.merge_part('DenseTNT', out, int(argv[3]))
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
