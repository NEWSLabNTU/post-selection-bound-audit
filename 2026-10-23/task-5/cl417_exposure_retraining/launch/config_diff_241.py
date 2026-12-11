"""Supplement 04 step 3: key-by-key comparison of the 241 arm payloads with seed 2 (56daae53...) and with each other."""
import hashlib, json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config_diff import load, flat, classify, S2
H = os.path.dirname(os.path.abspath(__file__))
def files(o): return {'job_payload': load(os.path.join(o, 'job_payload.json')), 'job': load(os.path.join(o, 'job.json')),
                      'formal_application': load(os.path.join(o, 'formal_application.json')), 'frozen_roots': load(os.path.join(o, 'frozen_roots.json'))}
s2 = {'job_payload': load(os.path.join(S2, 'job_payload.00000000_04_00.0.json'), '56daae5355d35f654032bd525fec45e1247ad3375f4d8d443ca917303945693e'),
      'job': load(os.path.join(S2, 'job.00000000_04_00.0.json')), 'formal_application': load(os.path.join(S2, 'formal_application.json')),
      'frozen_roots': load(os.path.join(S2, 'frozen_roots.json'))}
arms = {a: files(os.path.join(H, 'out', '241', 'cl417-%s-s20261007-v1' % a)) for a in ('mx', 'my')}
def diff(A, B, label):
    rows = []
    for name in A:
        fa, fb = flat(A[name]), flat(B[name])
        for k in sorted(set(fa) | set(fb)):
            if fa.get(k, '<absent>') != fb.get(k, '<absent>'):
                rows.append({'file': name, 'key': k, 'a': fa.get(k, '<absent>'), 'b': fb.get(k, '<absent>'), 'class': classify(k, fa.get(k), fb.get(k))})
    c = collections.Counter(r['class'][:1] for r in rows)
    print(label, dict(c), 'UNEXPECTED:', [r['key'] for r in rows if r['class'] == 'UNEXPECTED'], 'C keys:', sorted({r['key'] for r in rows if r['class'][0] == 'C'}))
    return rows
res = {'mx_vs_seed2': diff(s2, arms['mx'], 'mx vs seed2'), 'my_vs_seed2': diff(s2, arms['my'], 'my vs seed2'), 'mx_vs_my': diff(arms['mx'], arms['my'], 'mx vs my')}
data = json.dumps(res, indent=1, ensure_ascii=False, sort_keys=True).encode() + b'\n'
open(os.path.join(H, 'CONFIG_DIFF_241.json'), 'wb').write(data)
print('CONFIG_DIFF_241.json', hashlib.sha256(data).hexdigest())
