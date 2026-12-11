# -*- coding: utf-8 -*-
"""F1 city fact table (ruling 2026-11-02 14:23 item 2). Reads ONLY the two bound split files below.
Run from plan_2026-10-31_first_training/f1_facts:  python3 f1_city_facts.py f1_city_facts.json"""
import csv, json, hashlib, os, sys, collections as C
BASE = os.path.join(os.path.expanduser('~'), 'mnt', 'D:--Codex', 'NewsLab RTX5090', '数据集', 'split_registration_v2', 'splits')
FILES = {'train': ('train_pool_v2_recordings.csv', 'ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b'),
         'dev': ('development_v2_full_recordings.csv', '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df')}
UNAUTH = '未认证'
rows = {}
for k, (fn, want) in FILES.items():
    p = os.path.join(BASE, fn); got = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    if got != want: sys.exit('SHA mismatch %s: %s' % (fn, got))
    rows[k] = list(csv.DictReader(open(p, encoding='utf-8', newline='')))
rows['merged'] = rows['train'] + rows['dev']
def facts(R):
    dc, vc, vdc, dvd, vvd = (C.defaultdict(set) for _ in range(5))
    for r in R:
        d, v = r['vehicle_day'].split('_', 1)
        dc[d].add(r['city']); vc[v].add(r['city']); vdc[r['vehicle_day']].add(r['city']); dvd[d].add(r['vehicle_day']); vvd[v].add(r['vehicle_day'])
    cert = lambda s: {c for c in s if c != UNAUTH}
    return {
        'recordings': len(R), 'vehicle_days': len(vdc), 'literal_dates': len(dc), 'literal_vehicle_ids': len(vc),
        'vehicle_days_by_city': dict(C.Counter(next(iter(s)) if len(s) == 1 else 'MULTI' for s in vdc.values())),
        'vehicle_days_spanning_cities': sum(1 for s in vdc.values() if len(s) > 1),
        'rows_by_city_and_status': {'%s | %s' % k: n for k, n in sorted(C.Counter((r['city'], r['city_status']) for r in R).items())},
        'dates_with_2plus_certified_cities': sorted(d for d, s in dc.items() if len(cert(s)) > 1),
        'dates_multi_city_only_via_unauth': sorted(d for d, s in dc.items() if len(s) > 1 and len(cert(s)) <= 1),
        'vehicle_ids_with_2plus_certified_cities': sorted(v for v, s in vc.items() if len(cert(s)) > 1),
        'vehicle_ids_certified_plus_unauth': {v: sorted(s) for v, s in vc.items() if len(s) > 1 and len(cert(s)) <= 1},
        'unauth_vehicle_days': sorted(vd for vd, s in vdc.items() if UNAUTH in s),
        'dates_with_multiple_vehicle_days': sum(1 for s in dvd.values() if len(s) > 1),
        'vehicle_ids_on_multiple_days': sum(1 for s in vvd.values() if len(s) > 1),
    }
out = {'inputs': {k: {'path': os.path.join('D:\\Codex\\NewsLab RTX5090\\数据集\\split_registration_v2\\splits', v[0]), 'sha256': v[1]} for k, v in FILES.items()},
       'facts': {k: facts(R) for k, R in rows.items()}}
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, f in out['facts'].items():
    print(k, f['recordings'], f['vehicle_days'], f['literal_dates'], f['literal_vehicle_ids'], len(f['dates_with_2plus_certified_cities']), len(f['dates_multi_city_only_via_unauth']), len(f['vehicle_ids_with_2plus_certified_cities']), len(f['vehicle_ids_certified_plus_unauth']), len(f['unauth_vehicle_days']), f['vehicle_days_spanning_cities'])
