"""Accept and reject trials of the pooled-band programs on invented data, PC only (research 11, 2026-12-23).
Invented stored products in the exact layouts the three reads wrote (DenseTNT: joint.json, seed.json, actions.jsonl as
main_candidate_CL1318.py private(); AutoBot: INDEX_RECEIPT.json, SEED_AGGREGATES.json, INPUT_STATUS.json,
store_<s>.npz, window_quantities.csv as seed_main.py lines 296-345; Wayformer: REDUCED.bin as wf16/reduced.py pack and
dump), 40 invented windows, invented per-action errors; the stored summaries are made by the registered reducer and
the registered alignment function (local byte copies at the pinned digests) exactly as the reads made theirs.
Each case runs the exact here-document Python of the rendered real request (render_band.py) in a fresh interpreter
with: ROOT (and DEPLOY) pointing into the case folder, host() a no-op, interpreter() returning the PC numpy version,
the 0700/0600 mode and uid rules dropped (Windows); DenseTNT: JOINT_SHA = the invented joint's digest; Wayformer: N = 40.
Two cases run a mutated copy of the program text (named below); every other case runs it unchanged.
Expected values are computed here independently (numpy nanmean over the rows of M[0:2000], nanquantile), never by the
program's own functions.
usage: synthetic_bands.py <work folder, must not exist> <dt request> <ab request> <wf request>
       synthetic_bands.py case <model> <case> <case folder> <request file>      (one case; used by the parent)"""
import builtins
import hashlib
import io
import json
import math
import os
import re
import struct
import subprocess
import sys
import warnings
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
T = HERE.parents[1]
DEV_AB = T / 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
DEV_DT = T / 'cl1329_keyan11/dense_t1_sum/join_supp/code241/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
DT_DEV_REL = 'code/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
SEEDS = ('20261006', '20261007', '20261008')
FLAVOURS = ('raw', 'abstain')
DIFFS = ('U1_minus_D', 'U32_minus_U1', 'Uall_minus_U32', 'Uall_minus_D')
DKEYS = tuple('alignment_%s_%s' % (f, x) for f in FLAVOURS for x in DIFFS)
N = 40
WIDTH = {'dt': 6, 'ab': 14, 'wf': 31}
AB_CODE = ('womdr/__init__.py', 'womdr/common.py', 'womdr/draws.py', 'womdr/items18.py', 'frozen/statistics_core.py',
           'frozen/cl155_posthoc.py', 'frozen/cl172_analysis.py', 'frozen/cl172_sampler.py', 'cl131/__init__.py',
           'cl131/cache_build.py', 'cl131/ledger.py', 'cl131/scoring.py', 'cl131/semantics.py', 'cl131/common.py',
           'cl131/model_adapter.py', 'cl131/native_rows.py')
DT_CODE = ('womdr/__init__.py', 'womdr/common.py', 'womdr/draws.py', 'womdr/items18.py')
# model -> case -> expected: 'BAND', 'NOTPOOLED', 'REJECT' (mutant: the expected-value check must fail) or hold field
CASES = {
    'dt': {'ok': 'BAND', 'ok_small': 'BAND', 'shuffle': 'seeds.20261007.reproduce', 'support': 'pool.support',
           'roster': 'NOTPOOLED', 'endpoint': 'REJECT', 'additive': 'pool.additive', 'rows_byte': 'seeds.20261006.rows'},
    'ab': {'ok': 'BAND', 'ok_small': 'BAND', 'shuffle': 'seeds.20261006.reproduce', 'support': 'pool.support',
           'roster': 'seeds.20261008.ids', 'endpoint': 'REJECT', 'additive': 'pool.additive'},
    'wf': {'ok': 'BAND', 'ok_small': 'BAND', 'shuffle': 'seeds.20261007.reproduce', 'support': 'pool.support',
           'roster': 'NOTPOOLED', 'endpoint': 'REJECT', 'additive': 'pool.additive'}}
