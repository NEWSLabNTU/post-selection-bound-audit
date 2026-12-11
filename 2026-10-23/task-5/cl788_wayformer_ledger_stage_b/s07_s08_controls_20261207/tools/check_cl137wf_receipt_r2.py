"""r2 (supersedes check_cl137wf_receipt.py r1: its output record repeated the keys request and plan, TypeError before writing). Independent recomputation of the CL137 port receipt from the downloaded ACTIONS.jsonl (plan rows W2, W4, W5).

Usage: check_cl137wf_receipt_r2.py <pc_run_dir> <RUN_REQUEST.json> <PLAN.json> <output_json>
<pc_run_dir> holds the downloaded ACTIONS.jsonl, WINDOWS.json, CL137WF_RECEIPT.json, LOADED.json, FORWARD_EVENTS.jsonl.
Does not import the port's code. Prints PASS/FAIL per check, writes <output_json> (exclusive), exits 0 only if all pass.
Tolerance is not judged here: actions outside tolerance are counted and reported by slot, never raised.
Two must-fail self-checks run on altered in-memory copies: one row's max_euclid_30 raised by 1e-3 m must break the
summary equality, and one row removed must break the count.
"""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import json, sys

K, BATCH = 31, 128


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def agg(sel):
    if not sel:
        return None
    return dict(actions=len(sel), max_euclid_30=max(r['max_euclid_30'] for r in sel), max_abs_xy_30=max(r['max_abs_xy_30'] for r in sel),
                max_euclid_60=max(r['max_euclid_60'] for r in sel), max_abs_xy_60=max(r['max_abs_xy_60'] for r in sel),
                max_abs_prob=max(r['max_abs_prob'] for r in sel), top1_changes=sum(bool(r['top1_change']) for r in sel),
                over_tolerance=sum(bool(r['over_tolerance']) for r in sel))


def summary_of(rows, tol, frames):
    worst, best = None, None
    for r in rows:                      # first row holding the maximum, in file order
        if best is None or r['max_euclid_30'] > best:
            worst, best = r, r['max_euclid_30']
    return dict(all=agg(rows), by_slot={str(o): agg([r for r in rows if r['o_slot'] == o]) for o in range(1, K + 1)},
                worst_action={k: worst[k] for k in ('window_id', 'o_slot', 'i_index', 'L_w', 'max_euclid_30', 'max_abs_xy_30')},
                tolerance_m=tol, frames=frames)


def checks(rows, receipt, req, plan, windows, events, loaded, files):
    out = []
    def c(name, ok, detail=None):
        out.append(dict(check=name, ok=bool(ok), detail=detail))
    tol = req['tolerance_m']
    c('C1 receipt digests of ACTIONS.jsonl and WINDOWS.json', receipt['actions_sha256'] == files['actions'] and receipt['windows_sha256'] == files['windows'],
      dict(actions=files['actions'], windows=files['windows']))
    c('C2 receipt bound to this request, plan and ledger', receipt['config_sha256'] == files['request'] and receipt['plan_sha256'] == files['plan']
      == req['plan_sha256'] and receipt['ledger_index_sha256'] == req['ledger']['index_sha256'] == plan['ledger_index_sha256'])
    n = len(rows)
    c('C3 row count', n == req['expected_replacements'] == plan['total_replacements'] == receipt['actions'],
      dict(rows=n, expected=req['expected_replacements'], plan=plan['total_replacements'], receipt=receipt['actions']))
    keys = [(r['window_id'], r['o_slot'], r['i_index']) for r in rows]
    pos = [(r['window_id'], r['ledger_position']) for r in rows]
    c('C4 unique (window, o, i) and unique ledger positions', len(set(keys)) == n and len(set(pos)) == n)
    order, per = [], defaultdict(list)
    for r in rows:
        if not order or order[-1] != r['window_id']:
            order.append(r['window_id'])
        per[r['window_id']].append(r)
    pw = plan['windows']
    ok5 = (len(order) == len(set(order)) == len(pw) == len(windows) == req['expected_windows'] == receipt['windows']
           and order == [w['window_id'] for w in pw] == [w['window_id'] for w in windows])
    bad5 = []
    for w, wr in zip(pw, windows):
        sel = per.get(w['window_id'], [])
        full = {(o, i) for o in range(1, K + 1) for i in range(w['L_w'])}
        if not (len(sel) == w['replacements'] == wr['replacements'] == K * w['L_w'] and wr['L_w'] == w['L_w']
                and {(r['o_slot'], r['i_index']) for r in sel} == full and all(r['L_w'] == w['L_w'] for r in sel)):
            bad5.append(w['window_id'])
    c('C5 windows contiguous, in plan order; per window all K x L_w actions, counts equal plan and WINDOWS.json', ok5 and not bad5, dict(bad=bad5[:5]))
    bad6 = [w for w, sel in per.items() if any(a['ledger_position'] >= b['ledger_position'] for a, b in zip(sel, sel[1:]))]
    c('C6 within each window, rows in increasing ledger position (ledger action order)', not bad6, dict(bad=bad6[:5]))
    fw = [e for e in events if e.get('event') == 'before_forward']
    byw = defaultdict(list)
    for e in fw:
        byw[e['window_id']].append(e)
    bad7 = []
    for idx, w in enumerate(pw):
        ev, m = byw.get(w['window_id'], []), w['replacements']
        want = [(s, min(BATCH, m - s)) for s in range(0, m, BATCH)]
        if [(e['start'], e['size']) for e in ev] != want or any(e['window'] != idx for e in ev):
            bad7.append(w['window_id'])
    c('C7 forwards per window at offsets 0,128,... covering every action once', not bad7 and len(fw) == sum(len(v) for v in byw.values()),
      dict(forward_events=len(fw), bad=bad7[:5]))
    bad8 = [k for k, r in zip(keys, rows) if r['top1_change'] != (r['top1_compact'] != r['top1_inplace'])
            or r['over_tolerance'] != (r['max_euclid_30'] > tol or r['top1_change'])
            or not (0 <= r['max_euclid_30'] <= r['max_euclid_60'] and 0 <= r['max_abs_xy_30'] <= r['max_abs_xy_60'])]
    c('C8 per-row flags agree with the row values', not bad8, dict(bad=[list(k) for k in bad8[:5]]))
    s = summary_of(rows, tol, receipt['summary']['frames'])
    c('C9 summary recomputed from ACTIONS.jsonl equals the receipt (all, by slot, worst action)', s == receipt['summary'] and s['frames'] == 30,
      None if s == receipt['summary'] else dict(recomputed_all=s['all'], receipt_all=receipt['summary']['all']))
    c('C10 status agrees with the over-tolerance count', receipt['status'] == ('within_tolerance' if s['all']['over_tolerance'] == 0 else 'outside_tolerance'),
      dict(status=receipt['status'], over_tolerance=s['all']['over_tolerance']))
    c('C11 last-slot identical inputs equal the plan', receipt['last_slot_identical_inputs'] == sum(w['last_slot_identical'] for w in pw),
      dict(receipt=receipt['last_slot_identical_inputs']))
    c('C12 LOADED model and request equal the receipt', loaded['model'] == receipt['model'] and loaded['config_sha256'] == files['request'])
    return out, s


