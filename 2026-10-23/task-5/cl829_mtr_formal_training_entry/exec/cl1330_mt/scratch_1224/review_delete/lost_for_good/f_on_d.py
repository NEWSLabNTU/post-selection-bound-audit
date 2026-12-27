import os, common_lost as K
from hashlib import sha256
a = K.S + r'\w\review26\c_break\runs\fit_moved_01\root\records_20261006'
h = lambda p: sha256(open(K.L(p), 'rb').read()).hexdigest()
d = K.rows('inv_d.tsv')
for s in ('stage_01', 'stage_02'):
    p = a + '\\' + s + '\\F'; n = os.path.getsize(K.L(p)); same = [x[0] for x in d if x[1] == n]
    print(s, n, h(p)[:12], 'files of this size on D', len(same), 'equal', [q[len(K.R) + 1:] for q in same if h(q) == h(p)][:3])
print(open(K.L(a.replace('records_20261006', r'admin\STORE_20261006.jsonl'))).read().count('"sealed"') if os.path.exists(K.L(a.replace('records_20261006', r'admin\STORE_20261006.jsonl'))) else 'no store log')
print([l[:230] for l in open(K.L(a.replace('records_20261006', r'admin\STORE_20261006.jsonl'))).read().splitlines() if '"F"' in l or '/F"' in l][:4])
