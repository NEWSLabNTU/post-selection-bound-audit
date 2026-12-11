"""Full-product N0 hours for DenseTNT on 133 from the first-hour timing (rule fixed before the run).

Usage: python -B estimate_hours.py --run RUN_COPY --table first_hour_windows.json --windows windows.jsonl
                                   --standin STANDIN_TIMING.jsonl --out FILE.json
RUN_COPY holds the first hour's timing.jsonl, receipt.json and samples.txt (copied from 133).
Rule:
  seconds per forward (spf) of arm a in L-stratum s = sum of wall / sum of forwards over the sampled windows of s that
  completed all three arms (wall = plan + perturbation + input + model + insert + commit, per window and arm);
  per-window setup (payload read, parse, roadgraph) = mean over sampled windows of s;
  one product pass over all 5,858 windows = sum_s F_s * spf_a,s + sum_s windows_s * setup_s, where F_s is the
  product's forwards in s: actions (main, N2 and gate V, O included), actions minus n (N2 without O), n*L (N1, N1b, gate R);
  N1b uses spf of R0 plus the extra input seconds per forward of N1b over N1 measured on the CPU stand-in (marker
  predictor, same host, same entry), since the first hour runs no N1b arm;
  positive amplitude uses the zero-amplitude spf (same arithmetic per draw); the stand-in's positive/zero input ratio is
  reported as a check of that assumption.
Option A per seed: N1(0.1) + N1b(0.1) + N2(0.01) + N2(0.1) + gate R + gate V. Option B adds N1 and N1b at 0.3, 1.0, 3.0.
"""
import argparse, json, statistics
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--run', type=Path, required=True)
ap.add_argument('--table', type=Path, required=True)
ap.add_argument('--windows', type=Path, required=True)
ap.add_argument('--standin', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
args = ap.parse_args()

table = json.loads(args.table.read_text())
rows = {json.loads(x)['window_id']: json.loads(x) for x in args.windows.read_text().splitlines()}
strata = table['strata']
stratum_of = {w: i for i, s in enumerate(strata) for w in s['sampled_ids']}
timing = [json.loads(x) for x in (args.run / 'timing.jsonl').read_text().splitlines() if x.strip()]
complete = {t['window_id'] for t in timing if t['arm'] == 'window_setup'}
ARMS = ('main_0', 'N1_0', 'N2_0')
STAGES = ('apply', 'input', 'model', 'insert', 'commit', 'wall')
acc = {a: [dict(F=0, **{k: 0.0 for k in STAGES}) for _ in strata] for a in ARMS}
setup = [[] for _ in strata]
for t in timing:
    if t['window_id'] not in complete:
        continue
    s = stratum_of[t['window_id']]
    if t['arm'] == 'window_setup':
        setup[s].append(t['setup'])
        continue
    a = acc[t['arm']][s]
    a['F'] += t['forwards']
    for k in STAGES:
        a[k] += t[k]


def spf(arm, s):
    a = acc[arm][s]
    return a['wall'] / a['F'] if a['F'] else None


full = []
for s in strata:
    members = [r for r in rows.values() if s['L'][0] <= len(r['outside']) <= s['L'][1]]
    full.append(dict(windows=len(members), actions=sum(r['actions'] for r in members),
                     actions_no_O=sum(r['actions'] - (len(r['roster']) - 1) for r in members),
                     nL=sum((len(r['roster']) - 1) * len(r['outside']) for r in members)))
    assert full[-1]['windows'] == s['windows'] and full[-1]['actions'] == s['actions']
setup_mean = [statistics.fmean(x) if x else None for x in setup]

# CPU stand-in: extra input seconds per forward of N1b over N1, and positive over zero amplitude
st = [json.loads(x) for x in args.standin.read_text().splitlines() if x.strip()]
sums = {}
for t in st:
    if t['arm'] == 'window_setup':
        continue
    d = sums.setdefault(t['arm'], dict(F=0, input=0.0, wall=0.0))
    d['F'] += t['forwards']; d['input'] += t['input']; d['wall'] += t['wall']
per = {a: d['input'] / d['F'] for a, d in sums.items() if d['F']}
extra_n1b = statistics.fmean([per['N1b_0'] - per['N1_0'], per['N1b_0.1'] - per['N1_0.1']])
standin = dict(input_seconds_per_forward=per, extra_N1b_over_N1=extra_n1b,
               positive_over_zero=dict(N1=per['N1_0.1'] / per['N1_0'], N1b=per['N1b_0.1'] / per['N1b_0'],
                                       N2=(sums['N2_0.01']['wall'] / sums['N2_0.01']['F']) / (sums['N2_0']['wall'] / sums['N2_0']['F'])))


def pass_hours(arm, field, extra=0.0):
    sec = 0.0
    for i, f in enumerate(full):
        if f[field]:
            sec += f[field] * (spf(arm, i) + extra)
        sec += f['windows'] * setup_mean[i]
    return sec / 3600


h = dict(M=pass_hours('main_0', 'actions'),
         N1=pass_hours('N1_0', 'nL'),
         N1b=pass_hours('N1_0', 'nL', extra_n1b),
         N2_with_O=pass_hours('N2_0', 'actions'),
         N2_without_O=pass_hours('N2_0', 'actions_no_O'))
h['gate_R'] = h['N1']
h['gate_V_with_O'] = h['N2_with_O']
h['gate_V_without_O'] = h['N2_without_O']
optA = h['N1'] + h['N1b'] + 2 * h['N2_with_O'] + h['gate_R'] + h['gate_V_with_O']
optA_noO = h['N1'] + h['N1b'] + 2 * h['N2_without_O'] + h['gate_R'] + h['gate_V_without_O']
extraB = 3 * (h['N1'] + h['N1b'])
F_tot = {a: sum(x['F'] for x in acc[a]) for a in ARMS}
W_tot = {a: sum(x['wall'] for x in acc[a]) for a in ARMS}
receipt = json.loads((args.run / 'receipt.json').read_text()) if (args.run / 'receipt.json').exists() else None
samples = (args.run / 'samples.txt').read_text().splitlines() if (args.run / 'samples.txt').exists() else []
gpu = [line.split(' ', 1)[1] for line in samples if line.startswith('GPU ')]
util = [float(g.split(',')[0].split()[0]) for g in gpu if g.split(',')[0].strip().split()[0].replace('.', '').isdigit()]
apps = sorted({line.split()[1].rstrip(',') for line in samples if line.startswith('APP ')})
out = dict(
    windows_complete=len(complete), windows_sampled=table['windows'],
    forwards=F_tot, wall_seconds=W_tot,
    rate_forwards_per_s={a: F_tot[a] / W_tot[a] for a in ARMS if W_tot[a]},
    spf_ratio_to_M={a: (W_tot[a] / F_tot[a]) / (W_tot['main_0'] / F_tot['main_0']) for a in ARMS if F_tot[a]},
    stage_share={a: {k: sum(x[k] for x in acc[a]) / W_tot[a] for k in STAGES[:-1]} for a in ARMS if W_tot[a]},
    per_stratum=[dict(L=s['L'], sampled_complete=len(setup[i]), setup_mean_s=setup_mean[i],
                      spf={a: spf(a, i) for a in ARMS}) for i, s in enumerate(strata)],
    standin=standin,
    hours_per_pass=h,
    option_A_per_seed=dict(with_O=optA, without_O=optA_noO),
    option_B_extra_per_seed=extraB,
    option_B_per_seed=dict(with_O=optA + extraB, without_O=optA_noO + extraB),
    three_seeds=dict(A_with_O=3 * optA, B_with_O=3 * (optA + extraB), A_without_O=3 * optA_noO, B_without_O=3 * (optA_noO + extraB)),
    bytes_per_row={a: v['sqlite_bytes'] / v['rows'] for a, v in receipt['arms'].items()} if receipt else None,
    samples=dict(count=len(gpu), gpu_util_mean=statistics.fmean(util) if util else None, gpu_apps_seen=apps),
)
args.out.write_text(json.dumps(out, indent=1))
print(json.dumps(dict(rate=out['rate_forwards_per_s'], ratio=out['spf_ratio_to_M'], hours=h, A=out['option_A_per_seed'],
                      B=out['option_B_per_seed'], three=out['three_seeds']), indent=1))
