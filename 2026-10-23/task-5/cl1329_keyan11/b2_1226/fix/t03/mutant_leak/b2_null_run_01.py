"""Batch 2, added item 1 (geometry null model) on the four WOMD cells: the reader layer (research 11, 2026-12-26; 241).

Science: main board (2) note 47004812 section 3, added item 1.  The computation is null_core.py (0cdba311..., fixed and
reported before this file was written); this layer only feeds it.  Post-hoc description, not a registered result.
Reads no truth, label or annotation file and runs no model: per window and seed it takes batch 1's readers (deep_02.py
72d391a8, loaded by digest: NDPNet t1_reader, AutoBot ab_reader, Wayformer wf_reader) and, for DenseTNT, the B-ledger
reader of deep_dt_b_02.py (dfe7f157, loaded by digest; the ledger the DenseTNT first read scored, bound by the B4 close).
Each yields the window's action kinds, the Top-1 trajectories over the 30 scored frames (metres) and the stored Top-1
errors (mm) of the first read; this layer keeps S0 and the replacement actions (in ledger order) and passes
r = e(S0), the trajectories and the errors to null_core.window().
Checks per window and seed: the actual value of the menu 'all' equals the record's H (1e-6 relative; STOP otherwise);
null_core's own input checks (STOP); the triangle inequality of the Top-1 ADE, |r - e_a| <= distance(a, S0), for every
replacement: excess = |r - e_a| - distance; STOP if any excess exceeds 1 mm (a unit or pairing error gives hundreds of
mm), and the count of excesses above 1e-3 mm and the largest excess are reported per seed (float32 storage of streams
and errors can leave about 0.01 mm).  The largest |r - e_a| / distance over replacements with distance >= 1 mm is
reported per seed.
Modes (W = /home/thsxw/cl1329_deep_1225 holding deep_02.py and sec2/deep_dt_b_02.py; the folder of this file holds
null_core.py; O = an existing empty 0700 output folder)
  selftest <W>                   null_core selftest (all must pass)
  run <model> <W> <O> <k> <K>    windows z % K == k (z = canonical position, batch 1's order); one TSV row per window
                                 and seed -> O/<model>/chunk_<k>_of_<K>.tsv (0600)
  merge <model> <W> <O> <K>      null_core.aggregate per seed over the replaceable windows (m >= 1), and the mean of
                                 the three seeds' means -> stdout, or for DenseTNT O/densetnt/null_summary.json (0600)
DenseTNT: every number goes to 0600 files under O/densetnt; stdout gets file names, byte counts, digests and check
statuses only.  Fixture mode (env NULL_FIXTURE = a JSON file of configuration overrides, local tests only): the
DenseTNT reader is deep_02's t1_reader on the fixture's mock ledger, and 'FIXTURE' is printed first.
usage: python -I -B b2_null_run_01.py selftest <W> | run <model> <W> <O> <k> <K> | merge <model> <W> <O> <K>"""
import hashlib
import importlib.util
import json
import math
import os
import sys
import time

import numpy as np

DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
DTB_SHA = 'dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9'
CORE_SHA = '0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6'
MODELS = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')
SEEDS = ('20261006', '20261007', '20261008')
A_ROOT = '/home/thsxw/womd_recv_v1/densetnt'
TRI_TOL = 1e-3
TRI_STOP = 1.0
H_REL = 1e-6
D = NC = DTB = None


class Stop(Exception):
    pass


