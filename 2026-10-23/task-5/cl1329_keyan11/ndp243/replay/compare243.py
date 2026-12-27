"""Research 11, SUPP_KEYAN11_243_NDPNET_REPLAY_20261219 (fc069b97). Compares replays of one shard with each other, with the
original rows and with the reference of the original check. CPU, every input read-only, zero amplitude, no labels.
Usage: python -B compare243.py <spec.json> <out.json, new>
spec: list of shards, each {name, product, orig, formal, s0, windows_file, bad, control, whole: {tag: run folder}, pair: {tag: run folder}, anomalous: expected count or null}
  orig, whole, pair: run folders of entry r5 (<product>_0.sqlite with rows and tail, timing.jsonl); formal / s0: the reference the original check used
  (N1: the formal S0 row of the window; N2: the formal row of the same action).
Per row and pair: largest coordinate difference over 60 frames and over the first 30, largest score difference in units of 2^-24, same first choice.
KEYS, IDENTITY and INPUT faults end with code 2 and no reading. Prints counts and differences only, never a coordinate."""
import itertools, json, sqlite3, sys
from pathlib import Path
import numpy as np

U = 2.0 ** -24
LIMIT, NOTE = 1e-3, 1e-4


class Fault(Exception):
    pass


def ro(p):
    return sqlite3.connect(f'file:{Path(p).as_posix()}?mode=ro', uri=True)


def meta(db):
    return {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}


def window(db, w):  # keys sorted, top [n], xy [n,6,60,2], scores [n,6]
    a = db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=? ORDER BY key', (w,)).fetchall()
    b = dict(db.execute('SELECT key, xy FROM tail WHERE window_id=?', (w,)))
    if {x[0] for x in a} != set(b): raise Fault(f'KEYS {w}: rows and tail differ')
    if not a: return [], None, None, None
    xy = np.concatenate([np.stack([np.frombuffer(x[2], '<f8').reshape(6, 30, 2) for x in a]), np.stack([np.frombuffer(b[x[0]], '<f8').reshape(6, 30, 2) for x in a])], axis=2)
    return [x[0] for x in a], np.array([x[1] for x in a]), xy, np.stack([np.frombuffer(x[3], '<f8') for x in a])


def reference(shard, w, keys, f, s0):
    n = len(keys)
    if shard['product'] == 'N1':
        i = s0['at'][w]
        return np.repeat(s0['top'][i:i + 1], n), np.repeat(s0['xy'][i:i + 1], n, 0), np.repeat(s0['scores'][i:i + 1], n, 0)
    fr = {q[0]: q[1:] for q in f.execute('SELECT action, top_index, xy60, scores FROM predictions WHERE window_id=?', (w,))}
    if set(keys) - set(fr): raise Fault(f'KEYS {w}: reference rows missing')
    return np.array([fr[k][0] for k in keys]), np.stack([np.frombuffer(fr[k][1], '<f8').reshape(6, 60, 2) for k in keys]), np.stack([np.frombuffer(fr[k][2], '<f8') for k in keys])


def differ(a, b):  # (d60, d30, score units, same first choice) per row
    d = np.abs(a[1] - b[1])
    return d.reshape(len(d), -1).max(1), d[:, :, :30].reshape(len(d), -1).max(1), np.abs(a[2] - b[2]).max(1) / U, a[0] == b[0]


def gap(scores):  # first minus second largest score, in units of 2^-24
    s = np.sort(scores, 1)
    return (s[:, -1] - s[:, -2]) / U


def summary(q):
    d60, d30, ds, same = (np.concatenate([x[i] for x in q]) for i in range(4)) if q else (np.empty(0),) * 4
    if not len(d60): return dict(rows=0)
    return dict(rows=len(d60), max_d60_mm=float(d60.max() * 1e3), median_d60_mm=float(np.median(d60) * 1e3), max_d30_mm=float(d30.max() * 1e3), max_score_units=float(ds.max()), median_score_units=float(np.median(ds)),
                other_first_choice=int((~same.astype(bool)).sum()), over_1e3=int((d60 > LIMIT).sum()), over_1e4=int((d60 > NOTE).sum()), all_equal=int(((d60 == 0) & (ds == 0) & same.astype(bool)).sum()))


