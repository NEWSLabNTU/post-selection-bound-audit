"""Print the summary of one SMOKE_RESULT_<label>.json (host side)."""
import json, sys
d = json.load(open(sys.argv[1]))
print('passed', d['passed'], 'torch', d.get('torch'), 'cuda', d.get('cuda'), 'python', d['python'], 'env', d.get('env'))
print('guard passed', d['guard']['passed'])
print('guard', json.dumps(d['guard'], sort_keys=True)[:2500])
print('load_adapter', json.dumps(d.get('load_adapter'), default=str)[:900])
for k, r in d['paths'].items():
    print(k, r['outcome'], r['seconds'], json.dumps(r.get('forward'))[:1400], r.get('exception'))
    if r.get('traceback'):
        print(r['traceback'][-2500:])
if d.get('setup_exception'):
    print('setup', d['setup_exception'], d['setup_traceback'][-2500:])
print('h5_guard_after_paths', d.get('h5_guard_after_paths'), 'zero', d.get('h5_guard_zero'))
