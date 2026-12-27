"""Counts and flags for the rejoin report from the two export files, no result values (research 11, 2026-12-25).
Prints, from NDPX4_OUT (0958dcc6...): census windows/skipped per seed; projection_seed windows, empty donor pools,
max_bound_violation_is_zero, status == 'complete' per seed; per pair the CL176 state (status, reason, windows,
seeds_with_tie_windows), CL168 row count, item11 keys; equality of the three 'passing' lists (endpoint joint,
restricted summary, extension) as booleans only; projection status == 'complete'.
From NDPXP2_OUT (65023a5b...): per pair independent_of_choice_all, rows, fields that differ between rules, per rule
recon_ok and positive_ties, the three compares (leaves, differ, same_structure, number of differing row labels), the
tie counts (windows, incidences, kinds, inside_duplicate_group).
No band, point, mean, gate word or seed list is printed.
usage: python -I -B report_facts_01.py"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
F4 = HERE / 'NDPX4_OUT_NDPNet-CL1330-T1-a01-rejoin.txt'
FP = HERE / 'NDPXP2_OUT_NDPNet-CL1330-T1-a01-rejoin.txt'
WANT = {F4: '0958dcc60357c174939f210b9316641ef41a437cb1029f5c6b449dc386cbc924',
        FP: '65023a5b58d7374c0b9b87e74d1fffc06370774456116bd1246a4a8ae953ed28'}
for p, w in WANT.items():
    assert hashlib.sha256(p.read_bytes()).hexdigest() == w, p.name


def load(p, prefix):
    t = p.read_bytes().decode('utf-8').rstrip('\n')
    assert t.startswith(prefix + ' ')
    return json.loads(t[len(prefix) + 1:])


X = load(F4, 'NDPX')['groups']
SEEDS = ('20261006', '20261007', '20261008')
for s in SEEDS:
    c, p = X['census'][s], X['projection_seed'][s]
    print('SEED', s, 'census_windows', c['windows'], 'census_skipped', c['skipped'], 'proj_windows', p['windows'],
          'empty_pool_windows', p['empty_pool_windows'], 'max_bound_violation_is_zero', p['max_bound_violation_is_zero'],
          'proj_seed_status_complete', p['status'] == 'complete')
for k in sorted(X['extension']['pairs']):
    q = X['extension']['pairs'][k]
    c = q['cl176']
    if 'status' in c:
        c176 = dict(status=c['status'], reason=c.get('reason'), windows=c.get('windows'),
                    seeds_with_tie_windows=c.get('seeds_with_tie_windows'))
    else:
        c176 = dict(status='output', rows=len(c.get('rows', {})))
    print('PAIR', k, 'cl168_rows', len(q['cl168']['rows']), 'cl176', json.dumps(c176, sort_keys=True),
          'item11_keys', sorted(q['item11']))
E, R, XT = X['endpoint']['joint']['passing'], X['restricted_summary']['passing'], X['extension']['passing']
print('PASSING endpoint_eq_restricted', sorted(E) == sorted(R), 'extension_eq_restricted', sorted(XT) == sorted(R),
      'n', len(E), len(R), len(XT))
print('PROJECTION status_complete', X['projection']['status'] == 'complete')
P = load(FP, 'NDPXP')
print('POSTHOC rules', P['rules'], 'tolerance', P['tolerance'], 'registered', json.dumps(P['registered']))
for k in sorted(P['posthoc']):
    q = P['posthoc'][k]
    nd, nf = 0, 0

    def walk(x):
        global nd, nf
        if isinstance(x, dict) and 'independent_of_choice' in x:
            nf += 1
            nd += x['independent_of_choice'] is False
        elif isinstance(x, dict):
            for v in x.values():
                walk(v)
    walk(q['rows'])
    cmp = {n: dict(leaves=v['leaves'], differ=v['differ'], same_structure=v['same_structure'], rows=len(v['rows']))
           for n, v in q['compare'].items()}
    print('POSTHOC', k, 'independent_of_choice_all', q['independent_of_choice_all'], 'rows', len(q['rows']),
          'fields', nf, 'fields_differ', nd)
    print('POSTHOC', k, 'by_rule', json.dumps(q['by_rule'], sort_keys=True))
    print('POSTHOC', k, 'compare', json.dumps(cmp, sort_keys=True))
    print('POSTHOC', k, 'ties', json.dumps(q['ties'], sort_keys=True))
