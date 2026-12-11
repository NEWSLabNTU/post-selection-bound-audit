"""CL684: per-seed forward counts for the MTR design page r7 (label-free; reads only window-count files).
Inputs are read from the original files; reference values are parsed from their source files, never typed in."""
import csv, hashlib, json, math, re, sys
T5 = sys.argv[1]
def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def counts(Ns, K, batch):
    occ = [min(n, K) for n in Ns]; L = [max(n - K, 0) for n in Ns]
    per = [1 + o + K * l for o, l in zip(occ, L)]
    return dict(windows=len(Ns), native=len(Ns), deletion=sum(occ), replacement=K * sum(L), sumL=sum(L),
                actions=sum(per), max_window=max(per), windows_L_gt0=sum(l > 0 for l in L),
                batches=sum(math.ceil(a / batch) for a in per),
                windows_more_than_one_batch=sum(a > batch for a in per),
                actions_not_in_first_batch=sum(max(a - batch, 0) for a in per),
                median_window=sorted(per)[len(per) // 2])
# nuPlan dev
p = T5 + '/cl135_seed2_formal_labelfree/results/sevena/out/window_details_dev_all_scoring_ego.csv'
rows = list(csv.DictReader(open(p, newline='', encoding='utf-8')))
Ns = [int(r['N']) for r in rows]
print('NUPLAN_DEV file_sha256', sha(p), 'rows', len(rows))
for K in (14, 31):
    print('NUPLAN_DEV K=%d batch=128' % K, json.dumps(counts(Ns, K, 128), sort_keys=True))
f = T5 + '/cl286_noise_controls_execution/amendment02/authority/CODE_FREEZE_CL286.md'
line = open(f, encoding='utf-8').read().splitlines()[274]
m = re.search(r'([\d,]+) 窗、([\d,]+) 批、([\d,]+) 个动作', line)
ref = [int(x.replace(',', '')) for x in m.groups()]
c = counts(Ns, 14, 128)
print('NUPLAN_DEV reference from CODE_FREEZE_CL286.md:275', ref, 'equal', ref == [c['windows'], c['batches'], c['actions']])
# WOMD formal windows
p = T5 + '/cl250_womd_eval_ledger_forward/cl667_window_counts/records/s01_out_run1.txt'
W, X, S = [], [], None
for ln in open(p, encoding='utf-8'):
    if ln.startswith('CL667_W '): W.append(json.loads(ln[8:]))
    elif ln.startswith('CL667_X '): X.append(json.loads(ln[8:]))
    elif ln.startswith('CL667_SUMMARY '): S = json.loads(ln[14:])
ex = {(r['superset_index'], r['scenario_sha256']) for r in X}
kept = [r for r in W if (r['superset_index'], r['scenario_sha256']) not in ex]
Nw = [r['N'] for r in kept]
print('WOMD file_sha256', sha(p), 'rows', len(W), 'excluded', len(X), 'kept', len(kept))
for K in (14, 31):
    print('WOMD K=%d batch=128' % K, json.dumps(counts(Nw, K, 128), sort_keys=True))
c = counts(Nw, 14, 128)
a = S['actions']
print('WOMD reference from INPUT_SUMMARY (in receipt)', a, 'equal',
      [a['native'], a['deletion'], a['replacement']] == [c['native'], c['deletion'], c['replacement']])
