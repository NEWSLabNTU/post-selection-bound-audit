"""Run every synthetic case of the label join and check ACCEPTANCE_PLAN_LABEL_JOIN_MTR.md J1-J7.
usage: python -B check_join.py CODE_DIR ROOT REGISTERED_TEXT.json          exit 0 when every check passes
The numbers are recomputed here from the shard files and the synthetic truth without importing join_mtr, wfledger, day_bands or
postlabel_analysis; the registered resampling kernel (stat_inference.py) is called directly for the day band."""
import importlib.util
import json
import math
import re
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.stats import t as student

CODE, ROOT, TEXT = Path(sys.argv[1]), Path(sys.argv[2]), json.loads(Path(sys.argv[3]).read_text(encoding='utf-8'))
ST = json.loads((ROOT / 'standins.json').read_bytes())
SYSTEMS = (20261006, 20261007, 20261008)
LABEL_FILES = [str(ROOT / x) for x in ('labels.h5', 'labels_short.h5')]
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print('PASS' if ok else 'FAIL', name, detail, flush=True)


def run(name):
    priv, trace = ROOT / 'priv' / name, ROOT / 'priv' / (name + '.trace')
    c = ST['cases'][name]
    p = subprocess.run(['strace', '-f', '-qq', '-e', 'trace=open,openat', '-o', str(trace), sys.executable, '-I', '-B', str(CODE / 'join_mtr.py'), c['config'], c['sha256'], str(priv)],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
    opens = sum(any('"%s"' % h in line for h in LABEL_FILES) for line in trace.read_text(errors='replace').splitlines())
    return dict(code=p.returncode, streams=len(p.stdout) + len(p.stderr), opens=opens, priv=priv)


def load(priv, rel):
    return json.loads((priv / rel).read_bytes())


with ThreadPoolExecutor(4) as pool:
    RUN = dict(zip(ST['cases'], pool.map(run, ST['cases'])))
print('CASES', {k: v['code'] for k, v in RUN.items()})

# ---------------------------------------------------------------------------------------------------- J1, J2 refusals before any label
WHY = dict(J1_s0_one_ulp='frozen S0 differs', J1_s_names_deletion='S names an action that is not a replacement', J1_s_moved='S is not C-med plus', J1_n6_moved='N6 is not C-med minus',
           J1_n6_silent_moved='N6 without an action', J1_p_del_is_a_swap='P_del is not a deletion', J1_day_grouping='vehicle-day grouping', J1_label_keys_swapped='label key differs',
           J1_window_order='ledger windows differ', J1_package_digest='apply package manifest digest', J1_ledger_replaced='ledger is not the one', J1_two_seeds_swapped='ledger packing or seed',
           J1_delta_digest='Delta_MTR lock digest', J1_delta_two_seeds='three seeds', J1_delta_value='Delta_MTR lock value', J1_release_seal='release seal manifest', J1_approval='approval digest',
           J1_h5_digest='H5 file differs', J1_code_digest='code manifest digest', J1_real_mode='real mode is not released', J2_repeated_window='repeated window_id')
for name, why in WHY.items():
    r = RUN[name]
    reason = load(r['priv'], 'failure.json')['reason'] if (r['priv'] / 'failure.json').exists() else ''
    pub = load(r['priv'], 'PUBLIC.json')
    log = ROOT / 'log' / (name + '.md')
    lines = log.read_text(encoding='utf-8').splitlines() if log.exists() else []
    digest_only = name == 'J1_h5_digest'                      # this one must open the file to take its digest, and must leave both halves of the record
    ok = r['code'] == 2 and why in reason and r['opens'] == int(digest_only) and pub['windows_read'] == 0 and pub['scores_sha256'] is None and not (r['priv'] / 'scores').exists()
    ok = ok and (len(lines) == 3 and '读取窗数 0 | 退出码 2' in lines[2] if digest_only else not lines)
    check(name + ' refused', ok, reason[:80])


# ---------------------------------------------------------------------------------------------------- independent recomputation
def arrays(path):
    with np.load(path, allow_pickle=False) as z:
        return {k: z[k] for k in z.files}


truth = np.load(ROOT / 'oracle/truth.npz')['y'].astype(np.float64)
common = json.loads((ROOT / 'pkg/common.json').read_bytes())['windows']


def error(path, y):
    return sum(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(path.tolist(), y.tolist())) / 30 * 1000


def own_losses(seed, packing):
    """Per window: raw Top-1 errors, minima over kept, weighted errors, native winner's error, calibrated errors, arm errors."""
    pk, root = arrays(ROOT / 'pkg' / ('system_%d.npz' % seed)), ROOT / ('%s_%d' % (packing, seed))
    out = []
    for e, w in enumerate(common):
        z, y = arrays(root / ('w/%s.npz' % w['window_id'][:24])), truth[e]
        m = len(z['a_type'])
        per = np.array([[error(z['traj'][a, q].astype(np.float64), y) for q in range(64)] for a in range(m)])
        top = [int(np.flatnonzero(z['probs'][a] == z['probs'][a].max())[0]) for a in range(m)]
        kept = [np.argsort(-z['probs'][a], kind='stable')[:6] for a in range(m)]
        shift = pk['C_med'][e] - pk['S0'][e]
        d = dict(top=np.array([per[a, top[a]] for a in range(m)]), low=np.array([per[a, kept[a]].min() for a in range(m)]),
                 weighted=np.array([float((z['probs'][a].astype(np.float64) * per[a]).sum()) for a in range(m)]),
                 native=np.array([per[a, top[0]] if top[a] != top[0] else np.nan for a in range(m)]),
                 cal=np.array([error(z['traj'][a, top[a]].astype(np.float64) + shift, y) for a in range(m)]), kind=z['a_type'], slot=z['o_slot'])
        if packing == 'formal':
            d['arm'] = {'S0': error(pk['S0'][e], y), 'C-med': error(pk['C_med'][e], y), 'N6': error(pk['N6'][e], y), 'S': error(pk['S'][e], y), 'M1': error(pk['M1'][e], y),
                        'M2': error(pk['M2'][e], y), 'n6u': error(pk['C_med'][e] - pk['N6_step'][e], y)}
            d['flags'] = {k: pk[k][e] for k in ('S_acted', 'WN6_system', 'WN6_recording', 'WS_system', 'WS_recording', 'S_best', 'P_del', 'G_direct')}
            d['menu'] = pk['menu_rows'][pk['menu_offsets'][e]:pk['menu_offsets'][e + 1]]
        out.append(d)
    return out


def contributions(d):
    """Signed gains of one window: the twelve contrasts and the four theta contributions, written out directly."""
    a, f, cal, top = d['arm'], d['flags'], d['cal'], d['top']
    w = {k: a['n6u'] if f['WN6_' + k] else a['C-med'] for k in ('system', 'recording')}
    s = {k: cal[f['S_best']] if f['WS_' + k] else a['C-med'] for k in ('system', 'recording')}
    menu = np.mean(cal[d['menu']]) if f['S_acted'] else a['C-med']
    g = {'N6-C-med': a['C-med'] - a['N6'], 'S-N6': a['N6'] - a['S'], 'S-C-med': a['C-med'] - a['S'], 'N6-W-N6-system': w['system'] - a['N6'], 'N6-W-N6-recording': w['recording'] - a['N6'],
         'S-W-S-system': s['system'] - a['S'], 'S-W-S-recording': s['recording'] - a['S'], 'S-A-S': menu - a['S'], 'N6-M1': a['M1'] - a['N6'], 'M2-C-med': a['C-med'] - a['M2'],
         'N6-allocation': w['system'] - w['recording'], 'S-allocation': s['system'] - s['recording'], 'theta1': 0.0, 'theta2': 0.0, 'theta3': 0.0, 'theta4': 0.0}
    if f['P_del'] >= 0:
        g['theta1'] = a['S0'] - top[f['P_del']]
        g['theta2'] = top[d['kind'] == 1].mean() - top[f['P_del']]
    if f['G_direct'] >= 0:
        slot = d['slot'][f['G_direct']]
        g['theta3'] = top[(d['kind'] == 2) & (d['slot'] == slot)].mean() - top[f['G_direct']]
        g['theta4'] = top[(d['kind'] == 1) & (d['slot'] == slot)][0] - top[f['G_direct']]
    return g


def day_values(per_window, name):
    rec = defaultdict(list)
    for w, g in zip(common, per_window):
        rec[w['city'], w['vehicle_day'], w['vehicle'], w['date'], w['recording']].append(g[name])
    day = defaultdict(list)
    for k, v in rec.items():
        day[k[:4]].append(sum(v) / len(v))
    return {k: sum(v) / len(v) for k, v in day.items()}


def cluster_band(days, level=.99375):
    keys = list(days)
    x = np.array([days[k] for k in keys])
    r, n = x - x.mean(), len(x)

    def part(column):
        names = sorted(set(column))
        Z = np.array([[c == u for c in column] for u in names], float)
        return len(names) / (len(names) - 1) * float(((Z @ r / n) ** 2).sum()), len(names)
    (v, nv), (d, nd), (b, _) = part([k[2] for k in keys]), part([k[3] for k in keys]), part([k[1] for k in keys])
    var = v + d - b
    var = var if var > 0 else max(v, d, b)
    half = student.ppf(level, min(nv, nd) - 1) * math.sqrt(var)
    return x.mean() - half, x.mean() + half


spec = importlib.util.spec_from_file_location('registered_kernel', CODE / 'stat_inference.py')
SI = importlib.util.module_from_spec(spec)
sys.modules['registered_kernel'] = SI
spec.loader.exec_module(SI)


def day_band(days):
    sizes = defaultdict(int)
    for k in days:
        sizes[k[0]] += 1
    bundle = SI.make_index_bundle(dict(sizes), 10000, 20261021, rng=np.random.Generator(np.random.PCG64(20261021)))
    raw = SI.analyze_effect([dict(city=k[0], vehicle_day=k[1], B=1.0, D=v) for k, v in days.items()], expected_cities=list(sizes), replicates=10000, seed=20261021, bundle=bundle)
    return raw['ci_low'], raw['ci_high']


near = lambda a, b, tol=1e-9: a is not None and b is not None and abs(a - b) <= tol * max(1.0, abs(a), abs(b))
full = RUN['A_full']
check('A_full exit 0, streams empty, label file opened twice (digest, then the one H5 open)', full['code'] == 0 and full['streams'] == 0 and full['opens'] == 2,
      load(full['priv'], 'failure.json')['reason'] if (full['priv'] / 'failure.json').exists() else 'opens %d' % full['opens'])
log = (ROOT / 'log/A_full.md').read_text(encoding='utf-8').splitlines()
check('J2 access record: two halves, every window once', len(log) == 3 and '前半' in log[1] and '读取窗数 %d | 退出码 0' % ST['windows'] in log[2] and load(full['priv'], 'PUBLIC.json')['windows_read'] == ST['windows'])
res = load(full['priv'], 'RESULTS.json')
own = {p: {s: own_losses(s, p) for s in SYSTEMS} for p in ('formal', 'certificate')}
worst, count = 0.0, 0
for p in own:
    for s in SYSTEMS:
        z = arrays(full['priv'] / ('scores/%s_%d.npz' % (p, s)))
        for i, field in enumerate(('top', 'low', 'weighted', 'native', 'cal')):
            mine = np.concatenate([d[field] for d in own[p][s]])
            assert list(z['scalar_names']) == ['top1_ade_mm', 'minade_mm', 'weighted_ade_mm', 'native_winner_ade_mm', 'calibrated_top1_ade_mm']
            if not np.array_equal(np.isnan(mine), np.isnan(z['scalars'][i])) or len(mine) != z['scalars'].shape[1]:
                worst = math.inf
            worst = max(worst, float(np.nanmax(np.abs(mine - z['scalars'][i]))))
            count += len(mine)
        if p == 'formal':
            for name, row in zip(z['arm_names'], z['arms']):
                if name != 'N6-1se':
                    worst = max(worst, float(np.abs(row - np.array([d['arm'][name] for d in own[p][s]])).max()))
check('J3 all five scalars of every action and every arm equal the recomputation', worst < 1e-8, '%d scalars, largest difference %.2g mm' % (count, worst))
check('certificate scalars differ from formal ones (the two ledgers differ)', not np.array_equal(arrays(full['priv'] / 'scores/formal_20261006.npz')['scalars'][0], arrays(full['priv'] / 'scores/certificate_20261006.npz')['scalars'][0]))
gains = {s: [contributions(d) for d in own['formal'][s]] for s in SYSTEMS}
NAMES = list(gains[SYSTEMS[0]][0])
series, bad, bands_bad, n_band = {}, [], [], 0
for name in NAMES:
    per = {str(s): day_values(gains[s], name) for s in SYSTEMS}
    per['average'] = {k: sum(per[str(s)][k] for s in SYSTEMS) / 3 for k in per[str(SYSTEMS[0])]}
    series[name] = per
    for who, days in per.items():
        entry = res['tables'][name][who]
        if not near(entry['point'], float(np.mean(list(days.values())))):
            bad.append((name, who))
        lo, hi = cluster_band(days)
        n_band += 1
        if not (entry['cluster']['usable'] and near(entry['cluster']['low'], lo, 1e-7) and near(entry['cluster']['high'], hi, 1e-7)):
            bands_bad.append((name, who, 'cluster'))
        lo, hi = day_band(days)
        if not (entry['day']['usable'] and near(entry['day']['low'], lo, 1e-7) and near(entry['day']['high'], hi, 1e-7)):
            bands_bad.append((name, who, 'day'))
check('J3 sixteen effects, three systems and their mean: every point equals the recomputation', not bad and len(NAMES) == 16, str(bad[:4]))
check('J4 cluster and day bands equal the recomputation', not bands_bad, '%d of each, %s' % (n_band, bands_bad[:4]))

# wrong versions of the recomputation must disagree with the program
N = 'N6-C-med'
got = res['tables'][N]
flat = float(np.mean([g[N] for g in gains[SYSTEMS[0]]]))
by_recording = defaultdict(list)
for w, g in zip(common, gains[SYSTEMS[0]]):
    by_recording[w['recording']].append(g[N])
wrong = {'windows pooled without the two levels': flat, 'recordings averaged without the day level': float(np.mean([np.mean(v) for v in by_recording.values()])),
         'another system': float(np.mean(list(series[N][str(SYSTEMS[1])].values()))), 'sign turned round': -got[str(SYSTEMS[0])]['point']}
for k, v in wrong.items():
    check('J3 wrong version differs: ' + k, not near(got[str(SYSTEMS[0])]['point'], v))
lo, hi = cluster_band(series[N]['average'], .975)
check('J4 wrong version differs: t quantile .975', not near(got['average']['cluster']['low'], lo, 1e-7))
check('the third contrast is the sum of the first two', near(res['tables']['S-C-med']['average']['point'], got['average']['point'] + res['tables']['S-N6']['average']['point'], 1e-9))

# ---------------------------------------------------------------------------------------------------- fixed sentences
f3 = lambda x: '%+.3f' % x
D, R = len({(w['city'], w['vehicle_day']) for w in common}), len({w['recording'] for w in common})
S = res['sentences']
check('counts in the header', S['header'] == TEXT['header'].format(D=D, R=R) and res['days'] == D and res['recordings'] == R and R != D, S['header'])
for name, key in (('N6-C-med', 'primary'), ('S-N6', 'secondary')):
    t = res['tables'][name]
    want = TEXT[key].format(D=D, R=R, g=f3(t['average']['point']), a=f3(t[str(SYSTEMS[0])]['point']), b=f3(t[str(SYSTEMS[1])]['point']), c=f3(t[str(SYSTEMS[2])]['point']))
    if D != R:
        want = want.replace(', one per day', '')
    g = t['average']['point']
    want = want[:-1] + ('' if g > 0 else ' (no difference)' if g == 0 else ' (error was higher under %s)' % name.split('-')[0]) + '.'
    check('J6 registered main sentence, ' + name, S['endpoints'][name]['text'] == want)
    b = TEXT['bands'].format(l_day=f3(t['average']['day']['low']), u_day=f3(t['average']['day']['high']), l_cluster=f3(t['average']['cluster']['low']), u_cluster=f3(t['average']['cluster']['high']))
    check('J6 registered band sentence, ' + name, S['endpoints'][name]['bands'] == b)
check('Delta_MTR used at full precision', res['delta_mtr_mm'] == ST['delta'] and all(x['reference'] in (0.0, ST['delta']) for x in got['average']['interpretation']) and len(got['average']['interpretation']) == 2)

PROBE = r'''
import json, sys
sys.path.insert(0, sys.argv[1])
import join_mtr as J
import postlabel_analysis_mtr as P
d = P.DELTA = 29.5
band = lambda lo, hi: dict(usable=True, low=lo, high=hi, se=1.0, reasons=[])
none = dict(usable=False, reasons=['a city has effective n=1'])
cases = {'zero_i_below': (5, band(1, 9), band(.5, 9.5)), 'zero_i_above': (-5, band(-9, -1), band(-9.5, -.5)), 'zero_ii': (5, band(1, 9), band(-1, 11)), 'zero_iii': (5, band(-1, 11), band(-2, 12)),
         'zero_iv': (5, band(-1, 11), band(1, 9)), 'zero_at_both_ends': (5, band(0, 10), band(0, 10)), 'delta_at_day_end': (25, band(20, d), band(10, 40)), 'delta_ii': (25, band(21, 29), band(10, 40)),
         'one_band_day': (5, band(1, 9), none), 'one_band_cluster': (5, none, band(1, 9)), 'no_band': (5, none, none)}
out = {}
for k, (p, a, b) in cases.items():
    e = P.presentation('N6-C-med', p, a, b, (0., d))
    t = {'N6-C-med': {'average': e, **{str(s): dict(point=p) for s in J.SYSTEMS}}}
    t['S-N6'] = t['S-C-med'] = t['N6-C-med']
    out[k] = J.sentences(t, 40, 40, d)['endpoints']['N6-C-med']
for k, p in (('negative', -2.0), ('exact_zero', 0.0), ('positive', 2.0)):
    e = P.presentation('S-N6', p, band(-50, 50), band(-50, 50), (0., d))
    t = {'S-N6': {'average': e, **{str(s): dict(point=p) for s in J.SYSTEMS}}}
    t['N6-C-med'] = t['S-C-med'] = t['S-N6']
    out[k] = {n: J.sentences(t, 40, 40, d)['endpoints'][n]['text'] for n in ('N6-C-med', 'S-N6')}
print(json.dumps(out))
'''
p = subprocess.run([sys.executable, '-B', '-c', PROBE, str(CODE)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
probe = json.loads(p.stdout) if p.returncode == 0 else {}
four = {k: [x.replace('Δ', 'Delta_MTR') for x in v] for k, v in TEXT['positions'].items()}
pos = lambda k, i: probe[k]['positions'][i]
expect = {'zero_i_below': four['i'][0], 'zero_i_above': four['i'][1], 'zero_ii': four['ii'][0], 'zero_iii': four['iii'][0], 'zero_iv': four['iv'][0], 'zero_at_both_ends': four['iii'][0]}
check('J6 four position sentences for zero, ends count as inside', bool(probe) and all(pos(k, 0) == v for k, v in expect.items()), p.stderr.decode()[-200:])
check('J6 Delta_MTR sentences, end counts as inside', bool(probe) and pos('delta_at_day_end', 1) == four['iii'][1] and pos('delta_ii', 1) == four['ii'][1])
check('J6 a reference just outside does not read as inside', bool(probe) and pos('delta_ii', 1) != pos('delta_at_day_end', 1))
check('J6 single band and no band', bool(probe) and probe['one_band_day']['positions'] == [TEXT['single'].format(ok='day-resampling', missing='cluster', reason='a city has effective n=1'), TEXT['single_limit_day']]
      and probe['one_band_cluster']['positions'] == [TEXT['single'].format(ok='cluster', missing='day-resampling', reason='a city has effective n=1'), TEXT['single_limit_cluster']]
      and 'single nominal 98.75% band; paired reading unavailable' in probe['one_band_day']['bands'] and 'positions' not in probe['no_band'] and probe['no_band']['bands'].startswith('no band'))
check('J6 suffixes', bool(probe) and probe['negative']['N6-C-med'].endswith('cities (error was higher under N6).') and probe['negative']['S-N6'].endswith('mm) (error was higher under S).')
      and probe['exact_zero']['S-N6'].endswith('mm) (no difference).') and probe['positive']['S-N6'].endswith('mm).') and 'recordings, one per day)' in probe['positive']['N6-C-med'])

# ---------------------------------------------------------------------------------------------------- J5, replay, unavailable arms
short = RUN['J5_short_mask']
r5, m5 = load(short['priv'], 'RESULTS.json'), load(short['priv'], 'scores/mask.json')
z5 = arrays(short['priv'] / 'scores/formal_20261006.npz')
a11 = slice(*z5['offsets'][11:13])
check('J5 one short window: population kept, every contrast NA with a reason', short['code'] == 0 and m5['mismatch'] == 1 and m5['mismatch_windows'] == [ST['short']] and r5['windows'] == ST['windows'] and r5['days'] == D
      and all(r5['tables'][k][w]['status'] == 'integrity_error' and r5['tables'][k][w]['point'] is None for k in NAMES[:12] for w in r5['tables'][k])
      and all(r5['sentences']['endpoints'][k]['text'].startswith('NA: ') for k in ('N6-C-med', 'S-N6')))
check('J5 only that window lost its scalars', np.isnan(z5['scalars'][0][a11]).all() and np.isnan(z5['scalars'][0]).sum() == a11.stop - a11.start)
one = RUN['A_one_worker']
same = lambda rel: (one['priv'] / rel).read_bytes() == (full['priv'] / rel).read_bytes()
check('one worker and eight workers: same bytes', one['code'] == 0 and all(same('scores/formal_%d.npz' % s) for s in SYSTEMS) and same('RESULTS.json'))
st_cfg = ROOT / 'configs/statistics.json'
st_cfg.write_text(json.dumps(dict(mode='statistics', code_sha256sums=json.loads(Path(ST['cases']['A_full']['config']).read_bytes())['code_sha256sums'],
                                  **{'from': dict(root=str(full['priv']), scores_sha256=load(full['priv'], 'PUBLIC.json')['scores_sha256'])})))
sha = subprocess.run(['sha256sum', str(st_cfg)], stdout=subprocess.PIPE).stdout.decode()[:64]
ST['cases']['statistics'] = dict(config=str(st_cfg), sha256=sha)
again = run('statistics')
check('statistics repeated from the sealed scalars: same bytes, no label file', again['code'] == 0 and again['opens'] == 0 and (again['priv'] / 'RESULTS.json').read_bytes() == (full['priv'] / 'RESULTS.json').read_bytes())
repeat = subprocess.run([sys.executable, '-I', '-B', str(CODE / 'join_mtr.py'), str(st_cfg), sha, str(full['priv'])], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
check('an existing private folder is not reused', repeat.returncode != 0 and load(full['priv'], 'RESULTS.json') == res)
no = RUN['J3_missing_1se']
rn = load(no['priv'], 'RESULTS.json')
check('an unavailable arm leaves only its own contrasts NA', no['code'] == 0 and all((rn['tables'][k]['average']['point'] is None) == (k in ('S-W-S-recording', 'S-allocation')) for k in NAMES))

# ---------------------------------------------------------------------------------------------------- J7 what is left on disk
kept = sorted(p.relative_to(full['priv']).as_posix() for p in full['priv'].rglob('*') if p.is_file())
want = sorted(['stdout.txt', 'stderr.txt', 'events.jsonl', 'identity.json', 'SCORES.json', 'RESULTS.json', 'PUBLIC.json', 'scores/rows.json', 'scores/mask.json'] + ['scores/%s_%d.npz' % (p, s) for p in own for s in SYSTEMS])
shapes = {k: v.shape for p in own for s in SYSTEMS for k, v in arrays(full['priv'] / ('scores/%s_%d.npz' % (p, s))).items()}


def longest(v):
    """Longest list of numbers anywhere in a JSON value."""
    if isinstance(v, dict):
        return max([longest(x) for x in v.values()] or [0])
    if isinstance(v, list):
        return len(v) if v and all(isinstance(x, (int, float)) for x in v) else max([longest(x) for x in v] or [0])
    return 0


def leaves_coordinates(shapes):
    return any(30 in s or 60 in s or (s and s[-1] == 2) for s in shapes.values())


check('J7 only the listed files', kept == want, str(set(kept) ^ set(want)))
check('J7 no coordinate or per-frame array', not leaves_coordinates(shapes) and leaves_coordinates({'x': (5, 30, 2)}), str(shapes))
check('J7 no long number list in the JSON files', all(longest(load(full['priv'], x)) < 30 for x in want if x.endswith('.json')))
check('J7 nothing printed and public fields only', (full['priv'] / 'stdout.txt').stat().st_size == 0 and (full['priv'] / 'stderr.txt').stat().st_size == 0
      and sorted(load(full['priv'], 'PUBLIC.json')) == ['package_manifest_sha256', 'results_sha256', 'scores_sha256', 'windows_read'])
ev = [json.loads(x)['step'] for x in (full['priv'] / 'events.jsonl').read_text().splitlines()]
check('order of steps', [x for i, x in enumerate(ev) if x not in ev[:i]] == ['code_checked', 'prelabel_system', 'prelabel_done', 'reader_checked', 'labels_read', 'losses', 'scores_sealed', 'results_written', 'exit'])
print('SUMMARY %d/%d' % (sum(ok for _, ok in results), len(results)))
print('RESULT:', 'PASS' if all(ok for _, ok in results) else 'FAIL')
sys.exit(0 if all(ok for _, ok in results) else 1)
