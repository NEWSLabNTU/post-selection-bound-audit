"""Registered values the real run must reproduce -> code/launch/registered_real.json; every number copied by program.
usage: make_registered.py SUMMARIES_DIR OUT"""
import hashlib, json, os, sys
d, out = sys.argv[1:]
H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
t, a = d + '/registered/contrasts_theta.json.indexed', d + '/supplementary/a.json'
man = json.load(open(d + '/supplementary_manifest.json', encoding='utf-8'))
assert H(t).startswith('bfbb88cc'), H(t)
assert H(a) == man['supplementary/a.json'], 'a.json'
T, A = json.load(open(t, encoding='utf-8'))['tables'], json.load(open(a, encoding='utf-8'))
r = {'tables': {c: {s: {k: v[k] for k in ('point', 'day', 'cluster')} for s, v in T[c].items()} for c in ('S-N6', 'N6-C-med')},
     'donor_ratio_H': {s: A[s]['H']['ratio']['theta'] for s in ('20261006', '20261007', '20261008')}}
open(out, 'x', encoding='utf-8', newline='\n').write(json.dumps(r, indent=1, sort_keys=True, ensure_ascii=False) + '\n')
print(H(t)); print(H(a)); print(H(out)); print({c: sorted(v) for c, v in r['tables'].items()}, sorted(T['S-N6']['average']['day']), sorted(T['S-N6']['average']['cluster']))