def kind(a, b, shard):
    t = [('orig' if x == 'orig' else 'ref' if x == 'ref' else 'whole' if x in shard['whole'] else 'pair') for x in (a, b)]
    return '-'.join(t)


def one(shard):
    reps = {**shard['whole'], **shard['pair']}
    runs = {'orig': shard['orig'], **reps}
    dbs = {t: ro(Path(p) / f"{shard['product']}_0.sqlite") for t, p in runs.items()}
    m0 = meta(dbs['orig'])
    for t in reps:
        m = meta(dbs[t])
        bad = sorted(k for k in set(m) | set(m0) if m.get(k) != m0.get(k))
        if bad: raise Fault(f'IDENTITY {shard["name"]} {t}: {bad}')
    wins = Path(shard['windows_file']).read_text().split()
    two = [w for w in wins if w in (shard['bad'], shard['control'])]
    if len(two) != 2: raise Fault('KEYS the two windows are not in the list')
    digests = {}
    for t, p in runs.items():
        s = [(x['window_id'], x['digest']) for x in map(json.loads, (Path(p) / 'timing.jsonl').read_text().splitlines()) if x['arm'] == 'window_setup']
        if [w for w, _ in s] != (two if t in shard['pair'] else wins): raise Fault(f'KEYS {shard["name"]} {t}: windows done are not the list')
        digests[t] = dict(s)
    for t in reps:
        bad = [w for w, d in digests[t].items() if digests['orig'][w] != d]
        if bad: raise Fault(f'INPUT {shard["name"]} {t}: window digests differ {bad[:3]}')
    f = ro(Path(shard['formal']) / 'predictions.sqlite') if shard['product'] == 'N2' else None
    s0 = None
    if shard['product'] == 'N1':
        z = np.load(shard['s0'])
        s0 = dict(at={w: i for i, w in enumerate(z['windows'].tolist())}, top=z['top'], xy=z['xy'], scores=z['scores'])
    pairs = [('orig', 'ref')] + [(t, 'orig') for t in reps] + [(t, 'ref') for t in reps] + list(itertools.combinations(reps, 2))
    groups = ('anomalous', 'rest_of_anomalous_window', 'control_window', 'other_windows')
    acc = {p: {g: [] for g in groups} for p in pairs}
    rows, gaps_control = [], {}
    n_rows = 0
    for w in wins:
        here = {t: window(dbs[t], w) for t in runs if w in two or t not in shard['pair']}
        keys = here['orig'][0]
        for t, v in here.items():
            if v[0] != keys: raise Fault(f'KEYS {shard["name"]} {t} {w}: {len(v[0])} keys, original {len(keys)}')
        if not keys: continue
        n_rows += len(keys)
        val = {t: v[1:] for t, v in here.items()}
        val['ref'] = reference(shard, w, keys, f, s0)
        q0 = differ(val['orig'], val['ref'])
        odd = ((q0[0] > LIMIT) | ~q0[3]) if w == shard['bad'] else np.zeros(len(keys), bool)
        got = {}
        for a, b in pairs:
            if a not in val or b not in val: continue
            q = differ(val[a], val[b])
            got[(a, b)] = q
            if w == shard['bad']:
                acc[(a, b)]['anomalous'].append([x[odd] for x in q]); acc[(a, b)]['rest_of_anomalous_window'].append([x[~odd] for x in q])
            else:
                acc[(a, b)]['control_window' if w == shard['control'] else 'other_windows'].append(q)
        if w == shard['bad']:
            for i in np.flatnonzero(odd).tolist():
                rows.append(dict(key=keys[i], gap_units={t: float(gap(v[2][i:i + 1])[0]) for t, v in val.items()},
                                 pairs={f'{a}|{b}': dict(kind=kind(a, b, shard), d60_mm=float(q[0][i] * 1e3), d30_mm=float(q[1][i] * 1e3), score_units=float(q[2][i]), same_first_choice=bool(q[3][i])) for (a, b), q in got.items()}))
        if w == shard['control']:
            gaps_control = {t: float(gap(v[2]).min()) for t, v in val.items()}
    if shard['anomalous'] is not None and len(rows) != shard['anomalous']: raise Fault(f'KEYS {shard["name"]}: {len(rows)} anomalous rows, expected {shard["anomalous"]}')
    mutual = [p for r in rows for k, p in r['pairs'].items() if 'orig' not in p['kind'] and 'ref' not in p['kind']]
    scatter = [p for p in mutual if not p['same_first_choice'] or p['d60_mm'] > LIMIT * 1e3]
    quiet = bool(mutual) and all(p['same_first_choice'] and p['d60_mm'] <= NOTE * 1e3 for p in mutual)
    still = bool(rows) and all(not p['same_first_choice'] or p['d60_mm'] > LIMIT * 1e3 for r in rows for p in r['pairs'].values() if p['kind'] in ('whole-orig', 'pair-orig'))
    verdict = 'SCATTERS' if scatter else 'NOT_REPRODUCED' if quiet and still else 'BETWEEN'
    return dict(name=shard['name'], product=shard['product'], rows_compared=n_rows, windows=len(wins), replays=sorted(reps), anomalous_rows=rows, verdict=verdict,
                mutual_pairs_on_anomalous_rows=len(mutual), mutual_pairs_scattered={k: sum(p['kind'] == k for p in scatter) for k in sorted({p['kind'] for p in mutual})}, quiet=quiet, still_differs_from_original=still,
                smallest_gap_units_in_control_window=gaps_control,
                groups={f'{a}|{b}': dict(kind=kind(a, b, shard), **{g: summary(v) for g, v in acc[(a, b)].items()}) for a, b in pairs})


