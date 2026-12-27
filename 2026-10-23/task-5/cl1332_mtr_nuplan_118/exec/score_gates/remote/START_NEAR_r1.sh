nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
set -euo pipefail
# label-free: which neighbour sets change with the object order (geometry, now, both programs share it), then the forwards of 06 and 07 after the double-precision runs
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
cd $G
mkdir near_r1
cp gate_evidence_mtr.py near_r1/
cat > near_r1/neighbours.py <<'EOF_F'
"""Why does the output change when the surrounding objects are listed in another order?  Test of one explanation: in the encoder every token keeps its
seven nearest tokens; when two tokens are exactly equally far, the operator keeps the one its scan order favours, and the scan order starts with the objects.
geometry  the real operator on the real positions, all orders of the registered list; which neighbour sets change, and are the exchanged tokens tied
forward   single precision for every order, and double precision with the neighbours of the original order put in place of the permuted ones
Label-free.  Rules N1-N4 of ACCEPTANCE_PLAN_NEIGHBOURS.md.
usage: python -B neighbours.py geometry|forward --program P --job J --job-sha S --orders B10_ORDERS.json --orders-sha S --helpers DIR --out DIR --workers W [--limit N] [--geometry GEOMETRY.json]
       python -B neighbours.py judge --geometry G/ROWS.json --forward F/ROWS.json --cause C/ROWS.json --out OUT.json        python -B neighbours.py selftest"""
import argparse
import json
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_evidence_mtr as G  # noqa: E402

need = G.need
K = 7
TIE = 1e-6          # relative; the operator computes squared distances in single precision, so anything closer than this is a tie for it


def token_map(slots, n_obj, n):
    """new token t holds the old token p[t]; the first n_obj tokens are the target and the occupied slots, the rest is the map in unchanged order"""
    p = np.arange(n)
    p[:n_obj] = slots[:n_obj]
    need(sorted(p.tolist()) == list(range(n)), 'not a permutation of the tokens')
    return p


def to_new(idx_old, p):
    """neighbour table of the original order rewritten for the permuted tokens, same neighbours in the same place"""
    inv = np.empty(len(p), np.int64)
    inv[p] = np.arange(len(p))
    return inv[idx_old[p]]


def set_changes(idx_old, idx_new, p, xyz_old):
    """rows (old numbering) whose neighbour sets differ, with the exchanged tokens and their distances from exact float32 coordinates"""
    back = np.empty_like(idx_new)
    back[p] = p[idx_new]                                            # row and entries in the old numbering
    a, b = np.sort(idx_old, axis=1), np.sort(back, axis=1)
    out = []
    for r in np.flatnonzero((a != b).any(axis=1)):
        lost, won = sorted(set(a[r]) - set(b[r])), sorted(set(b[r]) - set(a[r]))
        need(len(lost) == len(won) > 0, 'repeated neighbour')
        x = xyz_old.astype(np.float64)
        d = lambda t: ((x[t] - x[r]) ** 2).sum()
        far = max(d(t) for t in idx_old[r])
        out.append(dict(row=int(r), lost=[int(t) for t in lost], won=[int(t) for t in won], spread=float(max(abs(d(t) - far) for t in lost + won) / max(far, 1e-30)), exact=all(d(t) == far for t in lost + won)))
    return out


def boundary_ties(xyz, k=K):
    """rows in which the k-th and the (k+1)-th neighbour are exactly equally far: the choice there depends on the scan order"""
    x = xyz.astype(np.float64)
    d = ((x[:, None] - x[None]) ** 2).sum(-1)
    s = np.sort(d, axis=1)
    return int((s[:, k - 1] == s[:, k]).sum())


def cases_of(E, fields_of, q, k):
    base = fields_of
    out = [('base', base, list(range(G.SLOTS)))]
    for n, order in enumerate(G.orders_for(k)):
        if order != list(range(1, k + 1)):
            slots = [0, *order, *range(k + 1, G.SLOTS)]
            out.append((n, {f: v[slots] for f, v in base.items()}, slots))
    return out


