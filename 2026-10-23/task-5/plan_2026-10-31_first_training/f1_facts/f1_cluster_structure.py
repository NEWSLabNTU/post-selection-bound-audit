# -*- coding: utf-8 -*-
"""F1 cluster structure on dev (ruling 2026-11-02 14:32). Reads ONLY development_v2_full_recordings.csv (SHA-checked).
Metadata only; no outcome data. Run from plan_2026-10-31_first_training/f1_facts:
  python3 f1_cluster_structure.py f1_cluster_structure.json"""
import csv, json, hashlib, os, sys, random, collections as C
P = os.path.join(os.path.expanduser('~'), 'mnt', 'D:--Codex', 'NewsLab RTX5090', '数据集', 'split_registration_v2', 'splits', 'development_v2_full_recordings.csv')
WANT = '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'
if hashlib.sha256(open(P, 'rb').read()).hexdigest() != WANT: sys.exit('SHA mismatch')
R = list(csv.DictReader(open(P, encoding='utf-8', newline='')))
GROUP = lambda c: '城市未知组' if c == '未认证' else c
vd_group = {}
for r in R: vd_group[r['vehicle_day']] = GROUP(r['city'])
vds = sorted(vd_group)
dates = sorted({vd.split('_', 1)[0] for vd in vds}); vehs = sorted({vd.split('_', 1)[1] for vd in vds})
by_date = {d: [vd for vd in vds if vd.split('_', 1)[0] == d] for d in dates}
by_veh = {v: [vd for vd in vds if vd.split('_', 1)[1] == v] for v in vehs}
groups = sorted(set(vd_group.values()))
n_g = C.Counter(vd_group.values())
strat = {g: {'vehicle_days': n_g[g], 'vehicles': len({vd.split('_',1)[1] for vd in vds if vd_group[vd]==g}), 'dates': len({vd.split('_',1)[0] for vd in vds if vd_group[vd]==g})} for g in groups}
def empty_rate(clusters, B=200000, seed=20261021):
    rng = random.Random(seed); keys = list(clusters); m = len(keys); empty = C.Counter(); any_empty = 0
    for _ in range(B):
        seen = set()
        for _ in range(m): seen.update(vd_group[vd] for vd in clusters[keys[rng.randrange(m)]])
        miss = [g for g in groups if g not in seen]
        if miss: any_empty += 1
        for g in miss: empty[g] += 1
    return {'replicates': B, 'any_group_empty_rate': any_empty / B, 'per_group_empty_rate': {g: empty[g] / B for g in groups}}
out = {'input': {'path': 'D:\\Codex\\NewsLab RTX5090\\数据集\\split_registration_v2\\splits\\development_v2_full_recordings.csv', 'sha256': WANT},
       'note': 'city 未认证 mapped to analysis group 城市未知组 (S1); metadata only',
       'group_vehicle_day_counts': dict(n_g), 'within_group_cluster_counts': strat,
       'clusters_spanning_groups': {'dates': [d for d in dates if len({vd_group[vd] for vd in by_date[d]}) > 1], 'vehicles': [v for v in vehs if len({vd_group[vd] for vd in by_veh[v]}) > 1]},
       'global_cluster_draw_empty_group': {'2B_dates': empty_rate(by_date), '2A_vehicles': empty_rate(by_veh)}}
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ('group_vehicle_day_counts', 'within_group_cluster_counts', 'clusters_spanning_groups')}, ensure_ascii=False))
print(json.dumps(out['global_cluster_draw_empty_group'], ensure_ascii=False))
