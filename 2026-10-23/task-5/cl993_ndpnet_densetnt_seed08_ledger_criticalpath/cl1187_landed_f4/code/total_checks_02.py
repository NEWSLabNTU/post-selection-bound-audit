"""Total of the all-window checks. Usage: total_checks.py <config.json> <out.json, new>
Expected counts are computed here from the window table alone. PASS: the shards hold every one of the 5,858 windows once; every result file is PASS, written by the bound programs, over exactly its shard's windows, with all its must-fail cases failing as required; and the sums of inputs, draws, rows and records equal the expected counts. Four must-fail cases of this program itself."""
import copy, hashlib, json, re, sys
from pathlib import Path
C = json.loads(Path(sys.argv[1]).read_text()); J = Path(C['job']); raw = (Path(C['inputs']) / 'windows.jsonl').read_bytes(); assert hashlib.sha256(raw).hexdigest() == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
size = {r['window_id']: (len(r['roster']) - 1, len(r['outside'])) for r in map(json.loads, raw.decode().splitlines())}; whole = C.get('windows_expected', 5858)
arms = C['arms'].split(','); nd = len(C['deltas'].split(',')); per = dict(main=lambda n, L: 1 + 2 * n + n * L, S0=lambda n, L: 1, N2=lambda n, L: 1 + n + n * L, N1=lambda n, L: n * L, N1b=lambda n, L: n * L); arm_file = {a.split(':')[0] + f"_{float(a.split(':')[1]):g}": a.split(':')[0] for a in arms}
def expected(wins):
    s = [size[w] for w in wins]; q = {k: sum(f(*x) for x in s) for k, f in per.items()}; e = dict(P_inputs=2 * q['N1'] + q['N2'], T_inputs=2 * nd * q['N1'] + 2 * q['N2'], U_draws=8 * q['N1'] + 2 * len(wins)); e['digest_checks'] = e['T_inputs']
    return e, {a: q[p] for a, p in arm_file.items()}, sum((len(wins) if p == 'N2' else q[p]) for a, p in arm_file.items() if not a.endswith('_0'))
tags = [x.split()[1][:-4] for x in (J / 'lists/LIST').read_text().splitlines()]
def load():
    out = {}
    for t in tags:
        o = Path((J / 'done' / t).read_text().split()[1]); out[t] = dict(wins=(J / f'lists/{t}.txt').read_text().split(), **{k: json.loads((o / f'{k}.json').read_text()) for k in ('ptu', 'k', 'd')})
    return out
def judge(R):
    bad, seen, tot, rows, rec = [], [], {}, {}, 0; dg = C['digests']
    for t, r in R.items():
        w = r['wins']; seen += w; p, k, d = r['ptu'], r['k'], r['d']; e, ek, ed = expected(w)
        if not (p['result'] == k['result'] == d['result'] == 'PASS'): bad.append((t, 'result'))
        if not (p['windows'] == k['windows'] == d['windows'] == w): bad.append((t, 'windows'))
        if not (p['n0_sha256'] == d['n0_sha256'] == d['run_n0_sha256'] == dg['code/n0_ledger_r7.py'] and p['checks_sha256'] == dg['code/n0_checks_r7.py'] and d['check_sha256'] == dg['code/n0_landed_check_r4.py']): bad.append((t, 'program'))
        if p['failures'] or k['failures'] or d['failures'] or p['deltas_T'] != [float(x) for x in C['deltas'].split(',')]: bad.append((t, 'failures or amplitudes'))
        n = [p['negatives'].get(x) for x in ('P', 'P_N2', 'T', 'T_N2', 'U', 'digest')] + [k['negatives'].get(x) for x in ('swap', 'missing_key')] + [d['negatives'].get('single_field')]
        if set(n) != {'fails as required'}: bad.append((t, 'must-fail cases'))
        if p['counts'] != e: bad.append((t, 'P T U counts', p['counts'], e))
        if {a: v['rows'] for a, v in k['arms'].items()} != ek or any(v['rows'] != v['expected'] or v['failures'] for v in k['arms'].values()): bad.append((t, 'K rows'))
        if d['counts']['records'] != ed or any(v['failures'] for v in d['arms'].values()): bad.append((t, 'D records', d['counts']['records'], ed))
        for a, v in p['counts'].items(): tot[a] = tot.get(a, 0) + v
        for a, v in k['arms'].items(): rows[a] = rows.get(a, 0) + v['rows']
        rec += d['counts']['records']
    if len(seen) != len(set(seen)) or len(seen) != whole or not set(seen) <= set(size): bad.append(('windows', len(seen), len(set(seen))))
    e, ek, ed = expected(list(size) if whole == 5858 else seen)
    if tot != e or rows != ek or rec != ed: bad.append(('totals',))
    return bad, tot, rows, rec
R = load(); bad, tot, rows, rec = judge(R); neg = {}
t0 = tags[0]; X = copy.deepcopy(R); X.pop(t0); neg['one_shard_missing'] = judge(X)[0]; X = copy.deepcopy(R); X['again'] = X[t0]; neg['one_shard_twice'] = judge(X)[0]; X = copy.deepcopy(R); X[t0]['ptu']['counts']['T_inputs'] -= 1; neg['one_input_less'] = judge(X)[0]; X = copy.deepcopy(R); X[t0]['k']['negatives']['swap'] = 'DID NOT FAIL'; neg['a_must_fail_case_passed'] = judge(X)[0]
neg = {k: 'fails as required' if v else 'DID NOT FAIL' for k, v in neg.items()}; ok = not bad and set(neg.values()) == {'fails as required'}
res = dict(result='PASS' if ok else 'FAIL', shards=len(R), windows=sum(len(r['wins']) for r in R.values()), counts=tot, K_rows=rows, D_records=rec, negatives=neg, bad=[list(map(str, b))[:5] for b in bad[:20]], hours=round(sum(r['ptu']['seconds'] + r['d']['seconds'] for r in R.values()) / 3600, 2))
Path(sys.argv[2]).open('x').write(json.dumps(res, indent=1)); print('TOTAL_CHECKS', json.dumps(res)); sys.exit(0 if ok else 5)
