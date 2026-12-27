"""Aggregate-only re-sums. Deciles not fold-specific training layers."""
from pathlib import Path
import json, math
p=Path(__file__).resolve().parents[1]/'cl290_own_swap_override'
def j(s):return json.loads((p/s).read_text(encoding='utf-8'))
s=j("part0/PART0_SUMMARY.json")
def pr(*v):
    print(" ".join(f'{x:.9f}' if type(x)==float else str(x) for x in v))
a,b=[s["objects"][k] for k in "AB"]
for v in [a,b]:
    assert abs(math.fsum(v['C_k'])-v['total_mean'])<1e-12
pr('m/s cuts',*s['decile_cut_points_v0_mps'])
pr('group count_all count_repl N6-C W2 S-C (full means in mm) fractionN6 fractionW2 fractionS')
for g,idx in [('1-3',slice(0,3)),('4-6',slice(3,6)),('6',slice(5,6)),('7-10',slice(6,10)),('1-10',slice(0,10))]:
    u,v=[math.fsum(x['C_k'][idx]) for x in (a,b)]
    pr(g,sum(s["decile_window_counts_all"][idx]),sum(s["decile_window_counts_replaceable"][idx]),u,v,u+v,u/a["total_mean"],v/b["total_mean"],(u+v)/(a['total_mean']+b['total_mean']))
pr("N6 original, top-positive contribution, remaining after zeroing, number, fraction",a['total_mean'],a['dropped_contribution_sum'],a['trim3_total_mean'],a['n_dropped'],a['dropped_contribution_sum']/a['total_mean'])
pr("W2 positive days, total, after leaving out best two days",b['n_positive_days'],b['total_mean'],b['drop_top2_days_mean'])
z=j("part1/results/real/out/SUMMARY.json")['results']['average']['pairs']
for k in ("E2: T1 - N6","T2 - T1","T2 - S","S - T1","N6 - M1"):
    r=z[k]['1_U'];pr(k,r['value'],r['band']['low'],r['band']['high'])