MUTANTS = {
    'endpoint': ("        rowmean = np.mean(np.stack([parts[s]['boot'][:, j] for s in SEEDS]), axis=0)\n"
                 "        lo, hi = np.nanquantile(rowmean, [.025, .975])\n",
                 "        lo = sum(parts[s]['cells'][key]['ci95'][0] for s in SEEDS) / 3\n"
                 "        hi = sum(parts[s]['cells'][key]['ci95'][1] for s in SEEDS) / 3\n"),
    'additive': ("        point = math.fsum(parts[s]['cells'][key]['mean'] for s in SEEDS) / len(SEEDS)\n",
                 "        point = math.fsum(parts[s]['cells'][key]['mean'] for s in SEEDS) / len(SEEDS) + "
                 "(1e-6 if key.endswith('U32_minus_U1') else 0.0)\n")}


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ------------------------------------------------------------------------------------------- invented data
def registered_local():
    for p in (str(DEV_AB / 'frozen'), str(DEV_AB)):
        sys.path.insert(0, p)
    from womdr import draws, items18, writers  # noqa: F401
    import statistics_core
    return draws, items18, writers, statistics_core


def window_plan(case):
    """Per seed: ordered ids and per-window (L, n_occ)."""
    ids = ['syn%03d' % i for i in range(N)]
    if case == 'ok_small':
        L = {w: (33 if i in (5, 17, 29) else i % 31) for i, w in enumerate(ids)}
    else:
        L = {w: (0, 3, 12, 31, 32, 33, 40, 64)[i % 8] for i, w in enumerate(ids)}
    occ = {w: 1 + i % 3 for i, w in enumerate(ids)}
    plan = {s: (list(ids), dict(L), dict(occ)) for s in SEEDS}
    if case == 'support':          # seed 08: one window leaves the >=32 support, another one enters it
        _, L8, _ = plan['20261008']
        L8['syn004'], L8['syn003'] = 31, 32
    return plan


def errors(model, s, w, L, n_occ):
    rng = np.random.Generator(np.random.PCG64(int(sha(('%s|%s|%s|%d' % (model, s, w, L)).encode())[:12], 16)))
    j0 = 800.0 + 400.0 * rng.random()
    dele = np.abs(j0 + rng.normal(0, 150, n_occ))
    swap = np.abs(j0 + rng.normal(0, 250, WIDTH[model] * L))
    return np.concatenate([[j0], dele, swap]).astype(np.float64)


def seed_rows(R, model, s, ids, L, occ):
    draws, I8, _, SC = R
    out = []
    for k, w in enumerate(ids):
        J = errors(model, s, w, L[w], occ[w])
        n = occ[w]
        D = (J[0] - J[1 + n:]).reshape(WIDTH[model], L[w]) if L[w] else np.zeros((WIDTH[model], 0))
        dele = J[0] - J[1:1 + n]
        a = SC.candidate_alignment(D, dele, k)
        H = max(0.0, float(D.max())) if L[w] else 0.0
        base = dict(a, E=float(J[0]), H=H, Hcomb=max(H, float(dele.max())))
        out.append(dict(id=w, J=J, L=L[w], n_occ=n, align=a, base=base))
    M = draws.build_matrix(len(ids))
    stats = I8.cl197_bootstrap([r['base'] for r in out], M[:2000])
    return out, M, stats


def dump_wf(value):
    """wf16/reduced.py dump (need -> assert)."""
    blocks = []

    def enc(x):
        if isinstance(x, np.generic):
            return enc(x.item())
        if x is None or type(x) in (bool, int, str, float):
            return x
        if type(x) is dict:
            return ['map', [[enc(k), enc(v)] for k, v in x.items()]]
        if type(x) in (tuple, list):
            return ['t' if type(x) == tuple else 'l', [enc(y) for y in x]]
        assert type(x) is np.ndarray and x.dtype.kind in 'fiub' and not np.isinf(x).any()
        blocks.append(x.tobytes(order='C'))
        return ['a', x.dtype.str, x.shape]
    b = json.dumps(enc(value), allow_nan=False, separators=(',', ':')).encode()
    return b''.join([struct.pack('>Q', len(b)), b, *blocks])


