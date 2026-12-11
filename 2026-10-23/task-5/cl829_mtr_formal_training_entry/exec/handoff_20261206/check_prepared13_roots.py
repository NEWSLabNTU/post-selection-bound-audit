"""Check that a0013 parent_roots / verification_roots equal the a0012 lists plus exactly one a0012 entry, and that
replica_migration is unchanged (#N vs #6181). usage: python -B check_prepared13_roots.py N"""
import json, sys
from pathlib import Path
N = sys.argv[1]
assert N.isdecimal()
HERE = Path(__file__).resolve().parent
old = json.loads((HERE / 'recovery12/observed/6181/MTR_WOMD_S20261006_NAS.json').read_bytes())
new = json.loads((HERE / 'recovery13/observed' / N / 'MTR_WOMD_S20261006_NAS.json').read_bytes())
for key in ('parent_roots', 'verification_roots'):
    a, b = old['fields'][key]['value'], new['fields'][key]['value']
    print(key, 'old', len(a), 'new', len(b), 'prefix_equal', b[:len(a)] == a, 'added', json.dumps(b[len(a):]))
ro = json.loads((HERE / 'recovery12/observed/6181/restart_s20261006_nas.json').read_bytes())
rn = json.loads((HERE / 'recovery13/observed' / N / 'restart_s20261006_nas.json').read_bytes())
print('replica_migration_equal', ro['replica_migration'] == rn['replica_migration'], 'basis_equal', ro['basis'] == rn['basis'])
