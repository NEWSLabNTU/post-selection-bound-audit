"""CL1076 step 5: the S0 rows of entry r4 on 118 against the S0 rows of the three 133 main ledgers. CPU, on the PC, no labels.

Usage: python -B compare_s0.py --table windows.jsonl --runs DIR --rows DIR --expected expected.json --r4 SHA --out OUT_PREFIX (new)
  --runs  holds <name>/S0_0.sqlite and <name>/receipt.json for s0_06a, s0_06b, s0_07, s0_08 (pulled from 118)
  --rows  holds s0_rows_<seed>.gz and s0_meta_<seed>.json (read-only from 133; stream format of the 12-11 fetch)
Properties (CL1076 section 4):
  KEYS      the window table, the ledger and the run hold the same 5,858 window ids, exactly one S0 row each.
  IDENTITY  every ledger row: model densetnt, the seed asked, the weight digest of the weight used on 118, and the
            window's own sdc_id, anchor and roster order from the window table; ledger metadata the same seed and weight;
            run metadata: seed, weight digest, entry digest r4, predictor model, window-table digest.
  VALUES    per window the largest absolute difference over the six modes, the first 30 steps and x/y (modes not
            reordered), the first-choice index, the largest score difference. A measurement: no threshold stops it.
  SELF      the two processes of seed 06 on 118: rows bitwise equal.
Negative controls, on in-memory copies, per seed: one row missing must fail KEYS; the rows of another seed must fail
IDENTITY; one coordinate moved by 2e-3 m must raise the count over 1e-3 m by one; two windows swapped must fail IDENTITY
and, with the window's own fields repaired, must both be counted over 1e-3 m.
Exit 0 when KEYS, IDENTITY and all negative controls hold; the measurements never change the exit code.
"""
import argparse, csv, gzip, hashlib, json, sqlite3, struct, sys
from pathlib import Path
import numpy as np

ap = argparse.ArgumentParser()
for a in ('--table', '--runs', '--rows', '--expected', '--out'):
    ap.add_argument(a, type=Path, required=True)
ap.add_argument('--r4', required=True)
args = ap.parse_args()
OUT = {k: Path(f'{args.out}{k}') for k in ('.txt', '.json', '_windows.csv')}
assert not any(p.exists() for p in OUT.values())
TABLE_SHA = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
SEEDS = {20261006: 's0_06a', 20261007: 's0_07', 20261008: 's0_08'}
LIMITS = (1e-3, 1e-4, 1e-5)
Q = (0.5, 0.9, 0.99, 0.999, 1.0)
lines, bad = [], []


def say(x):
    lines.append(x); print(x, flush=True)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


assert sha(args.table) == TABLE_SHA
table = {r['window_id']: r for r in (json.loads(x) for x in args.table.read_text(encoding='utf-8').splitlines())}
assert len(table) == 5858
weights = json.loads(args.expected.read_text())['weights']


def ledger(seed):
    """list of (header fields, xy60 bytes, scores bytes); header = the 11 leading columns"""
    out, h = [], hashlib.sha256()
    with gzip.open(args.rows / f's0_rows_{seed}.gz', 'rb') as f:
        while True:
            lens = f.read(12)
            if not lens:
                break
            a, b, c = struct.unpack('<III', lens)
            body = f.read(a + b + c); assert len(body) == a + b + c
            h.update(lens + body)
            out.append((json.loads(body[:a]), body[a:a + b], body[a + b:]))
    return out, h.hexdigest(), json.loads((args.rows / f's0_meta_{seed}.json').read_text())


def run(name):
    p = args.runs / name
    rec = json.loads((p / 'receipt.json').read_text())
    assert rec['arms']['S0_0']['sha256'] == sha(p / 'S0_0.sqlite'), name
    db = sqlite3.connect(f'file:{(p / "S0_0.sqlite").as_posix()}?mode=ro', uri=True)
    meta = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
    rows = db.execute('SELECT window_id, key, top_index, xy30, scores FROM rows').fetchall()
    db.close()
    return rows, meta, rec


def check_keys(led, rows):
    """failures of KEYS"""
    f = []
    a, b = [r[0][3] for r in led], [r[0] for r in rows]
    if len(a) != 5858 or len(set(a)) != 5858 or set(a) != set(table):
        f.append(f'ledger rows {len(a)} distinct {len(set(a))} missing {len(set(table) - set(a))} extra {len(set(a) - set(table))}')
    if any(r[0][6] != 'S0' for r in led):
        f.append('ledger action other than S0')
    if len(b) != 5858 or len(set(b)) != 5858 or set(b) != set(table):
        f.append(f'run rows {len(b)} distinct {len(set(b))}')
    if any(r[1] != 'S0' for r in rows):
        f.append('run key other than S0')
    return f


