"""Print the structure and key values of a CL1005 SUMMARY.json / RUN_CHECKS.json pair.  usage: look_summary.py DIR"""
import json
import os
import sys

d = sys.argv[1]
S = json.load(open(os.path.join(d, 'SUMMARY.json'), encoding='utf-8'))
K = json.load(open(os.path.join(d, 'RUN_CHECKS.json'), encoding='utf-8'))
r = S['results']
print('meta', json.dumps(S['meta'], ensure_ascii=False)[:600])
print('readings keys', list(r['readings']))
print(json.dumps(r['readings'], indent=1)[:3500])
for s, c in K['systems'].items():
    print(s, 'checks', json.dumps(c['checks']))
    print(s, 'forwards', json.dumps({k: v for k, v in c['forwards'].items() if k != 'model'}),
          'torch_threads', c['forwards']['model'].get('torch_threads'), 'max_abs_diff', c['max_abs_diff'])
a = r['average']
print('avg keys', list(a))
print('arms', list(a['arms']))
print('posthoc', {k: (v.get('value') if isinstance(v, dict) and 'value' in v else '...') for k, v in a['posthoc'].items()})
print('new_forwards', json.dumps(a['new_forwards_per_window'])[:900])
print('approx', json.dumps({k: v.get('n_combinations') for k, v in a['additive_approximation'].items()}))
