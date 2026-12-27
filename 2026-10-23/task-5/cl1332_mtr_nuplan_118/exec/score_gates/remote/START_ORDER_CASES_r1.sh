nvidia-smi --query-gpu=index,uuid,memory.free --format=csv,noheader
# label-free: 29 orders repeated, one action per forward, one process per seed; small job on the card that already runs the checks
set -uo pipefail
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
G=$P/score_gates_r2
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
W=$G/local_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
[ "$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 6656 ] || { echo "card memory"; exit 4; }
mkdir $G/order_cases_r1 || exit 5
cd $G/order_cases_r1
cat > order_cases.py <<'EOF_T'
"""Where do the largest order effects come from?  Correction 01 of 2026-12-25, items 1-3.  Label-free.
cases   repeats, one action per forward, every order of the registered list that changed the first choice, and the order with the largest coordinate difference
spread  counts of the over-line orders per window from the stored detail
usage: python -B order_cases.py cases --program P --job J --job-sha S --orders B10_ORDERS.json --orders-sha S --cert LEDGER_DIR --cert-sha S --b10 DIR --near ROWS.json --out OUT.json
       python -B order_cases.py spread --b10 DIR --near ROWS.json --out OUT.json        python -B order_cases.py selftest"""
import argparse
import collections
import io
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_evidence_mtr as G  # noqa: E402

need = G.need
KIND = {0: 'S0', 1: 'D', 2: 'R'}


def moved_by(a, b):
    """30 distances in mm between two trajectories"""
    d = a.astype(np.float64) - b.astype(np.float64)
    return 1000 * np.hypot(d[..., 0], d[..., 1])


def describe(old, new):
    """old, new: traj (64, 30, 2), probs (64,), kept_ids (6,), top1; the unpermuted and the permuted output of one action"""
    d = moved_by(new['traj'], old['traj'])
    q, f = np.unravel_index(int(d.argmax()), d.shape)
    a, b, kept = old['top1'], new['top1'], [int(x) for x in old['kept_ids']]
    p, r = old['probs'].astype(float), new['probs'].astype(float)
    scored = moved_by(new['traj'][b], old['traj'][a])
    return dict(max_mm=float(d[q, f]), at_candidate=int(q), at_frame=int(f) + 1, at_probability=float(p[q]), at_rank=int((p > p[q]).sum()) + 1, at_kept=int(q) in kept, at_is_first_choice=int(q) == a, mean_mm_of_that_candidate=float(d[q].mean()),
                first_choice_before=a, first_choice_after=b, switched=a != b, kept_changed=not np.array_equal(old['kept_ids'], new['kept_ids']), p_before=[float(p[a]), float(p[b])], p_after=[float(r[a]), float(r[b])],
                scored_mean_mm=float(scored.mean()), scored_max_mm=float(scored.max()), scored_end_mm=float(scored[-1]), old_choice_mean_mm=float(d[a].mean()), old_choice_max_mm=float(d[a].max()))


def cases(a):
    t0 = time.time()
    P = G.load_program(a.program)
    job = P.load_job(a.job, a.job_sha)
    need(job['kind'] == 'ledger' and job['packing'] == 'certificate' and job['batch'] == 1 and job['mode'] == 'real', 'not the one-action check job')
    detail = json.loads((Path(a.b10) / 'DETAIL.json').read_bytes())
    need(G.sha((Path(a.b10) / 'DETAIL.json').read_bytes()) == json.loads((Path(a.b10) / 'SUMMARY.json').read_text(encoding='utf-8'))['detail_sha256'], 'detail digest')
    stored = [r for r in detail['rows'] if r['informative']]
    near = {(r['window'], r['q'], r['order']): r['32'] for r in json.loads(Path(a.near).read_text(encoding='utf-8'))}
    largest = max(stored, key=lambda r: r['max_xy_m'])
    todo = [r for r in stored if not r['top1_same']] + ([largest] if largest['top1_same'] else [])
    raw = Path(a.orders).read_bytes()
    need(G.sha(raw) == a.orders_sha, 'order list digest')
    spec = json.loads(raw)['production']
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    rows = {r['window_id']: r for r in G.lines(job['windows_jsonl'], job['windows_jsonl_sha256'])}
    led = {r['window_id']: r for r in G.lines(Path(a.cert) / 'LEDGER.jsonl', a.cert_sha)}
    adapter, flags = P.build_adapter(E, job)

    def forward(fields, arrays, meta):
        o = adapter.forward({f: v[None] for f, v in fields.items()}, arrays, meta)
        return {k: np.asarray(o[k][0]) for k in ('traj', 'probs', 'kept_ids', 'kept_traj')} | dict(top1=int(o['top1'][0]))
    out, checks, last = [], collections.Counter(), None
    for r in sorted(todo, key=lambda r: (r['window'], r['q'], r['order'])):
        wid, q, n = r['window'], r['q'], r['order']
        if last != wid:
            _, windows = E.load_input(Path(job['inputs_root']) / wid / 'INPUT.json', rows[wid]['input_sha256'])
            (meta, arrays, _), = windows
            s0, cand = ({f: arrays[p + f] for f in G.FIELDS} for p in ('s0_', 'cand_'))
            actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
            data = (Path(a.cert) / led[wid]['file']).read_bytes()
            need(G.sha(data) == led[wid]['sha256'], 'certificate shard digest')
            with np.load(io.BytesIO(data), allow_pickle=False) as z:
                kept = {k: z[k] for k in ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1', 'a_type', 'o_slot', 'i_index')}
            last = wid
        built = {f: v[0] for f, v in E.editor.build_actions(s0, cand, [actions[q]]).items()}
        k = int(built['obj_trajs_mask'].any(axis=1).sum()) - 1
        order = G.orders_for(k)[n]
        need(spec['orders']['%s:%d' % (wid, q)] == G.orders_for(k), 'the four orders differ from the pinned list')
        base = forward(built, arrays, meta)
        checks['O1 base equals the certificate ledger'] += all(np.asarray(base[f]).tobytes() == kept[f][q].astype(np.asarray(base[f]).dtype).tobytes() for f in ('traj', 'probs', 'kept_ids', 'kept_traj')) and base['top1'] == int(kept['top1'][q])
        slots = [0, *order, *range(k + 1, G.SLOTS)]
        new = forward({f: v[slots] for f, v in built.items()}, arrays, meta)
        d = describe(base, new)
        m = near[wid, q, n]
        checks['O2 largest difference equals the stored one'] += G.gap({'traj': new['traj'][None]}, {'traj': base['traj'][None]}) == r['max_xy_m']
        checks['O3 switch and kept flags equal the stored ones'] += d['switched'] == (not r['top1_same']) and d['kept_changed'] == (not r['kept_same'])
        checks['O4 old first choice moved as in the neighbour run'] += abs(d['old_choice_mean_mm'] - 1000 * m['top1_mean_m']) < 1e-9 and abs(d['old_choice_max_mm'] - 1000 * m['top1_max_m']) < 1e-9
        out.append(dict(window=wid, q=q, order=n, kind=KIND[int(kept['a_type'][q])], slot=int(kept['o_slot'][q]), candidate=int(kept['i_index'][q]), is_largest=r is largest or (wid, q, n) == (largest['window'], largest['q'], largest['order']), **d))
        print('CASE', json.dumps(out[-1], sort_keys=True), flush=True)
    rules = {k: v == len(todo) for k, v in checks.items()}
    rules['O5 every switch and the largest order are there'] = sum(c['switched'] for c in out) == sum(not r['top1_same'] for r in stored) and sum(c['is_largest'] for c in out) == 1
    doc = dict(gate='ORDER_CASES', status='pass' if len(rules) == 5 and all(rules.values()) else 'fail', rules=rules, cases=out, flags=flags, seconds=round(time.time() - t0, 1), program_sha256=G.sha(Path(__file__).read_bytes()), job_sha256=a.job_sha, peak_reserved=int(torch.cuda.max_memory_reserved()), labels_read=False)
    G.new_json(a.out, doc)
    print('ORDER_CASES', doc['status'], json.dumps(rules, sort_keys=True), 'cases', len(out), 'peak', doc['peak_reserved'], flush=True)
    return 0 if doc['status'] == 'pass' else 3


def spread(rows, over, near):
    line = lambda r: r['max_xy_m'] > 1e-3
    per = collections.Counter({w: 0 for w in {r['window'] for r in rows}})
    per.update(r['window'] for r in rows if line(r))
    v = sorted(per.values(), reverse=True)
    first = collections.Counter({w: 0 for w in per})
    first.update(k[0] for k, m in near.items() if m['top1_mean_m'] > 1e-3 or not m['top1_same'])
    sw = [r for r in rows if not r['top1_same']]
    bins = [('0', 0, 0), ('1-16', 1, 16), ('17-64', 17, 64), ('65-111', 65, 111), ('112-128', 112, 128)]
    return dict(windows=len(per), orders=len(rows), orders_per_window=sorted({c for c in collections.Counter(r['window'] for r in rows).values()}), over=sum(v), windows_with_over=sum(x > 0 for x in v), by_count={n: sum(lo <= x <= hi for x in v) for n, lo, hi in bins}, sorted_counts=v,
                share_in_top10=sum(v[:10]) / max(sum(v), 1), listed=len(over), windows_in_listed=len({r['window'] for r in over}), listed_is_first_200=[(r['window'], r['q'], r['order']) for r in over] == [(r['window'], r['q'], r['order']) for r in rows if line(r)][:200],
                switch_orders=len(sw), switch_actions=len({(r['window'], r['q']) for r in sw}), switch_windows=len({r['window'] for r in sw}), switches_by_window=sorted(collections.Counter(r['window'] for r in sw).values(), reverse=True), windows_first_choice_over_1mm_or_switched=sum(x > 0 for x in first.values()))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('cases', 'spread', 'selftest'))
    for k in ('program', 'job', 'job-sha', 'orders', 'orders-sha', 'cert', 'cert-sha', 'b10', 'near', 'out'):
        p.add_argument('--' + k)
    a = p.parse_args()
    if a.what == 'cases':
        return cases(a)
    if a.what == 'spread':
        d, s = (json.loads((Path(a.b10) / n).read_bytes()) for n in ('DETAIL.json', 'SUMMARY.json'))
        near = {(r['window'], r['q'], r['order']): r['32'] for r in json.loads(Path(a.near).read_text(encoding='utf-8'))}
        doc = dict(spread([r for r in d['rows'] if r['informative']], s['over'], near), labels_read=False)
        G.new_json(a.out, doc)
        print('SPREAD', json.dumps(doc, sort_keys=True))
        return 0
    rng, ok = np.random.default_rng(1), {}
    t = np.cumsum(rng.normal(size=(64, 30, 2)), axis=1).astype(np.float32)
    pr = np.full(64, 0.4 / 62)
    pr[5], pr[9] = 0.31, 0.29
    old = dict(traj=t, probs=pr, kept_ids=np.array([5, 9, 1, 2, 3, 4]), top1=5)
    t2 = t.copy()
    t2[40, 17, 0] += 1.25
    d = describe(old, dict(old, traj=t2))
    ok['the place of the largest move is found'] = (d['at_candidate'], d['at_frame'], d['switched'], d['at_kept'], d['at_is_first_choice']) == (40, 18, False, False, False) and abs(d['max_mm'] - 1250) < 1e-3 and d['scored_mean_mm'] == 0
    p2 = pr.copy()
    p2[5], p2[9] = 0.29, 0.31
    d = describe(old, dict(old, probs=p2, top1=9))
    want = 1000 * np.linalg.norm(t[9].astype(float) - t[5].astype(float), axis=-1).mean()
    ok['a switch is measured between the two scored trajectories'] = d['switched'] and abs(d['scored_mean_mm'] - want) < 1e-6 and d['old_choice_mean_mm'] == 0 and d['max_mm'] == 0
    rows = [dict(window='a', q=0, order=n, max_xy_m=x, top1_same=n != 1) for n, x in enumerate((0.002, 0.5, 0.0, 0.0))] + [dict(window='b', q=0, order=n, max_xy_m=0.0, top1_same=True) for n in range(4)]
    s = spread(rows, rows[:2], {('a', 0, 1): dict(top1_mean_m=0.0, top1_same=False)})
    ok['over-line orders are counted per window'] = (s['over'], s['windows_with_over'], s['by_count']['0'], s['by_count']['1-16'], s['switch_windows'], s['listed_is_first_200']) == (2, 1, 1, 1, 1, True)
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', k)
    print('ORDER_CASES_SELFTEST', 'PASS' if all(ok.values()) else 'FAIL', len(ok))
    return 0 if all(ok.values()) else 3


if __name__ == '__main__':
    sys.exit(main())
EOF_T
cp $G/gate_evidence_mtr.py .
echo "6bbf84dc0b6bae1e69eb9b4c070b07411a08db2b9c48618b1b5d7df416f93523  order_cases.py" | sha256sum -c --quiet || exit 6
echo "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5  gate_evidence_mtr.py" | sha256sum -c --quiet || exit 6
CUDA_VISIBLE_DEVICES= $PY -B order_cases.py selftest | tail -n 1
cat > run.sh <<'EOF_R'
cd "$1" || exit 1
P=$2; E=$3; G=$4; L=$5; W=$6; PY=$7; CARD=$8
one() {
  S=$1; PG=$2; PS=$3; CS=$4
  CUDA_VISIBLE_DEVICES= $PY -B order_cases.py spread --b10 $G/b10_s$S --near $G/near_r1/f2_s$S/ROWS.json --out SPREAD_s$S.json > spread_s$S.txt 2> spread_s$S.err
  echo "$PS  $PG" | sha256sum -c --quiet || return 6
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$S PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD PYTHONPATH=$P/tools \
    $PY -B order_cases.py cases --program $PG --job $W/job_s$S.json --job-sha $(cat $W/job_s$S.sha) --orders $G/B10_ORDERS.json --orders-sha f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6 --cert $L/prod_certificate_s$S --cert-sha $CS --b10 $G/b10_s$S --near $G/near_r1/f2_s$S/ROWS.json --out CASES_s$S.json > cases_s$S.txt 2> cases_s$S.err
  echo "$(date -Is) $S $(tail -n 1 cases_s$S.txt | cut -c1-900) $(tail -n 1 cases_s$S.err | cut -c1-300)"
}
one 06 $P/tools/ledger_4090_r2.py 6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e 9de87ca7cb457f57824ccbff4b8968b5d4ab95a049d72277c5783442cf2597c8 &
one 07 $P/tools/ledger_4090_s07_pc.py 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79 387ac43b8ed28530978189e33acb4234a73fedcf14514d1815921794c624ebcf &
wait
echo "$(date -Is) CASES_END"
EOF_R
setsid nohup bash run.sh $PWD $P $E $G $L $W $PY $CARD > run.log 2>&1 < /dev/null &
for i in $(seq 1 45); do sleep 1; grep -q CASES_END run.log && break; done
cat run.log; cut -c1-1500 spread_s06.txt spread_s07.txt
echo START_END
