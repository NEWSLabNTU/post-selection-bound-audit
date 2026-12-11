"""Does the window mix explain the main-ledger versus N0-entry rate gap? Saved records only (no server access).

A. First hour (entry r1 n0_ledger.py, 95 windows, arms main_0/N1_0/N2_0 rotated): seconds per forward (spf) by rotation
   slot (first, second, third arm run on a window), and per window for main_0.
B. Sample versus population: forwards-weighted mean tracks, map_features and roster size of the 95 sampled windows
   against all 5,858 windows, per L-stratum (stratum table first_hour_windows.json).
C. Per-window cost model fitted on the first hour main_0 (weighted least squares, weights = forwards):
   spf = a + b*tracks + c*map_features + d*roster.
D. Ledger segments (06 and 07): measured seconds between saved readings versus the seconds the first hour predicts for
   exactly those windows, (i) by the estimator rule (stratum spf of main_0 x actions + stratum setup mean x windows) and
   (ii) by the model of C plus the same setup; ratio measured/predicted per segment. A window-mix cause predicts a
   ratio near 1 in every segment; a cause outside the window mix leaves the ratio above 1 and varying with time.
   Each reading's committed rows are checked against the prefix sum of actions over its committed windows.
E. Co-tenants at each reading: load average, GPU utilisation, compute apps, nvidia-smi pmon sm% per pid; first-hour
   sampler GPU utilisation and apps.
Usage: python -B cause_window_mix_20261211.py OUT_TXT
"""
import datetime as dt, json, statistics, sys
from pathlib import Path
import numpy as np

CP = Path(__file__).resolve().parents[1]
T5 = CP.parent
WT = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
REC = CP / 'dense07_concurrency/records'
FH = CP / 'n0_entry/first_hour_01/run_copy/timing.jsonl'
SAMPLES = CP / 'n0_entry/first_hour_01/samples.txt'
TABLE = CP / 'n0_entry/first_hour/first_hour_windows.json'
STATUS = CP / 'n0_entry/records/status_first_hour_01_d.txt'
ARMS = ['main_0', 'N1_0', 'N2_0']  # --arms main:0,N1:0,N2:0 (first_hour_job_r2.sh line 53)
out = []


def say(s=''):
    out.append(s); print(s, flush=True)


T = dt.datetime.fromisoformat
rows = [json.loads(x) for x in WT.read_text().splitlines()]
assert len(rows) == 5858
prefix = [0]
for r in rows:
    prefix.append(prefix[-1] + r['actions'])
pos = {r['window_id']: i for i, r in enumerate(rows)}
table = json.loads(TABLE.read_text())
strata = table['strata']


def stratum(r):
    L = len(r['outside'])
    hits = [i for i, s in enumerate(strata) if s['L'][0] <= L <= s['L'][1]]
    assert len(hits) == 1
    return hits[0]


sampled = {w: i for i, s in enumerate(strata) for w in s['sampled_ids']}

# A. first hour timing
tl = [json.loads(x) for x in FH.read_text().splitlines() if x.strip()]
per_window = {}
for t in tl:
    per_window.setdefault(t['window_id'], []).append(t)
slot = {k: dict(F=0, wall=0.0, model=0.0, input=0.0) for k in range(3)}
arm_acc = {a: dict(F=0, wall=0.0) for a in ARMS}
win = {}
for w, ts in per_window.items():
    arms_run = [t for t in ts if t['arm'] != 'window_setup']
    setup = [t for t in ts if t['arm'] == 'window_setup']
    if len(arms_run) != 3 or len(setup) != 1:
        continue
    wn = arms_run[0]['position']
    expect = ARMS[wn % 3:] + ARMS[:wn % 3]
    assert [t['arm'] for t in arms_run] == expect, (w, [t['arm'] for t in arms_run], expect)
    for k, t in enumerate(arms_run):
        if t['forwards']:
            slot[k]['F'] += t['forwards']; slot[k]['wall'] += t['wall']; slot[k]['model'] += t['model']; slot[k]['input'] += t['input']
        arm_acc[t['arm']]['F'] += t['forwards']; arm_acc[t['arm']]['wall'] += t['wall']
    m = next(t for t in arms_run if t['arm'] == 'main_0')
    win[w] = dict(F=m['forwards'], wall=m['wall'], setup=setup[0]['setup'], slot=[t['arm'] for t in arms_run].index('main_0'))
say(f'A. first hour: {len(win)} windows with all three arms and a setup record (of {len(per_window)} in timing.jsonl)')
for k in range(3):
    s = slot[k]
    say(f'  rotation slot {k}: {s["F"]:,} forwards, spf {1000 * s["wall"] / s["F"]:.2f} ms (model {1000 * s["model"] / s["F"]:.2f}, input {1000 * s["input"] / s["F"]:.2f})')
