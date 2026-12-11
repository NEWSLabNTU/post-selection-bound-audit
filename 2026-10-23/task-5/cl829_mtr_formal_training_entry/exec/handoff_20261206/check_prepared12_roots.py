"""Check that a0012 parent_roots / verification_roots equal the a0011 lists plus exactly one a0011 entry, and that
replica_migration is unchanged (#6181 vs #6151). usage: python -B check_prepared12_roots.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
old = json.loads((HERE / 'recovery11/observed/6151/MTR_WOMD_S20261006_NAS.json').read_bytes())
new = json.loads((HERE / 'recovery12/observed/6181/MTR_WOMD_S20261006_NAS.json').read_bytes())
for key in ('parent_roots', 'verification_roots'):
    a, b = old['fields'][key]['value'], new['fields'][key]['value']
    print(key, 'old', len(a), 'new', len(b), 'prefix_equal', b[:len(a)] == a, 'added', json.dumps(b[len(a):]))
ro = json.loads((HERE / 'recovery11/observed/6151/restart_s20261006_nas.json').read_bytes())
rn = json.loads((HERE / 'recovery12/observed/6181/restart_s20261006_nas.json').read_bytes())
print('replica_migration_equal', ro['replica_migration'] == rn['replica_migration'], 'basis_equal', ro['basis'] == rn['basis'])