def worker(a):
    P = G.load_program(a.program)
    sys.path[:0] = [a.helpers, str(Path(a.program).parent)]
    import diag_full_s06 as D
    job = P.load_job(a.job, a.job_sha)
    need(job['kind'] == 'ledger' and job['packing'] == 'certificate' and job['batch'] == 1 and job['mode'] == 'real', 'not the one-action check job')
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    rows = {r['window_id']: r for r in G.lines(job['windows_jsonl'], job['windows_jsonl_sha256'])}
    raw = Path(a.orders).read_bytes()
    need(G.sha(raw) == a.orders_sha, 'order list digest')
    spec = json.loads(raw)['production']
    chosen = sorted(spec['actions'])[:a.limit or None][a.index::a.workers]
    adapter, flags = P.build_adapter(E, job)
    knn = sys.modules['unitraj.models.mtr.ops.knn.knn_utils']
    state = dict(force=None, seen=None, stop=False)

    class Stop(Exception):
        pass

    def install():
        under = knn.knn_batch_mlogk

        def hook(xyz, query, batch_idxs, offsets, k):
            need(k == K and len(offsets) == 2, 'one action per forward and seven neighbours')
            idx = under(xyz, query, batch_idxs, offsets, k)
            state['seen'] = xyz.float().cpu().numpy(), idx.cpu().numpy().astype(np.int64)
            if state['stop']:
                raise Stop
            if state['force'] is None:
                return idx
            need(state['force'].shape == tuple(idx.shape), 'forced table shape')
            return torch.from_numpy(state['force']).to(idx)
        knn.knn_batch_mlogk = hook

    def forward(fields, arrays, meta, force=None):
        state.update(force=force, seen=None)
        o = adapter.forward({f: v[None] for f, v in fields.items()}, arrays, meta)
        return {k: np.asarray(o[k][0]) for k in ('traj', 'probs', 'kept_ids', 'kept_traj')} | dict(top1=int(o['top1'][0]))

    def only_neighbours(fields, arrays, meta):
        state.update(force=None, seen=None, stop=True)
        try:
            adapter.forward({f: v[None] for f, v in fields.items()}, arrays, meta)
            raise RuntimeError('the operator was not called')
        except Stop:
            return state['seen']
        finally:
            state['stop'] = False

    install()
    work = []
    for wid in chosen:
        _, windows = E.load_input(Path(job['inputs_root']) / wid / 'INPUT.json', rows[wid]['input_sha256'])
        (meta, arrays, _), = windows
        s0, cand = ({f: arrays[p + f] for f in G.FIELDS} for p in ('s0_', 'cand_'))
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        for q in spec['actions'][wid]:
            built = {f: v[0] for f, v in E.editor.build_actions(s0, cand, [actions[q]]).items()}
            k = int(built['obj_trajs_mask'].any(axis=1).sum()) - 1
            work.append((wid, q, k, cases_of(E, built, q, k), arrays, meta))
    result, controls, table = [], [], {}
    for i, (wid, q, k, cases, arrays, meta) in enumerate(work):
        xyz0, idx0 = only_neighbours(cases[0][1], arrays, meta)
        ties = boundary_ties(xyz0) if a.what == 'worker_geometry' else None
        for tag, fields, slots in cases[1:]:
            xyz1, idx1 = only_neighbours(fields, arrays, meta)
            p = token_map(slots, k + 1, len(xyz0))
            need(xyz1.tobytes() == xyz0[p].tobytes(), 'the tokens are not the permuted ones')
            table[i, tag] = to_new(idx0, p)
            if a.what == 'worker_geometry':
                ch = set_changes(idx0, idx1, p, xyz0)
                result.append(dict(window=wid, q=q, order=tag, tokens=len(xyz0), rows_changed=len(ch), rows_exact=sum(c['exact'] for c in ch), rows_tied=sum(c['spread'] <= TIE for c in ch), max_spread=max([c['spread'] for c in ch], default=0.0),
                                   map_only=sum(all(t > k for t in c['lost'] + c['won']) for c in ch), boundary_ties=ties, example=ch[:1]))
        table[i, 'base'] = idx0
    if a.what == 'worker_forward':
        changed = {(r['window'], r['q'], r['order']) for r in json.loads(Path(a.geometry).read_text(encoding='utf-8')) if r['rows_changed']}
        dist = lambda x, y: np.hypot(*np.moveaxis(x.astype(np.float64) - y.astype(np.float64), -1, 0))
        got = {}
        for precision in (32, 64):
            if precision == 64:
                D.to_double(adapter, torch)
                install()
            for i, (wid, q, k, cases, arrays, meta) in enumerate(work):
                hit = [c for c in cases[1:] if (wid, q, c[0]) in changed]
                if precision == 64 and not hit and i:
                    continue
                base = forward(cases[0][1], arrays, meta)
                if i == 0:
                    again = forward(cases[0][1], arrays, meta, force=table[i, 'base'])
                    wrong = table[i, 'base'].copy()
                    far = len(wrong) - 1 - np.arange(len(wrong)) % 5
                    wrong[:, 0] = far                                   # another token in one place of every row
                    other = forward(cases[0][1], arrays, meta, force=wrong)
                    controls.append(dict(precision=precision, same=again['traj'].tobytes() == base['traj'].tobytes() and again['probs'].tobytes() == base['probs'].tobytes(), wrong_m=float(dist(other['traj'], base['traj']).max())))
                for tag, fields, _ in (cases[1:] if precision == 32 else hit):
                    for forced in ((False, True) if precision == 32 and (wid, q, tag) in changed else (precision == 64,)):
                        o = forward(fields, arrays, meta, force=table[i, tag] if forced else None)
                        same_top = o['top1'] == base['top1']
                        d = dist(o['traj'], base['traj'])
                        got.setdefault((wid, q, tag), {})['%d%s' % (precision, 'f' if forced else '')] = dict(max_m=float(d.max()), top1_same=same_top, top1_max_m=float(d[base['top1']].max()), top1_mean_m=float(d[base['top1']].mean()),
                            kept_same=bool(np.array_equal(np.sort(o['kept_ids']), np.sort(base['kept_ids']))), kept_max_m=float(d[base['kept_ids']].max()), prob=float(np.abs(o['probs'].astype(float) - base['probs'].astype(float)).max()))
        result = [dict(window=w, q=q, order=t, **v) for (w, q, t), v in got.items()]
    G.new_json(Path(a.out) / ('part_%02d.json' % a.index), dict(rows=result, controls=controls, flags=flags, peak_reserved=int(torch.cuda.max_memory_reserved())))
    return 0