for a in ARMS:
    say(f'  arm {a}: {arm_acc[a]["F"]:,} forwards, spf {1000 * arm_acc[a]["wall"] / arm_acc[a]["F"]:.2f} ms')
mainF = sum(v['F'] for v in win.values()); mainW = sum(v['wall'] for v in win.values())
say(f'  main_0 over these windows: {mainF:,} forwards, spf {1000 * mainW / mainF:.2f} ms; setup mean {statistics.fmean(v["setup"] for v in win.values()):.3f} s/window')

# B. sample versus population
say('B. forwards-weighted window features, sampled windows (first hour) vs all windows, per L-stratum')
for i, s in enumerate(strata):
    pop = [r for r in rows if stratum(r) == i]
    smp = [rows[pos[w]] for w in s['sampled_ids'] if w in win]

    def wm(rs, f):
        a = sum(r['actions'] for r in rs)
        return sum(f(r) * r['actions'] for r in rs) / a if a else float('nan')
    say(f'  L {s["L"]}: pop {len(pop)} windows {sum(r["actions"] for r in pop):,} actions | sample {len(smp)} windows '
        f'{sum(r["actions"] for r in smp):,} actions | tracks {wm(pop, lambda r: r["tracks"]):.1f} vs {wm(smp, lambda r: r["tracks"]):.1f} | '
        f'map_features {wm(pop, lambda r: r["map_features"]):.1f} vs {wm(smp, lambda r: r["map_features"]):.1f} | '
        f'roster {wm(pop, lambda r: len(r["roster"])):.1f} vs {wm(smp, lambda r: len(r["roster"])):.1f}')

# C. per-window model
ws = [w for w in win if win[w]['F'] > 0]
X = np.array([[1.0, rows[pos[w]]['tracks'], rows[pos[w]]['map_features'], len(rows[pos[w]]['roster'])] for w in ws])
y = np.array([win[w]['wall'] / win[w]['F'] for w in ws])
wt = np.array([win[w]['F'] for w in ws], dtype=float)
coef, *_ = np.linalg.lstsq(X * np.sqrt(wt)[:, None], y * np.sqrt(wt), rcond=None)
pred = X @ coef
ybar = np.average(y, weights=wt)
r2 = 1 - np.sum(wt * (y - pred) ** 2) / np.sum(wt * (y - ybar) ** 2)
say(f'C. model spf = {coef[0] * 1000:.3f} + {coef[1] * 1000:.4f}*tracks + {coef[2] * 1000:.4f}*map_features + {coef[3] * 1000:.4f}*roster (ms), '
    f'{len(ws)} windows, weighted R^2 {r2:.3f}; observed spf range {1000 * y.min():.2f}..{1000 * y.max():.2f} ms')
for f, name in ((lambda r: r['tracks'], 'tracks'), (lambda r: r['map_features'], 'map_features'), (lambda r: len(r['roster']), 'roster')):
    v = np.array([f(rows[pos[w]]) for w in ws], dtype=float)
    say(f'  weighted corr(spf, {name}) {np.corrcoef(np.repeat(v, wt.astype(int)), np.repeat(y, wt.astype(int)))[0, 1]:.3f}')

st_spf = []
st_setup = []
for i, s in enumerate(strata):
    mem = [w for w in win if sampled.get(w) == i]
    F = sum(win[w]['F'] for w in mem); W = sum(win[w]['wall'] for w in mem)
    st_spf.append(W / F if F else 0.0)
    st_setup.append(statistics.fmean(win[w]['setup'] for w in mem))


def predict(lo, hi):
    """Predicted seconds for windows lo..hi-1 (0-based): (i) stratum rule, (ii) model; plus actions."""
    a = b = 0.0; n = 0
    for r in rows[lo:hi]:
        k = stratum(r)
        a += r['actions'] * st_spf[k] + st_setup[k]
        spf = coef[0] + coef[1] * r['tracks'] + coef[2] * r['map_features'] + coef[3] * len(r['roster'])
        b += r['actions'] * spf + st_setup[k]
        n += r['actions']
    return a, b, n


ia, ib, na = predict(0, 5858)
say(f'  whole table, main pass: stratum rule {ia / 3600:.3f} h, model {ib / 3600:.3f} h, {na:,} forwards')

# D. ledger segments
pts = {'20261006': [], '20261007': []}
for f in sorted(REC.glob('server_*.txt')):
    js = [x for x in f.read_text(encoding='utf-8', errors='replace').splitlines() if x.startswith('{')]
    if not js:
        continue
    j = json.loads(js[-1])
    for seed, L in (j.get('ledgers') or {}).items():
        if seed not in pts:
            continue
        snap = L.get('snapshot')
        if L.get('launch'):
            pts[seed].append(('launch', T(L['launch']['time']), 0, 0))
        if L.get('finished_at.txt'):
            pts[seed].append(('finished_at.txt ' + f.name, T(L['finished_at.txt']), 5858, prefix[5858]))
        if snap and snap.get('windows') is not None and snap['windows'] < 5858:
            pts[seed].append((f.name, T(snap['time']), snap['windows'], snap['rows']))
