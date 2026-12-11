"""CL999G supplement 04, rehearsal A2: independent hand checks with plain loops (no tested function is called).
v02 supersedes v01 49ca4659 (run at #6526/#6531, stopped before h3): P_del slot = ledger o_slot (1..14).

usage: python -I -B handcheck_g4.py ROOT
Reads the synthetic labels (labels_truth.npz), the sealed stand-in packages and dev ledgers directly (numpy only),
and the private outputs of cases A and Ap.  Tolerance 1e-9 mm (different summation order).  Prints values of the
synthetic rehearsal only (no real data exists here).
"""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import t as student

ROOT = Path(sys.argv[1])
ST = json.loads((ROOT / 'standins.json').read_bytes())
SID = '20261006'
TOL = 1e-9
ok_all = True


def pkg(path):
    with np.load(path, allow_pickle=False) as z:
        meta = json.loads(bytes(z['metadata']).decode('utf-8'))

        def dec(n):
            if isinstance(n, dict):
                if set(n) == {'array'}:
                    return np.array(z[n['array']])
                if set(n) == {'float'}:
                    return float.fromhex(n['float'])
                return {k: dec(v) for k, v in n.items()}
            if isinstance(n, list):
                return [dec(v) for v in n]
            return n
        return dec(meta)


def cfg(case):
    return json.loads(Path(ST['configs'][case]['path']).read_bytes())


def reg(case, name):
    return json.loads((ROOT / 'priv' / case / 'registered' / ('%s.json' % name)).read_bytes())


def J(out, y):
    return 1000.0 * float(np.mean(np.sqrt(((out - y) ** 2).sum(axis=-1))))


def three_level(values, keep, common):
    """values per window; window -> recording -> day equal weights, on keep."""
    by = defaultdict(lambda: defaultdict(list))
    for e in range(len(values)):
        if keep[e]:
            by[common['day'][e]][common['recording'][e]].append(values[e])
    days = {d: sum(sum(v) / len(v) for v in recs.values()) / len(recs) for d, recs in by.items()}
    return sum(days.values()) / len(days), days


def report(name, mine, theirs):
    global ok_all
    good = theirs is not None and mine is not None and abs(mine - theirs) <= TOL
    ok_all &= good
    print('HAND %-46s %s mine %.12f entry %s diff %s' % (name, 'PASS' if good else 'FAIL', mine,
                                                         theirs, None if theirs is None else abs(mine - theirs)))


c = cfg('A')
common = pkg(Path(c['a1_root']) / 'common.npz')
act = pkg(Path(c['a1_root']) / ('system_%s.npz' % SID))['actions']
y = np.load(ROOT / 'labels_truth.npz')['y']
n = len(common['keys'])
allw = np.ones(n, dtype=bool)

# h1: N6 - C-med, system 1, point
inc = [J(act['C_med'][e], y[e]) - J(act['N6']['output'][e], y[e]) for e in range(n)]
ct = reg('A', 'contrasts_theta')
report('h1 N6-C-med system 1 point', three_level(inc, allw, common)[0], ct['tables']['N6-C-med'][SID]['point'])

# h2: S - N6 three-system mean, point and cluster band
day_vals = []
for sid in ('20261006', '20261007', '20261008'):
    a = pkg(Path(c['a1_root']) / ('system_%s.npz' % sid))['actions']
    v = [J(a['N6']['output'][e], y[e]) - J(a['S']['output'][e], y[e]) for e in range(n)]
    day_vals.append(three_level(v, allw, common)[1])
days = sorted(day_vals[0])
Y = {d: sum(dv[d] for dv in day_vals) / 3 for d in days}
point = sum(Y.values()) / len(Y)
report('h2 S-N6 average point', point, ct['tables']['S-N6']['average']['point'])
meta = {}
for e in range(n):
    meta[common['day'][e]] = (common['vehicle'][e], common['date'][e])
res = {d: Y[d] - point for d in days}


def comp(key):
    g = defaultdict(float)
    for d in days:
        g[key(d)] += res[d]
    k = len(g)
    return k / (k - 1) * sum((s / len(days)) ** 2 for s in g.values())


V = comp(lambda d: meta[d][0]) + comp(lambda d: meta[d][1]) - comp(lambda d: d)
if V <= 0:
    V = max(comp(lambda d: meta[d][0]), comp(lambda d: meta[d][1]), comp(lambda d: d))