def main():
    run, reqp, planp, outp = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
    rows = [json.loads(x) for x in (run / 'ACTIONS.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
    receipt = json.loads((run / 'CL137WF_RECEIPT.json').read_bytes())
    req, plan = json.loads(reqp.read_bytes()), json.loads(planp.read_bytes())
    windows = json.loads((run / 'WINDOWS.json').read_bytes())
    events = [json.loads(x) for x in (run / 'FORWARD_EVENTS.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
    loaded = json.loads((run / 'LOADED.json').read_bytes())
    files = dict(actions=sha(run / 'ACTIONS.jsonl'), windows=sha(run / 'WINDOWS.json'), request=sha(reqp), plan=sha(planp))
    result, s = checks(rows, receipt, req, plan, windows, events, loaded, files)
    raised = [dict(r) for r in rows]
    j = max(range(len(rows)), key=lambda q: (rows[q]['max_euclid_30'], -q))   # the worst row, so the raise must show in C9
    raised[j]['max_euclid_30'] = raised[j]['max_euclid_30'] + 1e-3
    raised[j]['max_euclid_60'] = max(raised[j]['max_euclid_60'], raised[j]['max_euclid_30'])
    raised[j]['over_tolerance'] = bool(raised[j]['max_euclid_30'] > req['tolerance_m'] or raised[j]['top1_change'])
    neg1 = {x['check']: x['ok'] for x in checks(raised, receipt, req, plan, windows, events, loaded, files)[0]}
    neg2 = {x['check']: x['ok'] for x in checks(rows[:j] + rows[j + 1:], receipt, req, plan, windows, events, loaded, files)[0]}
    c9 = [k for k in neg1 if k.startswith('C9')][0]
    c3 = [k for k in neg2 if k.startswith('C3')][0]
    result.append(dict(check='N1 must fail: one max_euclid_30 raised by 1e-3 m breaks C9', ok=neg1[c9] is False, detail=None))
    result.append(dict(check='N2 must fail: one row removed breaks C3', ok=neg2[c3] is False, detail=None))
    for x in result:
        print('PASS' if x['ok'] else 'FAIL', x['check'], json.dumps(x['detail'], sort_keys=True) if x['detail'] else '', flush=True)
    passed = sum(x['ok'] for x in result)
    over_by_slot = {o: v['over_tolerance'] for o, v in s['by_slot'].items() if v and v['over_tolerance']}
    record = dict(inputs=dict(run_dir=str(run), request_path=str(reqp), plan_path=str(planp), sha256=files), checks=result, passed=passed, total=len(result),
                  recomputed_summary=s, over_tolerance_by_slot=over_by_slot)
    with outp.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(record, f, indent=1, sort_keys=True); f.write('\n')
    print('CHECK_CL137WF_RECEIPT %d/%d' % (passed, len(result)), 'output', outp, sha(outp))
    return 0 if passed == len(result) else 1


if __name__ == '__main__':
    sys.exit(main())