def run(a):
    t0, out = time.time(), Path(a.out)
    out.mkdir()
    cmd = [sys.executable, '-B', str(Path(__file__).resolve()), 'worker_' + a.what] + sum((['--' + k.replace('_', '-'), str(getattr(a, k))] for k in ('program', 'job', 'job_sha', 'orders', 'orders_sha', 'helpers', 'workers', 'out', 'limit', 'geometry') if getattr(a, k) is not None), [])
    ps = [subprocess.Popen(cmd + ['--index', str(i)], stdin=subprocess.DEVNULL, stdout=open(out / ('worker_%02d.out' % i), 'wb'), stderr=open(out / ('worker_%02d.err' % i), 'wb')) for i in range(a.workers)]
    rc = [p.wait() for p in ps]
    parts = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(out.glob('part_*.json'))]
    rows = sorted((r for p in parts for r in p['rows']), key=lambda r: (r['window'], r['q'], r['order']))
    G.new_json(out / 'ROWS.json', rows)
    doc = dict(what=a.what, worker_rc=rc, parts=len(parts), rows=len(rows), controls=[c for p in parts for c in p['controls']], seconds=round(time.time() - t0, 1), program_sha256=G.sha(Path(__file__).read_bytes()),
               rows_sha256=G.sha((out / 'ROWS.json').read_bytes()), job_sha256=a.job_sha, peak_reserved=[p['peak_reserved'] for p in parts], labels_read=False)
    if a.what == 'geometry':
        doc['facts'] = geometry_facts(rows)
    G.new_json(out / 'SUMMARY.json', doc)
    print('NEIGHBOURS', json.dumps(doc, sort_keys=True), flush=True)
    return 0 if len(parts) == a.workers and not any(rc) else 3


