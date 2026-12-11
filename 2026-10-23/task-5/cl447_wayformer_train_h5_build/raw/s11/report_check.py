import json, re
d = json.load(open('evidence/s11/runs/eq0001/compare_v1.json'))
t = open('REPORT_CL447_SUPPLEMENT_11.md', encoding='utf-8').read()
per = d['H_h5']['per_dataset']
bad = n = 0
for k, v in per.items():
    if not v['records_differ']:
        n += 1
        bad += t.count('`%s`' % k) < 1
        continue
    row = next(l for l in t.splitlines() if l.startswith('| `%s` |' % k))
    for f in ('records_differ', 'records_same_rows_other_order', 'elements_differ', 'elements_in_differing_records'):
        n += 1
        bad += format(v[f], ',') not in row
    if v['max_ulp']:
        n += 1
        bad += format(v['max_ulp'], ',') not in row
for x in (d['H_h5']['records_with_any_difference'], d['H_h5']['arrays_compared'], d['P1_provenance']['descriptive']['slots_other_set']):
    n += 1
    bad += format(x, ',') not in t
print('report values checked against compare_v1.json:', n, 'mismatches', bad, '| identical datasets', sum(not v['records_differ'] for v in per.values()), 'of', len(per))