st = STATUS.read_text().splitlines()
k = st.index('== 07 ledger')
assert st[k + 1] == 'exit_code.txt 0' and st[k + 2].startswith('finished_at.txt ')
pts['20261007'].append((STATUS.name + f' line {k + 3}', T(st[k + 2].split(' ', 1)[1]), 5858, prefix[5858]))
for seed in pts:
    uniq = {}
    for p in pts[seed]:
        uniq.setdefault((p[1], p[2]), p)
    ps = sorted(uniq.values(), key=lambda p: p[1])
    say(f'D. ledger {seed}: {len(ps)} points')
    for name, t, w, n in ps:
        assert prefix[w] == n, (seed, name, w, n, prefix[w])
        say(f'  {t.isoformat(timespec="seconds")} windows {w:,} rows {n:,} ({name}); rows = prefix sum of actions: yes')
    tot_m = tot_i = tot_b = 0.0
    for (n1, t1, w1, r1), (n2, t2, w2, r2_) in zip(ps, ps[1:]):
        sec = (t2 - t1).total_seconds()
        pi, pb, na = predict(w1, w2)
        tot_m += sec; tot_i += pi; tot_b += pb
        say(f'  windows {w1 + 1}..{w2}: {na:,} forwards, measured {sec:,.0f} s ({1000 * sec / na:.2f} ms/forward); '
            f'predicted stratum {pi:,.0f} s ({1000 * pi / na:.2f}), model {pb:,.0f} s ({1000 * pb / na:.2f}); '
            f'ratio measured/stratum {sec / pi:.2f}, measured/model {sec / pb:.2f}')
    say(f'  whole run: measured {tot_m / 3600:.3f} h, stratum {tot_i / 3600:.3f} h, model {tot_b / 3600:.3f} h; '
        f'ratios {tot_m / tot_i:.3f}, {tot_m / tot_b:.3f}')

# E. co-tenants
say('E. co-tenants at each reading (load 1-min; gpu util %; compute apps pid:MiB; pmon pid:sm% max over 3 samples)')
for f in sorted(REC.glob('server_*.txt')):
    js = [x for x in f.read_text(encoding='utf-8', errors='replace').splitlines() if x.startswith('{')]
    if not js:
        continue
    j = json.loads(js[-1])
    if not isinstance(j.get('gpu'), dict):
        say(f'  {f.name}: no top-level gpu record in the last JSON line (keys {sorted(j)[:8]})')
        continue
    util = j['gpu']['stdout'].strip().split(',')[-1].strip() if j['gpu'].get('stdout') else '?'
    apps = [x.split(',') for x in (j.get('gpu_apps') or {}).get('stdout', '').strip().splitlines() if x.strip()]
    sm = {}
    for x in (j.get('pmon') or {}).get('stdout', '').splitlines():
        if x.startswith('#') or not x.strip():
            continue
        fs = x.split()
        if fs[2] == 'C' or fs[3] != '-':
            v = int(fs[3]) if fs[3].isdigit() else 0
            sm[fs[1]] = max(sm.get(fs[1], 0), v)
    say(f'  {f.name} {j.get("start", "")[:19]}: load {j.get("loadavg", "?").split(" ")[0]}; gpu {util}%; apps '
        + ' '.join(f'{a[1].strip()}:{a[2].strip()}' for a in apps) + '; sm ' + ' '.join(f'{p}:{v}' for p, v in sm.items()))
smp = SAMPLES.read_text().splitlines()
g = [int(x.split()[1]) for x in smp if x.startswith('GPU ')]
appsets = {}
for i, x in enumerate(smp):
    if x.startswith('T '):
        s = []
        for y in smp[i + 1:]:
            if y.startswith('T '):
                break
            if y.startswith('APP '):
                s.append(y.split()[1].rstrip(','))
        appsets[tuple(sorted(s))] = appsets.get(tuple(sorted(s)), 0) + 1
q = np.percentile(g, [10, 25, 50, 75, 90])
say(f'  first hour sampler: {len(g)} GPU samples, util p10/p25/p50/p75/p90 = ' + '/'.join(f'{v:.0f}' for v in q)
    + '; app sets ' + '; '.join(f'{list(k)} x{v}' for k, v in appsets.items()))
Path(sys.argv[1]).write_text('\n'.join(out) + '\n', encoding='utf-8')