def geometry_facts(rows):
    c = [r for r in rows if r['rows_changed']]
    base = {(r['window'], r['q']): r['boundary_ties'] for r in rows}
    return dict(orders=len(rows), orders_changed=len(c), rows_changed=sum(r['rows_changed'] for r in rows), rows_exact_tie=sum(r['rows_exact'] for r in rows), rows_tied=sum(r['rows_tied'] for r in rows), rows_map_only=sum(r['map_only'] for r in rows), max_spread=max([r['max_spread'] for r in rows], default=0.0),
                actions=len(base), actions_with_boundary_ties=sum(v > 0 for v in base.values()), windows_changed=len({r['window'] for r in c}))


def judge(geo, fwd, cause, controls):
    key = lambda r: (r['window'], r['q'], r['order'])
    g, f, c = ({key(r): r for r in x} for x in (geo, fwd, cause))
    need(set(g) == set(f) == set(c) and len(g) == len(geo) == len(fwd) == len(cause) > 0, 'the three runs cover different orders')
    changed = [k for k in g if g[k]['rows_changed']]
    top = lambda x: 1000 * max(x, default=0.0)
    n1 = bool(changed) and all(g[k]['rows_tied'] == g[k]['rows_changed'] for k in changed)
    quiet = [k for k in g if not g[k]['rows_changed']]
    n2 = top(c[k]['gap64_m'] for k in quiet) <= 1e-3 and all(c[k]['top1_same64'] and c[k]['kept_same64'] for k in quiet)
    n3 = bool(changed) and all('64f' in f[k] for k in changed) and top(f[k]['64f']['max_m'] for k in changed) <= 1e-3 and all(f[k]['64f']['top1_same'] and f[k]['64f']['kept_same'] for k in changed)
    n4 = bool(controls) and all(x['same'] and x['wrong_m'] > 1e-3 for x in controls)
    all32 = [f[k]['32'] for k in f]
    moved = lambda name: [1000 * x[name] for x in all32]
    stats = lambda v: dict(max=max(v), over_0_1=sum(x > 0.1 for x in v), over_1=sum(x > 1 for x in v), p99=float(np.quantile(v, .99)))
    facts = dict(orders=len(g), orders_changed=len(changed), over_1mm_64_with_change=sum(c[k]['gap64_m'] > 1e-3 for k in changed), over_1mm_64_without_change=sum(c[k]['gap64_m'] > 1e-3 for k in quiet), max_gap64_quiet_mm=top(c[k]['gap64_m'] for k in quiet),
                 over_1mm_32=sum(x['max_m'] > 1e-3 for x in all32), over_1mm_32_without_change=sum(f[k]['32']['max_m'] > 1e-3 for k in quiet), max_64_forced_mm=top(f[k]['64f']['max_m'] for k in changed if '64f' in f[k]),
                 over_1mm_32_forced=sum(f[k]['32f']['max_m'] > 1e-3 for k in changed if '32f' in f[k]), max_32_forced_mm=top(f[k]['32f']['max_m'] for k in changed if '32f' in f[k]),
                 top1_changes=sum(not x['top1_same'] for x in all32), top1_traj_max_mm=stats(moved('top1_max_m')), top1_traj_mean_mm=stats(moved('top1_mean_m')), kept_changes=sum(not x['kept_same'] for x in all32), kept_traj_max_mm=stats(moved('kept_max_m')))
    rules = dict(N1=n1, N2=bool(n2), N3=bool(n3), N4=n4)
    return dict(gate='B10_NEIGHBOURS', rules=rules, status='pass' if all(rules.values()) else 'fail', facts=facts)