def check_identity(seed, led, lmeta, rmeta, rec):
    """failures of IDENTITY"""
    f, w = [], weights[str(seed)]['sha256']
    n = sum((r[0][0], r[0][1], r[0][2]) != ('densetnt', seed, w) for r in led)
    if n:
        f.append(f'{n} ledger rows with another model, seed or weight')
    n = sum(r[0][3] not in table or (r[0][4], r[0][5], json.loads(r[0][7]) if isinstance(r[0][7], str) else r[0][7]) !=
            (table[r[0][3]]['sdc_id'], table[r[0][3]]['anchor'], table[r[0][3]]['roster']) for r in led)
    if n:
        f.append(f'{n} ledger rows whose sdc_id, anchor or roster is not the window\'s')
    for k, got, want in (('ledger seed', lmeta.get('seed'), seed), ('ledger weight', lmeta.get('checkpoint_sha256'), w),
                         ('ledger table', lmeta.get('action_table_sha256'), TABLE_SHA), ('run seed', rmeta['seed'], seed),
                         ('run weight', rmeta['checkpoint_sha256'], w), ('run entry', rmeta['n0_sha256'], args.r4), ('receipt entry', rec['n0_sha256'], args.r4),
                         ('run predictor', rmeta['predictor'], 'model'), ('run table', rmeta['action_table_sha256'], TABLE_SHA), ('run product', rmeta['product'], 'S0')):
        if got != want:
            f.append(f'{k} {got!r} expected {want!r}')
    return f


def measure(led, rows):
    """{window: dict(max, top_ledger, top_run, score, bitwise, mode, step, axis, mode_is_top)}"""
    run_by = {r[0]: r for r in rows}; out = {}
    for head, xy, sc in led:
        _, _, top, rxy, rsc = run_by[head[3]]
        a = np.frombuffer(xy, '<f8').reshape(6, 60, 2)[:, :30]; b = np.frombuffer(rxy, '<f8').reshape(6, 30, 2)
        d = np.abs(a - b); m, s, c = (int(v) for v in np.unravel_index(int(d.argmax()), d.shape))
        sa, sb = np.frombuffer(sc, '<f8'), np.frombuffer(rsc, '<f8')
        out[head[3]] = dict(max=float(d.max()), top_ledger=int(head[10]), top_run=int(top), score=float(np.abs(sa - sb).max()),
                            bitwise=a.tobytes() == rxy and sc == rsc and head[10] == top, mode=m, step=s, axis='xy'[c],
                            mode_is_top=m == head[10], max_top_mode=float(d[head[10]].max()))
    return out


def over(me, lim=1e-3):
    return sum(v['max'] > lim for v in me.values())


def verdict(name, fails):
    say(f'{name} {"PASS" if not fails else "FAIL"} {fails if fails else ""}'.rstrip())
    if fails:
        bad.append(name)


def negative(name, ok, detail):
    say(f'NEGATIVE {name} {"fails as required" if ok else "DID NOT FAIL"} {detail}')
    if not ok:
        bad.append('negative ' + name)


