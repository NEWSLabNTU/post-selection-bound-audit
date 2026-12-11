"""r2 (tests check_cl137wf_receipt_r2.py; r1 tested r1). Local fixture test of tools/check_cl137wf_receipt_r2.py (own tool). Synthetic rows only; no server data.

The fixture's receipt summary is made by the port's own summarize() (cl137wf/package/cl137wf_s07.py), so the checker's
independent recomputation is tested against the producer. Cases:
  T1 consistent fixture with two actions outside tolerance and one Top-1 change -> all PASS, exit 0 (recorded, not raised)
  T2 receipt summary altered                      -> C9 FAIL, exit 1
  T3 two rows of one window swapped (digests kept) -> C6 FAIL, exit 1
  T4 one forward event at a wrong offset          -> C7 FAIL, exit 1
Usage: test_check_cl137wf_receipt_r2.py <scratch_dir>
"""
from pathlib import Path
from hashlib import sha256
import json, random, subprocess, sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'cl137wf' / 'package'))
from cl137wf_s07 import summarize  # noqa: E402  the producer's summary

TOOL = HERE / 'check_cl137wf_receipt_r2.py'
scratch = Path(sys.argv[1]); scratch.mkdir(parents=True, exist_ok=False)
TOL, K = 0.001, 31


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def dump(p, v):
    with Path(p).open('w', encoding='utf-8', newline='\n') as f:
        json.dump(v, f, sort_keys=True); f.write('\n')


def lines(p, rows):
    with Path(p).open('w', encoding='utf-8', newline='\n') as f:
        for r in rows:
            f.write(json.dumps(r, sort_keys=True) + '\n')


def fixture(case):
    d = scratch / case; d.mkdir()
    rnd = random.Random(20261007)
    wins = [('w_a', 1), ('w_b', 5)]
    rows, events = [], []
    for n, (wid, L) in enumerate(wins):
        pos = 1 + K
        for o in range(1, K + 1):
            for i in range(L):
                e30 = rnd.uniform(0, 4e-4); xy30 = e30 * 0.8
                r = dict(window_id=wid, L_w=L, o_slot=o, i_index=i, ledger_position=pos, max_euclid_30=e30, max_abs_xy_30=xy30,
                         max_euclid_60=e30 * 1.5, max_abs_xy_60=xy30 * 1.5, max_abs_all_parameters=e30 * 2, max_abs_prob=rnd.uniform(0, 1e-5),
                         top1_compact=0, top1_inplace=0, top1_change=False, compact_top1_margin=0.3)
                pos += 1
                rows.append(r)
        m = K * L
        events += [dict(at='x', event='before_forward', window=n, window_id=wid, start=s, size=min(128, m - s)) for s in range(0, m, 128)]
    rows[40].update(max_euclid_30=2.5e-3, max_euclid_60=3e-3)                 # outside tolerance by distance
    rows[100].update(top1_inplace=1, top1_change=True)                          # outside tolerance by Top-1
    for r in rows:
        r['over_tolerance'] = bool(r['max_euclid_30'] > TOL or r['top1_change'])
    if case == 'T3':
        rows[60], rows[61] = rows[61], rows[60]
    if case == 'T4':
        events[-1] = dict(events[-1], start=events[-1]['start'] + 1)
    plan = dict(windows=[dict(window_id=w, L_w=L, replacements=K * L, ledger_shard_sha256='s' * 64, last_slot_identical=L) for w, L in wins],
                total_replacements=K * 6, ledger_index_sha256='l' * 64)
    dump(d / 'PLAN.json', plan)
    req = dict(tolerance_m=TOL, plan_sha256=sha(d / 'PLAN.json'), ledger=dict(index_sha256='l' * 64), expected_replacements=K * 6, expected_windows=2)
    dump(d / 'RUN_REQUEST.json', req)
    run = d / 'run'; run.mkdir()
    lines(run / 'ACTIONS.jsonl', rows)
    lines(run / 'FORWARD_EVENTS.jsonl', events)
    dump(run / 'WINDOWS.json', [dict(window_id=w, L_w=L, replacements=K * L, outputs_sha256='o' * 64) for w, L in wins])
    dump(run / 'LOADED.json', dict(model=dict(checkpoint='c'), config_sha256=sha(d / 'RUN_REQUEST.json')))
    s = summarize(sorted(rows, key=lambda r: (r['window_id'], r['ledger_position'])) if case == 'T3' else rows, TOL)
    if case == 'T2':
        s['all']['max_euclid_30'] += 1e-9
    receipt = dict(status='within_tolerance' if s['all']['over_tolerance'] == 0 else 'outside_tolerance', summary=s, windows=2, actions=len(rows),
                   model=dict(checkpoint='c'), config_sha256=sha(d / 'RUN_REQUEST.json'), ledger_index_sha256='l' * 64, plan_sha256=sha(d / 'PLAN.json'),
                   actions_sha256=sha(run / 'ACTIONS.jsonl'), windows_sha256=sha(run / 'WINDOWS.json'), last_slot_identical_inputs=6)
    dump(run / 'CL137WF_RECEIPT.json', receipt)
    return d


results = []
for case, want_rc, want_fail in (('T1', 0, None), ('T2', 1, 'C9'), ('T3', 1, 'C6'), ('T4', 1, 'C7')):
    d = fixture(case)
    p = subprocess.run([sys.executable, '-I', '-B', str(TOOL), str(d / 'run'), str(d / 'RUN_REQUEST.json'), str(d / 'PLAN.json'), str(d / 'CHECK.json')],
                       capture_output=True, text=True)
    fails = [x.split()[1] for x in p.stdout.splitlines() if x.startswith('FAIL ')]
    ok = p.returncode == want_rc and (fails == [] if want_fail is None else fails == [want_fail])
    if case == 'T1':
        rec = json.loads((d / 'CHECK.json').read_bytes())
        ok = ok and rec['over_tolerance_by_slot'] != {} and rec['recomputed_summary']['all']['over_tolerance'] == 2
    results.append(ok)
    print('PASS' if ok else 'FAIL', case, 'rc', p.returncode, 'fails', fails, p.stderr.strip()[-300:], flush=True)
print('SUMMARY %d/%d' % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
