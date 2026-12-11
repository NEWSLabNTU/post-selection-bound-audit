PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 $PY -I -B - <<'PY'
import csv, json, sys, collections
sys.path.insert(0, '/home/thsxw/cl131/cl307_womd_recompute/code_v7/cl307')
import numpy as np, cl307_ref as R
WR='/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/'
H=list(csv.DictReader(open(WR+'FEATURES_WOMD_HISTORY.csv',encoding='utf-8')))
F={r['scenario_id']:int(r['fold']) for r in csv.DictReader(open(WR+'FOLDS_WOMD.csv',encoding='utf-8'))}
ids=[r['scenario_id'] for r in H]; v0=np.array([float(r['v0']) for r in H]); L=np.array([int(r['L_w']) for r in H]); repl=L>=1
tier=R.tier_vec(v0); fold=np.array([F[w] for w in ids])
first, second, pool = R.donors_ranked(tier, v0, ids, repl)
key=collections.Counter((int(tier[k]), 1.0+abs(float(v0[k]))) for k in np.flatnonzero(repl))
out={'final_scenes': len(ids), 'R': int(repl.sum()), 'nonR': int((~repl).sum()),
     'tied_speed_groups_R_within_tier': sum(1 for c in key.values() if c > 1),
     'empty_donor_pool_R': int(np.sum(repl & (first < 0))), 'singleton_pool': int(np.sum(repl & (pool == 0))),
     'donor_same_fold': int(np.sum(repl & (first >= 0) & (fold == fold[np.maximum(first,0)]))),
     'donor_other_fold': int(np.sum(repl & (first >= 0) & (fold != fold[np.maximum(first,0)]))),
     'R_with_two_or_more_donors': int(np.sum(repl & (pool >= 2))), 'tier_counts_R': np.bincount(tier[repl], minlength=3).tolist()}
O='/home/thsxw/cl131/cl307_womd_recompute/work_v7/phases/triplet/out/STAND-IN_RUN_1/'
for s in (20261006, 20261007):
    rows=list(csv.reader(open(O+'STAND-IN_PER_WINDOW_s%d.csv' % s,encoding='utf-8'))); h=[x.split('|',1)[1] for x in rows[0]]; b=rows[1:]
    col=lambda n: np.array([float(r[h.index(n)]) for r in b])
    a6=col('N6(F0)_act'); i6=col('N6(F0)-C-eval'); aS=col('S(F0)_act'); aD=col('S_donor(F0)_act'); m2=col('M2_act')
    ck=json.load(open(O+'STAND-IN_SEED_CHECKS_s%d.json' % s,encoding='utf-8'))['STAND-IN']
    out[str(s)]={'N6_R_acted': int(a6[repl].sum()), 'N6_R_not_acted': int((1-a6[repl]).sum()), 'nonR_increment_all_zero': bool(np.all(i6[~repl]==0)),
                 'S_acted': int(aS.sum()), 'S_donor_acted': int(aD.sum()), 'M2_acted': int(m2.sum()),
                 'N_forced_not_acting_outer_windows': ck['N_forced_not_acting_outer_windows']}
print(json.dumps(out, indent=1))
PY
