"""Numbers copied from RESULTS_MAIN.json and from the registered files, full digits; no judgement.  Writes records/TABLE.txt"""
import json
rd = lambda p: json.load(open('fetched/' + p, encoding='utf-8'))  # noqa: E731
m, g = rd('root/RESULTS_MAIN.json'), rd('reg/READINGS.json')
A = {s: rd('reg/SEED_AGGREGATES_%s.json' % s)['arms']['descriptive'] for s in ('20261006', '20261007', '20261008')}
out = []
for nm in ('S_k_minus_N6', 'S_k_minus_S'):
    for k in '235':
        x = m['main'][nm][k]
        out.append('MAIN %s k=%s point %r A95 %r AF %r state_A95 %s state_AF %s' % (nm, k, x['point'], x['A95'], x['AF'], x['state_A95'], x['state_AF']))
        for s, v in x['per_seed'].items():
            out.append('MAIN %s k=%s seed %s point %r A95 %r' % (nm, k, s, v['point'], v['A95']))
for nm, r, w, t in (('S_minus_N6', 'W2', 'W2:S-N6', 'reproduced'), ('S_minus_C_eval', 'W1', 'W1:S-C-eval', 'reproduced')):
    x, y = m[t][nm], g['endpoints'][r]
    for q in ('point', 'A95', 'AF'):
        out += ['%s three seeds %s recomputed %r' % (nm, q, x[q]), '%s three seeds %s registered %r' % (nm, q, y[q])]
    for s, v in x['per_seed'].items():
        for q in ('point', 'A95'):
            out += ['%s seed %s %s recomputed %r' % (nm, s, q, v[q]), '%s seed %s %s registered %r' % (nm, s, q, A[s][w][q])]
open('records/TABLE.txt', 'x', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print('\n'.join(out))
