"""CL739 own tooling: print T_real, V, rho and the reference summary of each level of a supp07_readings.json."""
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
for k, v in d['levels'].items():
    for a in ('nested', 'pair_equal'):
        r = v[a]['reference']
        print(k, a, 'T_real=%.6g' % v[a]['T_real'], 'V=%.6g' % v[a]['V_mean'], 'rho=%s' % v[a]['rho'], 'ref_mean=%.6g q025=%.6g q975=%.6g g=%s h=%s pos=%.4f' % (r['ref_mean'], r['ref_q025'], r['ref_q975'], r['g'], r['h'], r['position']),
              'reg19_min/max=%.4g/%.4g' % (min(v[a]['registered_draws_T']), max(v[a]['registered_draws_T'])))
    print(k, 'units', v['units'])