def selftest():
    ok, rng = {}, np.random.default_rng(5)

    def heap(xyz, k=K):
        """the operator's own algorithm (knn_gpu.cu, knn_batch_mlogk), scan order and tie rule included"""
        x, out = xyz.astype(np.float64), []
        for r in range(len(x)):
            b, bi, n = [1e20] * (k + 2), [-1] * (k + 2), 0
            for i in range(len(x)):
                d = float(((x[r] - x[i]) ** 2).sum())
                if n < k:
                    n += 1; b[n], bi[n] = d, i; c, f = n, n >> 1
                    while f > 0 and not b[c] < b[f]:
                        b[c], b[f], bi[c], bi[f] = b[f], b[c], bi[f], bi[c]; c, f = f, f >> 1
                elif not d > b[1]:
                    b[1], bi[1] = d, i; c = 1
                    while c <= k:
                        s = c << 1
                        if s > k:
                            break
                        if s + 1 <= k and b[s] < b[s + 1]:
                            s += 1
                        if not b[c] < b[s]:
                            break
                        b[c], b[s], bi[c], bi[s] = b[s], b[c], bi[s], bi[c]; c = s
            out.append(bi[1:k + 1])
        return np.array(out)
    n_obj, xyz = 9, rng.normal(size=(40, 3)).astype(np.float32)
    slots = [0] + list(range(n_obj - 1, 0, -1)) + list(range(n_obj, 32))
    p = token_map(slots, n_obj, 40)
    i0, i1 = heap(xyz), heap(xyz[p])
    ok['no tie: the same sets in another order'] = not set_changes(i0, i1, p, xyz) and boundary_ties(xyz) == 0
    ok['rewritten table holds the same neighbours'] = not set_changes(i0, to_new(i0, p), p, xyz)
    grid = np.array([[x, y, 0] for x in range(5) for y in range(8)], np.float32)
    g0, g1 = heap(grid), heap(grid[p])
    ch = set_changes(g0, g1, p, grid)
    ok['ties: sets change and every exchange is an exact tie'] = bool(ch) and all(c['exact'] for c in ch) and boundary_ties(grid) > 0
    bad = g1.copy()
    bad[3, 0] = next(t for t in range(40) if t not in g1[3])
    ok['a wrong neighbour that is not tied is seen'] = any(c['spread'] > TIE for c in set_changes(g0, bad, p, grid + rng.normal(size=grid.shape).astype(np.float32) * 1e-2))
    r = lambda o, ch=0, ex=0: dict(window='w', q=0, order=o, rows_changed=ch, rows_exact=ex, rows_tied=ex)
    s = lambda m, same=True: dict(max_m=m, top1_same=same, top1_max_m=m, top1_mean_m=m, kept_same=same, kept_max_m=m, prob=0.0)
    c = lambda o, m: dict(window='w', q=0, order=o, gap64_m=m, top1_same64=True, kept_same64=True)
    geo, ctl = [r(0), r(1, 3, 3)], [dict(same=True, wrong_m=1.0)]
    fwd = [dict(window='w', q=0, order=0, **{'32': s(0.0)}), dict(window='w', q=0, order=1, **{'32': s(0.2), '32f': s(1e-5), '64f': s(1e-12)})]
    cause = [c(0, 1e-12), c(1, 0.2)]
    J = lambda g=geo, f=fwd, k=cause, t=ctl: judge(g, f, k, t)['rules']
    ok['judge passes the clean case'] = all(J().values())
    ok['judge N1 fails on an exchange that is no tie'] = not J(g=[r(0), r(1, 3, 2)])['N1']
    ok['judge N2 fails when an order without exchange still moves'] = not J(k=[c(0, 0.002), c(1, 0.2)])['N2']
    ok['judge N3 fails when the forced neighbours do not cure it'] = not J(f=[fwd[0], dict(fwd[1], **{'64f': s(0.01)})])['N3']
    ok['judge N4 fails when forcing has no effect'] = not J(t=[dict(same=True, wrong_m=0.0)])['N4']
    for name, v in ok.items():
        print('PASS' if v else 'FAIL', name)
    print('NEIGHBOURS_SELFTEST', 'PASS' if all(ok.values()) else 'FAIL', sum(map(bool, ok.values())), 'of', len(ok))
    return 0 if all(ok.values()) else 3