result, data, csv_rows = {}, {s: ledger(s) for s in SEEDS}, []
for seed, name in SEEDS.items():
    led, stream, lmeta = data[seed]
    rows, rmeta, rec = run(name)
    say(f'SEED {seed} run {name} ledger_rows {len(led)} stream_sha256 {stream} run_rows {len(rows)} run_sqlite_sha256 {rec["arms"]["S0_0"]["sha256"]}')
    verdict(f'KEYS {seed}', check_keys(led, rows))
    verdict(f'IDENTITY {seed}', check_identity(seed, led, lmeta, rmeta, rec))
    me = measure(led, rows)
    v = np.asarray([x['max'] for x in me.values()]); s = np.asarray([x['score'] for x in me.values()])
    flips = [w for w, x in me.items() if x['top_ledger'] != x['top_run']]
    res = dict(windows=len(me), bitwise_equal=sum(x['bitwise'] for x in me.values()), over={f'{l:g}': int((v > l).sum()) for l in LIMITS}, top_differs=len(flips),
               gate_R_fail=sum(x['max'] > 1e-3 or x['top_ledger'] != x['top_run'] for x in me.values()),
               xy_quantiles_m={str(q): float(np.quantile(v, q)) for q in Q}, score_max=float(s.max()), score_quantiles={str(q): float(np.quantile(s, q)) for q in Q})
    say(f'VALUES {seed} ' + json.dumps(res))
    for w in sorted((w for w in me if me[w]['max'] > 1e-3 or w in flips), key=lambda w: -me[w]['max']):
        x = me[w]
        say(f'OVER {seed} {w} max_m {x["max"]:.6g} mode {x["mode"]} step {x["step"]} axis {x["axis"]} is_top_mode {x["mode_is_top"]} max_in_top_mode_m {x["max_top_mode"]:.6g} '
            f'top_ledger {x["top_ledger"]} top_run {x["top_run"]} score_diff {x["score"]:.3g} N {len(table[w]["roster"]) - 1} L {len(table[w]["outside"])}')
    result[seed] = dict(res, over_windows=[w for w in me if me[w]['max'] > 1e-3], top_differs_windows=flips)
    csv_rows += [(seed, w, repr(x['max']), x['mode'], x['step'], x['axis'], x['mode_is_top'], repr(x['max_top_mode']), x['top_ledger'], x['top_run'], repr(x['score']), x['bitwise']) for w, x in me.items()]
    # negative controls ---------------------------------------------------------------------------------------------
    f = check_keys(led[:-1], rows); negative(f'{seed} S0-missing-row', bool(f), f)
    other = 20261007 if seed != 20261007 else 20261006
    f = check_identity(seed, data[other][0], lmeta, rmeta, rec); negative(f'{seed} S0-wrong-seed-rows', bool(f), f)
    low = [i for i, r in enumerate(led) if me[r[0][3]]['max'] <= 1e-4][:2]
    head, xy, sc = led[low[0]]; x = np.frombuffer(xy, '<f8').copy(); x[17] += 2e-3
    n = over(measure(led[:low[0]] + [(head, x.tobytes(), sc)] + led[low[0] + 1:], rows))
    negative(f'{seed} S0-one-coordinate-2e-3', n == over(me) + 1, f'over {over(me)} -> {n}')
    i, k = low; sw = list(led)
    sw[i] = (led[k][0][:3] + [led[i][0][3]] + led[k][0][4:], led[k][1], led[k][2]); sw[k] = (led[i][0][:3] + [led[k][0][3]] + led[i][0][4:], led[i][1], led[i][2])
    f = check_identity(seed, sw, lmeta, rmeta, rec)
    sw[i] = (led[i][0], led[k][1], led[k][2]); sw[k] = (led[k][0], led[i][1], led[i][2])
    ms = measure(sw, rows); both = [ms[led[q][0][3]]['max'] > 1e-3 for q in (i, k)]
    negative(f'{seed} S0-swapped-windows', bool(f) and all(both), f'identity {f} both_counted {both}')
a, ma, _ = run('s0_06a'); b, mb, _ = run('s0_06b')
A, B = ({r[0]: r[2:] for r in x} for x in (a, b))
assert ma['checkpoint_sha256'] == mb['checkpoint_sha256'] and set(A) == set(B)
same = sum(A[w] == B[w] for w in A)
worst = max(float(np.abs(np.frombuffer(A[w][1], '<f8') - np.frombuffer(B[w][1], '<f8')).max()) for w in A)
result['self_06'] = dict(rows=len(A), bitwise_equal=same, max_abs_m=worst)
say('SELF 20261006 two processes on 118 ' + json.dumps(result['self_06']))
w = sorted(A)[0]; y = bytearray(A[w][1]); y[0] ^= 1
negative('self one bit', (A[w][0], bytes(y), A[w][2]) != B[w], '')
say(f'SCRIPT {sha(__file__)} numpy {np.__version__}')
say('RESULT ' + ('PASS keys, identity and negative controls' if not bad else f'FAIL {bad}'))
OUT['.txt'].write_bytes(('\n'.join(lines) + '\n').encode())
OUT['.json'].write_text(json.dumps(result, indent=1))
with OUT['_windows.csv'].open('w', newline='') as f:
    c = csv.writer(f); c.writerow('seed window_id max_abs_m mode step axis mode_is_top max_in_top_mode_m top_ledger top_run score_diff bitwise'.split()); c.writerows(csv_rows)
sys.exit(0 if not bad else 1)