def jdump(x):
    return (json.dumps(x, sort_keys=True, indent=1, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')


def build(R, model, case, folder):
    """Writes the invented case folder; returns (overrides, expected per seed)."""
    draws, I8, writers, SC = R
    root = folder / 'root'
    root.mkdir(parents=True)
    plan = window_plan(case)
    gen = {}
    for s in SEEDS:
        ids, L, occ = plan[s]
        if case == 'roster' and s == '20261008':
            if model == 'dt':
                ids = [w for w in ids if w != 'syn005']   # its census marks syn005 as not complete
            else:
                ids = ids[::-1]            # same windows, another order, its own consistent summaries
        rows, M, stats = seed_rows(R, model, s, ids, L, occ)
        gen[s] = dict(ids=ids, rows=rows, M=M, stats=stats)
    over = {}
    if model == 'dt':
        base = root / 'restricted'
        receipts = {}
        for s in SEEDS:
            g = gen[s]
            rows = [dict(id=r['id'], index=i, alignment=r['align'], fold='invented') for i, r in enumerate(g['rows'])]
            if case == 'shuffle' and s == '20261007':
                perm = list(range(len(rows)))[::-1]
                aligns = [rows[p]['alignment'] for p in perm]
                for r, a in zip(rows, aligns):
                    r['alignment'] = a
            body = b''.join(json.dumps(r, sort_keys=True, separators=(',', ':')).encode('utf-8') + b'\n' for r in rows)
            if case == 'rows_byte' and s == '20261006':
                real_body = body
                body = body.replace(b'"fold":"invented"', b'"fold":"invenTed"', 1)
            census = [[w, True] for w in plan[s][0]]
            if case == 'roster' and s == '20261008':
                census = [[w, w != 'syn005'] for w in plan[s][0]]
            summary = {k: v if v.get('n', 5) > 4 else {'n': v['n']} for k, v in g['stats'].items()}
            doc = dict(model='DenseTNT', seed=int(s), scope='T1', census=census, summary=summary,
                       ordered_ids_sha256=draws.ids_digest(g['ids']),
                       bootstrap=dict(seed=20261115, shape=list(g['M'].shape), sha=draws.matrix_digest(g['M'])),
                       rows=sha(real_body if case == 'rows_byte' and s == '20261006' else body), gate={'pass': True},
                       binding='invented')
            (base / s).mkdir(parents=True)
            (base / s / 'actions.jsonl').write_bytes(body)
            sb = json.dumps(doc, sort_keys=True, separators=(',', ':')).encode('utf-8')
            (base / s / 'seed.json').write_bytes(sb)
            receipts[s] = sha(sb)
        jb = json.dumps(dict(receipts=receipts, note='invented'), sort_keys=True).encode('utf-8')
        (base / 'joint.json').write_bytes(jb)
        for rel in DT_CODE:
            p = root / DT_DEV_REL / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes((DEV_DT / rel).read_bytes())
        over = dict(JOINT_SHA=sha(jb))
    else:
        deploy = folder / 'deploy'
        for rel in AB_CODE:
            p = deploy / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes((DEV_AB / rel).read_bytes())
        over = dict(DEPLOY=str(deploy.resolve()))
    if model == 'ab':
        first = gen[SEEDS[0]]
        rec_ids = first['ids'][::-1] if case == 'shuffle' else first['ids']
        rec = dict(draws.index_receipt(first['M'], rec_ids, 'f' * 64, 'm' * 64), created_by_seed=20261006)
        (root / 'shared').mkdir(parents=True)
        (root / 'shared' / 'INDEX_RECEIPT.json').write_bytes(jdump(rec))
        for s in SEEDS:
            g = gen[s]
            ids, rows = g['ids'], g['rows']
            if case == 'shuffle' and s == '20261006':
                ids, rows = ids[::-1], rows[::-1]       # stored in another order; summaries of the original order
            d = root / 'seed' / s
            d.mkdir(parents=True)
            agg = dict(seed=int(s), n=len(ids), items_1_8={k: writers.suppress(v, v.get('n')) if isinstance(v, dict) and
                                                           isinstance(v.get('n'), int) else v
                                                           for k, v in g['stats'].items()})
            (d / 'SEED_AGGREGATES.json').write_bytes(jdump(agg))
            (d / 'INPUT_STATUS.json').write_bytes(jdump(dict(seed=int(s), state='complete', n=len(ids),
                                                             ordered_ids_sha256=draws.ids_digest(ids), gate_pass=True)))
            offs = np.concatenate([[0], np.cumsum([len(r['J']) for r in rows])]).astype(np.int64)
            J = np.concatenate([r['J'] for r in rows])
            buf = io.BytesIO()
            np.savez(buf, window_ids_json=np.frombuffer(json.dumps(ids, ensure_ascii=False).encode('utf-8'), np.uint8),
                     offsets=offs, top1_ade=J, pw_ade=J + 1.0, min_ade=J - 1.0, top1_mode=np.zeros(len(J), np.int64))
            (d / ('store_%s.npz' % s)).write_bytes(buf.getvalue())
            lines = ['window_id,L_w,n_occ,H_top1,S0_top1,S0_pw,S0_min']
            lines += ['%s,%d,%d,%r,%r,%r,%r' % (r['id'], r['L'], r['n_occ'], r['base']['H'], r['base']['E'],
                                                 r['base']['E'] + 1.0, r['base']['E'] - 1.0) for r in rows]
            (d / 'window_quantities.csv').write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
    if model == 'wf':
        for s in SEEDS:
            g = gen[s]
            rows, b7 = [], []
            for r in g['rows']:
                slots = list(range(r['n_occ'] + 1)) + [None]
                rows.append((slots, list(range(r['L'])), r['J'], r['J'] + 1.0, r['J'] - 1.0,
                             np.zeros(len(r['J']), np.uint8)))
                b7.append((r['id'], r['L'], r['base']['E'], r['base']['H'], r['base']['Hcomb'], None))
            if case == 'shuffle' and s == '20261007':
                rows, b7 = rows[::-1], b7[::-1]
            M = g['M']
            draw = ('r' * 64, np.__version__, draws.matrix_digest(M),
                    sha(np.ascontiguousarray(M[:2000], dtype='<i8').tobytes()))
            data = dump_wf((int(s), draw, 'p' * 64, {'gate': {'pass': True}, 'W1': np.zeros(len(rows))}, None, None,
                            g['stats'], 1.0, None, rows, np.zeros((len(rows), 18)), tuple(b7)))
            d = root / ('WF-MAIN-CL1313-%s-a01' % s[-2:]) / 'private'
            d.mkdir(parents=True)
            (d / 'REDUCED.bin').write_bytes(data)
        over['N'] = N
    over['ROOT'] = str(root.resolve())
    return over, gen


def expected(gen):
    """Independent values: per seed n, mean, ci95 of the eight differences; pooled point and band."""
    seeds, boots = {}, {}
    for s in SEEDS:
        g = gen[s]
        V = np.array([[np.nan] * 8 if not r['align'] else
                      [(r['align']['alignment_%s_Uall' % f] - r['align']['alignment_%s_D' % f]) if x == 'Uall_minus_D'
                       else r['align']['alignment_%s_%s' % (f, x)] for f in FLAVOURS for x in DIFFS]
                      for r in g['rows']], float)
        P = g['M'][:2000]
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            B = np.nanmean(V[P], axis=1)
        n = np.isfinite(V).sum(axis=0)
        cells = {}
        for j, key in enumerate(DKEYS):
            if n[j] <= 4:
                cells[key] = {'n': int(n[j])}
            else:
                lo, hi = np.nanquantile(B[:, j], [.025, .975])
                cells[key] = dict(n=int(n[j]), mean=float(np.nanmean(V[:, j])), ci95=[float(lo), float(hi)])
        seeds[s], boots[s] = cells, B
    pooled, endpoint = {}, {}
    for j, key in enumerate(DKEYS):
        if 'mean' not in seeds[SEEDS[0]][key]:
            pooled[key] = {'n': seeds[SEEDS[0]][key]['n']}
            continue
        rm = np.mean([boots[s][:, j] for s in SEEDS], axis=0)
        lo, hi = np.nanquantile(rm, [.025, .975])
        pooled[key] = dict(n=seeds[SEEDS[0]][key]['n'], point=sum(seeds[s][key]['mean'] for s in SEEDS) / 3,
                           band=[float(lo), float(hi)])
        endpoint[key] = [sum(seeds[s][key]['ci95'][i] for s in SEEDS) / 3 for i in (0, 1)]
    return seeds, pooled, endpoint


def close(a, b, tol=1e-9):
    if isinstance(a, dict):
        return isinstance(b, dict) and set(a) == set(b) and all(close(a[k], b[k], tol) for k in a)
    if isinstance(a, list):
        return isinstance(b, list) and len(a) == len(b) and all(close(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        return abs(a - b) <= tol
    return a == b


# ------------------------------------------------------------------------------------------- one case (child)
def case(model, name, folder, script_file):
    import stat
    folder = Path(folder).resolve()
    R = registered_local()
    over, gen = build(R, model, name, folder)
    before = {p.relative_to(folder).as_posix(): sha(p.read_bytes()) for p in folder.rglob('*') if p.is_file()}
    script = Path(script_file).read_bytes()
    head, rest = script.split(b"<<'PY'\n", 1)
    code = rest.rsplit(b'\nPY\n', 1)[0]
    defs, last = code.rsplit(b'\n', 1)
    assert last.startswith(b'raise SystemExit(run(') and b'unitraj_cu128/bin/python -IB -' in head
    if name in MUTANTS:
        old, new = MUTANTS[name]
        assert defs.count(old.encode('ascii')) == 1
        defs = defs.replace(old.encode('ascii'), new.encode('ascii'))
    for p in list(sys.modules):                    # the program imports the registered code from the case folder
        if p == 'womdr' or p.startswith('womdr.') or p in ('statistics_core', 'cl155_posthoc', 'cl172_analysis',
                                                           'cl172_sampler') or p == 'cl131' or p.startswith('cl131.'):
            del sys.modules[p]
    sys.path[:] = [p for p in sys.path if not p.startswith(str(DEV_AB))]
    env = {'__name__': 'synthetic_only'}
    exec(compile(defs, 'synthetic_only', 'exec'), env)
    real_root = env['ROOT']
    env.update(over, host=lambda: None, interpreter=lambda: np.__version__)
    need = env['need']

    def directory(st):
        need(stat.S_ISDIR(st.st_mode), 'directory')

    def regular(st):
        need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_size > 0, 'file')
        return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns
    env.update(directory=directory, regular=regular)
    opened = []
    real_open = io.open
    root = Path(over['ROOT'])

    def logged(file, *a, **k):
        try:
            p = Path(os.fspath(file)).resolve()
            if root in p.parents:
                opened.append(p.relative_to(root).as_posix())
        except TypeError:
            pass
        return real_open(file, *a, **k)
    stream = io.BytesIO()

    class Out:
        buffer = stream
    rc = None
    real_stdout = sys.stdout
    with_patch = [(builtins, 'open'), (io, 'open')]
    saved = [getattr(m, a) for m, a in with_patch]
    try:
        for m, a in with_patch:
            setattr(m, a, logged)
        sys.stdout = Out
        try:
            exec(compile(last, 'synthetic_only', 'exec'), env)
        except SystemExit as e:
            rc = e.code
    finally:
        sys.stdout = real_stdout
        for (m, a), v in zip(with_patch, saved):
            setattr(m, a, v)
    after = {p.relative_to(folder).as_posix(): sha(p.read_bytes()) for p in folder.rglob('*') if p.is_file()}
    seeds, pooled, endpoint = expected(gen)
    data_opened = sorted(x for x in opened if not x.startswith('code/'))
    out = dict(model=model, case=name, rc=rc, stdout=stream.getvalue().decode('ascii'), opened=data_opened,
               allowed=sorted(env['ALLOWED']), unchanged=after == before, real_root=real_root,
               expected=dict(seeds=seeds, pooled=pooled, endpoint=endpoint))
    print('CASE ' + json.dumps(out))


def run_case(model, name, work, script_file):
    folder = work / model / name
    folder.mkdir(parents=True)
    p = subprocess.run([sys.executable, '-I', '-B', str(Path(__file__).resolve()), 'case', model, name, str(folder),
                        str(script_file)], capture_output=True, timeout=900)
    line = [ln for ln in p.stdout.decode('utf8').splitlines() if ln.startswith('CASE ')]
    if p.returncode != 0 or len(line) != 1:
        return dict(model=model, case=name, rc='runner', stderr=p.stderr.decode('utf8', 'replace')[-2500:])
    return json.loads(line[0][5:])


def judge(r, want, validator, admin):
    """Returns (outcome, ok, notes)."""
    if r.get('rc') == 'runner':
        return 'runner failure', False, r.get('stderr', '')[-600:]
    so = r['stdout']
    notes = []
    files_ok = r['unchanged'] and (r['opened'] == r['allowed'] if so.startswith('BAND ') else True)
    notes.append('no file changed: %s; data files opened = the allowed set, once each: %s' % (
        r['unchanged'], r['opened'] == r['allowed']))
    if so.startswith('HOLD '):
        field = so[5:].strip()
        return 'HOLD ' + field, (r['rc'] == 1 and field == want and r['unchanged']), '; '.join(notes)
    if not so.startswith('BAND ') or r['rc'] != 0:
        return 'other', False, so[:200]
    doc = json.loads(so[5:])
    g = doc['groups']
    model = g['model']
    acc = validator.accepted(g, model)
    seeds_ok = all(close(r['expected']['seeds'][s], g['seeds'][s]['cells']) for s in SEEDS)
    exp_pool = r['expected']['pooled']
    pool_ok = g['pooled']['status'] == 'pooled' and close(exp_pool, g['pooled']['cells'])
    discriminates = any(abs(a - b) > 1e-6 for k, e in r['expected']['endpoint'].items()
                        for a, b in zip(e, exp_pool[k]['band']))
    text = '\n'.join(admin.presence(g))
    leak = bool(re.search(r'\d\.\d|\d[eE][+-]?\d', text))
    notes.append('validator %s; per-seed cells = expected %s; pooled = expected %s; endpoint average differs from the '
                 'rows-first band %s; admin text without values %s' % (acc, seeds_ok, pool_ok, discriminates, not leak))
    if want == 'BAND':
        ok = acc and seeds_ok and pool_ok and discriminates or (acc and seeds_ok and pool_ok and
                                                                 not r['expected']['endpoint'])
        return 'BAND pooled', ok and files_ok and not leak, '; '.join(notes)
    if want == 'NOTPOOLED':
        p = g['pooled']
        ok = acc and seeds_ok and p['status'] == 'not pooled' and 'ordered window lists differ' in p['reasons']
        return 'BAND not pooled (%s)' % '; '.join(p.get('reasons', [])), ok and files_ok and not leak, '; '.join(notes)
    if want == 'REJECT':
        return 'BAND, expected-value check %s' % ('passes' if pool_ok else 'fails'), acc and seeds_ok and not pool_ok, \
            '; '.join(notes)
    return 'BAND', False, '; '.join(notes)


def main(work, requests):
    import importlib.util

    def module(path, key):
        spec = importlib.util.spec_from_file_location(key, path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m
    validator = module(HERE / 'validate_band.py', 'validate_band_syn')
    admin = module(HERE / 'admin_band.py', 'admin_band_syn')
    print('validate_band.py', sha((HERE / 'validate_band.py').read_bytes()))
    print('admin_band.py', sha((HERE / 'admin_band.py').read_bytes()))
    work.mkdir()
    allok = True
    for model in ('dt', 'ab', 'wf'):
        req = Path(requests[model])
        print('== %s request %s' % (model, sha(req.read_bytes())))
        for name, want in CASES[model].items():
            r = run_case(model, name, work, req)
            outcome, ok, notes = judge(r, want, validator, admin)
            allok &= ok
            print('%s | %s %s | expected %s | observed %s | %s' % ('ok' if ok else 'MISMATCH', model, name, want,
                                                                    outcome, notes))
    print('RESULT: ' + ('PASS' if allok else 'FAIL'))
    return allok


if __name__ == '__main__':
    if sys.argv[1] == 'case':
        case(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
    else:
        sys.exit(0 if main(Path(sys.argv[1]), dict(zip(('dt', 'ab', 'wf'), sys.argv[2:5]))) else 1)