def main():
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('geometry', 'forward', 'worker_geometry', 'worker_forward', 'judge', 'selftest'))
    for k in ('program', 'job', 'job-sha', 'orders', 'orders-sha', 'helpers', 'out', 'geometry', 'forward', 'cause'):
        p.add_argument('--' + k)
    for k in ('workers', 'limit', 'index'):
        p.add_argument('--' + k, type=int, default=0)
    a = p.parse_args()
    if a.what == 'selftest':
        return selftest()
    if a.what == 'judge':
        load = lambda f: json.loads(Path(f).read_text(encoding='utf-8'))
        doc = judge(load(a.geometry), load(a.forward), load(a.cause), load(Path(a.forward).parent / 'SUMMARY.json')['controls'])
        doc.update({k + '_sha256': G.sha(Path(getattr(a, k)).read_bytes()) for k in ('geometry', 'forward', 'cause')}, program_sha256=G.sha(Path(__file__).read_bytes()), labels_read=False)
        G.new_json(a.out, doc)
        print('B10_NEIGHBOURS', json.dumps(doc, sort_keys=True))
        return 0 if doc['status'] == 'pass' else 3
    if a.what in ('geometry', 'forward'):
        return run(a)
    try:
        return worker(a)
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
EOF_F
cat > near_r1/run.sh <<'EOF_R'
set -u
OS=f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
G=$P/score_gates_r2
W=$G/local_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
cd $G/near_r1
CUDA_VISIBLE_DEVICES= $PY -B neighbours.py selftest | tail -n 1
sel() { case $1 in
    06) PG=$P/tools/ledger_4090_r2.py; PS=6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e;;
    07) PG=$P/tools/ledger_4090_s07_pc.py; PS=9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79;;
  esac; echo "$PS  $PG" | sha256sum -c --quiet || { echo "program digest $1"; exit 6; }; }
room() { n=0; until [ "$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)" -ge $1 ]; do n=$((n + 1)); [ $n -gt 720 ] && { echo "$(date -Is) no room in 6 h"; exit 4; }; sleep 30; done; }
go() { # what seed workers out extra...
  sel $2; WHAT=$1; S=$2; N=$3; OUT=$4; shift 4
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$S PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD PYTHONPATH=$P/tools \
    $PY -B neighbours.py $WHAT --program $PG --job $W/job_s$S.json --job-sha $(cat $W/job_s$S.sha) --orders $G/B10_ORDERS.json --orders-sha $OS --helpers $G/cause_r1 --workers $N --out $OUT "$@" > $OUT.txt 2> $OUT.err
  echo "$(date -Is) $WHAT $S rc $?"; }
room 2560
go geometry 06 2 geo
for S in 06 07; do
  n=0; until [ -e $G/cause_r1/cause_s$S/SUMMARY.json ]; do n=$((n + 1)); [ $n -gt 1440 ] && { echo "$(date -Is) no double-precision result of $S in 12 h"; exit 5; }; sleep 30; done
done
for S in 06 07; do room 7168; echo "$(date -Is) forward $S start"; go forward $S 5 fwd_s$S --geometry geo/ROWS.json & sleep 60; done
wait
for S in 06 07; do
  CUDA_VISIBLE_DEVICES= $PY -B neighbours.py judge --geometry geo/ROWS.json --forward fwd_s$S/ROWS.json --cause $G/cause_r1/cause_s$S/ROWS.json --out JUDGE_s$S.json > judge_s$S.txt 2> judge_s$S.err
  echo "$(date -Is) judge $S rc $?"
done
echo NEAR_END
EOF_R
setsid nohup bash near_r1/run.sh > near_r1/run.log 2>&1 < /dev/null &
for n in $(seq 1 15); do sleep 5; if grep -q "geometry 06 rc" near_r1/run.log; then break; fi; done
cat near_r1/run.log; cut -c1-1500 near_r1/geo.txt 2>/dev/null; tail -n 3 near_r1/geo/worker_00.err 2>/dev/null | cut -c1-300
echo START_DONE