def show(r):
    print(f"#### {r['name']} {r['product']} rows {r['rows_compared']} windows {r['windows']} replays {r['replays']}")
    print('VERDICT', r['verdict'], '| pairs of replays on the anomalous rows', r['mutual_pairs_on_anomalous_rows'], 'scattered by kind', r['mutual_pairs_scattered'], '| quiet', r['quiet'], '| every replay still differs from the original', r['still_differs_from_original'])
    for a in r['anomalous_rows']:
        by = {}
        for p in a['pairs'].values(): by.setdefault(p['kind'], []).append(p)
        print('ROW', a['key'], 'gap of first two scores (units of 2^-24)', {k: round(v, 2) for k, v in a['gap_units'].items()})
        for k, v in by.items():
            print('   %-12s pairs %2d | other first choice %2d | d60 mm min %.6f max %.6f | d30 mm max %.6f | score units min %.1f max %.1f' % (k, len(v), sum(not p['same_first_choice'] for p in v), min(p['d60_mm'] for p in v), max(p['d60_mm'] for p in v), max(p['d30_mm'] for p in v), min(p['score_units'] for p in v), max(p['score_units'] for p in v)))
    print('smallest gap in the control window', r['smallest_gap_units_in_control_window'])
    for p, g in r['groups'].items():
        for n in ('rest_of_anomalous_window', 'control_window', 'other_windows'):
            s = g[n]
            if s['rows']: print('GROUP %-10s %-11s %-25s rows %6d | all equal %6d | other first choice %3d | over 1e-3 m %3d | over 1e-4 m %4d | d60 mm median %.6f max %.6f | d30 mm max %.6f | score units median %.1f max %.1f' % (p, g['kind'], n, s['rows'], s['all_equal'], s['other_first_choice'], s['over_1e3'], s['over_1e4'], s['median_d60_mm'], s['max_d60_mm'], s['max_d30_mm'], s['median_score_units'], s['max_score_units']))


def main(spec, out):
    try:
        res = [one(s) for s in json.loads(Path(spec).read_text())]
    except Fault as e:
        print('COMPARE_FAULT', e, flush=True)
        return 2
    for r in res: show(r)
    v = [r['verdict'] for r in res]
    whole = 'SCATTERS' if 'SCATTERS' in v else 'NOT_REPRODUCED' if set(v) == {'NOT_REPRODUCED'} else 'BETWEEN'
    with Path(out).open('x') as f: f.write(json.dumps(dict(verdict=whole, shards=res), indent=1))
    print('COMPARE_RESULT', whole, v, flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