df = min(len({m[0] for m in meta.values()}), len({m[1] for m in meta.values()})) - 1
half = float(student.ppf(.99375, df)) * math.sqrt(V)
cl = ct['tables']['S-N6']['average']['cluster']
report('h2 S-N6 average cluster low', point - half, cl.get('low'))
report('h2 S-N6 average cluster high', point + half, cl.get('high'))

# h3: theta2 system 1 (P_del): mean of the 14 deletions minus the selected deletion, zero elsewhere
led = Path(c['ledgers'][SID])
rows = {}
for line in (led / 'LEDGER.jsonl').read_text().splitlines():
    r = json.loads(line)
    rows[r['window_id']] = r
pd = act['references']['P_del']
contrib = np.zeros(n)
for e in np.flatnonzero(np.asarray(pd['acted'], dtype=bool)):
    with np.load(led / rows[common['keys'][e]]['file'], allow_pickle=False) as z:
        kind, o, traj, probs = z['a_type'], z['o_slot'], z['traj'], z['probs']
    Js = {}
    for j in np.flatnonzero(kind == 1):
        k = int(np.argmax(probs[j].astype(np.float64)))
        Js[int(o[j])] = J(traj[j, k, :30, :2].astype(np.float64), y[e])
    contrib[e] = sum(Js.values()) / len(Js) - Js[int(pd['slot'][e])]       # v02: o_slot is the slot (1..14)
report('h3 theta2 system 1 point', three_level(contrib, allw, common)[0], ct['tables']['theta2'][SID]['point'])

# h4: one P_diff x L cell, mean native J, system 1 (first displayed cell)
dt = reg('A', 'difficulty')['P_diff'][SID]['cells']
cells = act['cells']
Js0 = np.array([J(act['S0'][e], y[e]) for e in range(n)])
pdiff = np.asarray(act['P_diff'], dtype=np.float64)
done = False
for qi in range(1, 6):
    for bi, bname in enumerate(('L=1-26', 'L=27-52', 'L>=53')):
        entry = dt['Q%d|%s' % (qi, bname)]['J_native']
        if entry.get('value') is None or done:
            continue
        keep = (np.asarray(cells['quintile']) == qi) & (np.asarray(cells['L_band']) == bi) & np.isfinite(pdiff)
        report('h4 P_diff cell Q%d|%s mean J system 1' % (qi, bname), three_level(Js0, keep, common)[0], entry['value'])
        done = True

# h5 (Ap): O18 date_seen_dev, N6 - C-med system 1, unseen - seen
cp = cfg('Ap')
cmn = pkg(Path(cp['a1_root']) / 'common.npz')
flags = {tuple(f['day']): f['date_seen_dev'] for f in cmn['exposure']['daily_flags']}
side = np.array([flags[(cmn['city'][e], cmn['day'][e])] for e in range(n)], dtype=object)
seen, unseen = np.array([v is True for v in side]), np.array([v is False for v in side])
o18 = reg('Ap', 'o18_marginal')['indicators']['date_seen_dev']
d_ent = o18['unseen_minus_seen'][SID]['N6 - C-med']
if isinstance(d_ent, (int, float)):
    mine = three_level(inc, unseen, cmn)[0] - three_level(inc, seen, cmn)[0]
    report('h5 O18 date_seen_dev N6-C-med unseen-seen', mine, d_ent)
else:
    print('HAND h5 O18 difference not displayed by the entry: %s' % d_ent)
    ok_all = False

# h6: supplementary (b) minADE@6, N6 - C-med, system 1
supp = json.loads((ROOT / 'priv' / 'A' / 'supplementary' / 'b.json').read_bytes())
vals = np.zeros(n)
for e in range(n):
    with np.load(led / rows[common['keys'][e]]['file'], allow_pickle=False) as z:
        kind, traj = z['a_type'], z['traj']
    s0 = int(np.flatnonzero(kind == 0)[0])
    corr = act['S0'][e] - act['C_med'][e]
    cm = traj[s0, :, :30, :2].astype(np.float64) - corr
    n6 = cm - (act['N6']['ungated_step'][e] if act['N6']['acted'][e] else 0.0)
    ade = lambda m: min(J(m[k], y[e]) for k in range(6))  # noqa: E731
    vals[e] = ade(cm) - ade(n6)
report('h6 supp (b) minADE@6 N6-C-med system 1', three_level(vals, allw, common)[0],
       supp[SID]['min6']['N6 - C-med']['point'])
print('HANDCHECK %s' % ('PASS' if ok_all else 'FAIL'))
sys.exit(0 if ok_all else 1)