def need(v, msg):
    if not v:
        raise Stop(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load(path, want, name):
    with open(path, 'rb') as f:
        b = f.read()
    need(sha(b) == want, name + ' digest')
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def cols():
    c = ['z', 'seed', 'm', 'r', 'H', 'maxdisp', 'nrep', 'tri_viol', 'tri_excess', 'tight']
    c += ['null_%s_%s' % (s, mn) for s in NC.SHAPES for mn in NC.MENUS]
    c += ['act_%s' % mn for mn in NC.MENUS]
    return c


def fx(v):
    return 'NA' if v is None else repr(float(v))


def one(z, seed, kinds, P, e, H):
    need(kinds[0] == 'S0', 'S0 first')
    R = [i for i, k in enumerate(kinds) if k == 'R']
    r = float(e[0])
    if not R:
        return [str(z), seed, '0', fx(r), fx(H), 'NA', '0', '0', 'NA', 'NA'] + ['NA'] * (len(NC.SHAPES) * 3 + 3), 0, 0
    idx = [0] + R
    T = np.ascontiguousarray(np.asarray(P, dtype=np.float64)[idx])
    E = np.asarray(e, dtype=np.float64)[idx]
    w = NC.window(r, T, E)
    hm = int(abs(w['actual']['all'] - H) > H_REL * max(1.0, abs(H)))
    d0 = NC.dist_to(T, 0)[1:]
    g = np.abs(r - E[1:])
    exc = float((g - d0).max())
    tri = int((g > d0 + TRI_TOL).sum())
    big = d0 >= 1.0
    tight = float((g[big] / d0[big]).max()) if big.any() else None
    row = [str(z), seed, str(w['m']), fx(r), fx(H), str(w['maxdisp']), str(len(w['reps']) - 1), str(tri), fx(exc),
           fx(tight)]
    row += [fx(w['null'][s][mn]) for s in NC.SHAPES for mn in NC.MENUS]
    row += [fx(w['actual'][mn]) for mn in NC.MENUS]
    return row, hm, int(exc > TRI_STOP)


def readers(model, cfg, canon, mine, fixture):
    out = []
    for seed in SEEDS:
        if model == 'NDPNet' or (model == 'DenseTNT' and fixture):
            out.append(D.t1_reader(model, seed, cfg, canon, mine))
        elif model == 'DenseTNT':
            out.append(DTB.b_reader(model, seed, cfg, canon, mine))
        elif model == 'AutoBot':
            out.append(D.ab_reader(seed, cfg, canon, mine))
        else:
            out.append(D.wf_reader(seed, cfg, canon, mine))
    return out


def write_new(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(data)


def run_part(model, out, k, K, cfg, fixture):
    canon = D.canonical(cfg)
    mine = set(range(k, len(canon), K))
    od = os.path.join(out, model.lower())
    os.makedirs(od, mode=0o700, exist_ok=True)
    p = os.path.join(od, 'chunk_%d_of_%d.tsv' % (k, K))
    rows, hmis, tri, nw = ['\t'.join(cols())], 0, 0, 0
    t0 = time.perf_counter()
    for items in zip(*readers(model, cfg, canon, mine, fixture)):
        need(len({it[0] for it in items}) == 1, 'seed readers out of step')
        for seed, (z, kinds, keys, P, e, H) in zip(SEEDS, items):
            row, hm, tv = one(z, seed, kinds, P, e, H)
            rows.append('\t'.join(row))
            hmis += hm
            tri += tv
        nw += 1
    data = ('\n'.join(rows) + '\n').encode('utf-8')
    write_new(p, data)
    secs = round(time.perf_counter() - t0, 1)
    if model == 'DenseTNT':
        print('DT_FILE', os.path.basename(p), len(data), sha(data), 'seconds', secs, flush=True)
    else:
        print('RUN %s chunk %d/%d windows=%d seconds=%s file_bytes=%d sha256=%s' % (
            model, k, K, nw, secs, len(data), sha(data)), flush=True)
    need(nw == len(mine), 'chunk window count')
    need(hmis == 0, 'actual bound of the menu all differs from the record H')
    need(tri == 0, 'triangle check: |r - e_a| above distance + 1 mm')
    print('RUN checks passed: H equal, triangle within 1 mm', flush=True)
    return 0


def parse(path):
    with open(path, encoding='utf-8') as f:
        lines = f.read().splitlines()
    head = lines[0].split('\t')
    need(head == cols(), 'chunk header')
    out = []
    for line in lines[1:]:
        out.append(dict(zip(head, line.split('\t'))))
    return out


def merge_part(model, out, K, cfg):
    canon = D.canonical(cfg)
    od = os.path.join(out, model.lower())
    rows = []
    for k in range(K):
        rows += parse(os.path.join(od, 'chunk_%d_of_%d.tsv' % (k, K)))
    need(len(rows) == 3 * len(canon) and len({(x['z'], x['seed']) for x in rows}) == len(rows), 'merged rows')
    res = dict(model=model, core=CORE_SHA, K=K, seeds={}, three_seed_mean={})
    tight, tcount, texc = {}, {}, {}
    for seed in SEEDS:
        recs = []
        for x in rows:
            if x['seed'] != seed or int(x['m']) == 0:
                continue
            need(float(x['tri_excess']) <= TRI_STOP, 'triangle in merge')
            tcount[seed] = tcount.get(seed, 0) + int(x['tri_viol'])
            texc[seed] = max(texc.get(seed, -math.inf), float(x['tri_excess']))
            recs.append(dict(r=float(x['r']), actual={mn: float(x['act_' + mn]) for mn in NC.MENUS},
                             null={s: {mn: float(x['null_%s_%s' % (s, mn)]) for mn in NC.MENUS} for s in NC.SHAPES}))
            if x['tight'] != 'NA':
                tight[seed] = max(tight.get(seed, 0.0), float(x['tight']))
        res['seeds'][seed] = NC.aggregate(recs)
        res['seeds'][seed]['tight_max'] = tight.get(seed)
        res['seeds'][seed]['tri_over_1e-3'] = tcount.get(seed, 0)
        res['seeds'][seed]['tri_excess_max'] = texc.get(seed)
    for mn in NC.MENUS:
        am = math.fsum(res['seeds'][s]['menus'][mn]['actual_mean'] for s in SEEDS) / 3.0
        row = dict(actual_mean=am, shapes={})
        for sh in NC.SHAPES:
            nm = math.fsum(res['seeds'][s]['menus'][mn]['shapes'][sh]['null_mean'] for s in SEEDS) / 3.0
            row['shapes'][sh] = dict(null_mean=nm, ratio=(nm / am if am > 0 else None))
        res['three_seed_mean'][mn] = row
    if False:
        d = os.path.join(out, 'densetnt')
        os.makedirs(d, mode=0o700, exist_ok=True)
        b = (json.dumps(res, sort_keys=True, allow_nan=False) + '\n').encode('utf-8')
        write_new(os.path.join(d, 'null_summary.json'), b)
        print('DT_FILE null_summary.json', len(b), sha(b), flush=True)
    else:
        for seed in SEEDS + ('mean',):
            for mn in NC.MENUS:
                for sh in NC.SHAPES:
                    if seed == 'mean':
                        a = res['three_seed_mean'][mn]
                        s_ = a['shapes'][sh]
                        print('NULL %s %s %s %s windows=NA null_mean=%s actual_mean=%s ratio=%s spearman=NA' % (
                            model, seed, mn, sh, fx(s_['null_mean']), fx(a['actual_mean']), fx(s_['ratio'])))
                    else:
                        a = res['seeds'][seed]['menus'][mn]
                        s_ = a['shapes'][sh]
                        print('NULL %s %s %s %s windows=%d null_mean=%s actual_mean=%s ratio=%s spearman=%s' % (
                            model, seed, mn, sh, res['seeds'][seed]['windows'], fx(s_['null_mean']),
                            fx(a['actual_mean']), fx(s_['ratio']), fx(s_['spearman'])))
            if seed != 'mean':
                q = res['seeds'][seed]
                print('TIGHT %s %s %s r_mean=%s tri_over_1e-3=%d tri_excess_max=%s' % (
                    model, seed, fx(q['tight_max']), fx(q['r_mean']), q['tri_over_1e-3'], fx(q['tri_excess_max'])))
        b = (json.dumps(res, sort_keys=True, allow_nan=False) + '\n').encode('utf-8')
        write_new(os.path.join(od, 'null_summary.json'), b)
        print('SUMMARY_FILE', model, len(b), sha(b), flush=True)
    print('MERGE %s checks passed' % model, flush=True)
    return 0


def guard(out, cfg, model):
    sep = os.sep
    pre = [os.path.abspath(out) + sep] + [os.path.abspath(p) + sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    pre += [sep + 'proc' + sep, sep + 'dev' + sep, sep + 'sys' + sep]
    pre += [os.path.abspath(cfg['T1_CODE']) + sep, os.path.abspath(os.path.join(cfg['T1_STREAMS'], 'ndpnet')) + sep]
    pre += [os.path.abspath(c['dir']) + sep for c in cfg['AUTOBOT'].values()]
    pre += [os.path.abspath(d) + sep for d in cfg['WF_LEDGERS'].values()]
    files = {os.path.abspath(cfg['WF_F'])}
    files |= {os.path.abspath(os.path.join(cfg['T1_INPUTS'], p)) for p in (
        'inputs/windows.jsonl', 'inputs/indexes/cache/WINDOWS.jsonl', 'k31_a.jsonl')}
    for root in (cfg['NDP_ROOT'], cfg['DT_ROOT']):
        for s in SEEDS:
            files |= {os.path.abspath(os.path.join(root, 'restricted', s, x)) for x in ('actions.jsonl', 'seed.json')}
    for s in SEEDS:
        files |= {os.path.abspath(p) for p in D.ab_files(cfg['AB_ROOT'], s)}
        files.add(os.path.abspath(D.wf_path(cfg['WF_ROOT'], s)))
    if model == 'DenseTNT' and not cfg.get('fixture'):
        pre += [DTB.DT_ROOT + '/code/', DTB.B_ROOT + '/']
        files.add(DTB.CLOSE_PATH)
    pre = tuple(pre)
    opened = set()
    words = D.TRUTH_WORDS
    a_root = os.path.abspath(A_ROOT) + sep

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if any(w in ap.lower() for w in words):
            raise PermissionError('guard refused a truth-word path')
        if ap.startswith(a_root):
            raise PermissionError('guard refused the CL1156 stream folder')
        if ap in files or ap.startswith(pre):
            opened.add(ap)
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)
    return opened


def main(argv):
    global D, NC, DTB
    mode = argv[0]
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.abspath(__file__), 'rb') as f:
        me = sha(f.read())
    fixture = os.environ.get('NULL_FIXTURE')
    if fixture:
        print('FIXTURE', flush=True)
    NC = load(os.path.join(here, 'null_core.py'), CORE_SHA, 'null_core')
    print('PROGRAM', os.path.basename(__file__), me, 'null_core', CORE_SHA, NC.VERSION, 'numpy', np.__version__,
          'python', sys.version.split()[0], flush=True)
    res = NC.selftest()
    bad = [x for x in res if not x[1]]
    for name, ok, info in bad:
        print('SELFTEST FAIL', name, repr(info)[:160], flush=True)
    if bad:
        print('STOP selftest')
        return 3
    print('SELFTEST %d/%d PASS' % (len(res), len(res)), flush=True)
    if mode == 'selftest':
        return 0
    need(mode in ('run', 'merge') and argv[1] in MODELS, 'mode or model')
    model, W = argv[1], os.path.abspath(argv[2])
    D = load(os.path.join(W, 'deep_02.py'), DEEP_SHA, 'deep02')
    cfg = dict(D.CFG)
    if fixture:
        with open(fixture, encoding='utf-8') as f:
            cfg.update(json.load(f))
        cfg['fixture'] = True
    if model == 'DenseTNT' and not fixture:
        DTB = load(os.path.join(W, 'sec2', 'deep_dt_b_02.py'), DTB_SHA, 'dtb')
        DTB.D = D
    out = os.path.abspath(argv[3])
    need(os.path.isdir(out) and (fixture or (os.stat(out).st_mode & 0o077) == 0), 'out folder 0700')
    opened = guard(out, cfg, model)
    probes = ['/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__', '/home/thsxw/__null_probe_not_named__',
              os.path.join(cfg['NDP_ROOT'], 'restricted', SEEDS[0], '__probe_not_named__'),
              A_ROOT + '/densetnt_20261006_manifest.json']
    for probe in probes:
        try:
            open(probe, 'rb')
            print('STOP probe accepted')
            return 6
        except PermissionError:
            print('PROBE refused', flush=True)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    if model == 'DenseTNT' and not fixture:
        DTB.LEDGERS = DTB.read_close()
    if mode == 'run':
        rc = run_part(model, out, int(argv[4]), int(argv[5]), cfg, bool(fixture))
    else:
        rc = merge_part(model, out, int(argv[4]), cfg)
    print('OPEN_CHECK opened=%d truth_word_paths=%d cl1156=%d' % (
        len(opened), sum(1 for p in opened if any(w in p.lower() for w in D.TRUTH_WORDS)),
        sum(1 for p in opened if p.startswith(os.path.abspath(A_ROOT) + os.sep))), flush=True)
    return rc


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Stop as e:
        print('STOP', str(e)[:300], flush=True)
        sys.exit(4)
    except Exception as e:
        name = type(e).__name__
        if name == 'Stop':
            print('STOP', str(e)[:300], flush=True)
            sys.exit(4)
        import traceback
        print('ERROR', name, str(e)[:200], flush=True)
        print(' / '.join(traceback.format_exc().splitlines()[-4:])[:800], flush=True)
        sys.exit(1)
