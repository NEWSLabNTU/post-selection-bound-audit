"""Read-only, local: the basis for the seed-08 GPU chain launcher (owner order change 2026-12-07; dispatch 46d78c38
section 5, "as seed 07's"). Prints launch/<seed>/required_process_env for 20261007 and 20261008 from the seed-08 bindings
file (PRODUCTION_BINDINGS_CL788_S08_20261206.json, expected e05e764a...) and the keys that differ, and the fields the
07 preflight checked for 07 (access_check status/comparison, DELIVERY seed), read from the PC copies of 08's
access_check.json and DELIVERY.json (s08_disposition_142_copies_20261206_02), with their digests. Writes nothing.
usage: python -I -B show_s08_gpu_basis_local.py
"""
from hashlib import sha256
import json
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
BIND = TASK / 'PRODUCTION_BINDINGS_CL788_S08_20261206.json'
COPIES = T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02'
raw = BIND.read_bytes()
got = sha256(raw).hexdigest()
want = 'e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4'
print('BINDINGS', BIND.name, got, 'expected' if got == want else 'DIFFERS')
doc = json.loads(raw)
seven, eight = doc['launch']['20261007']['required_process_env'], doc['launch']['20261008']['required_process_env']
for seed, env in (('20261007', seven), ('20261008', eight)):
    print('SEED', seed)
    for k in sorted(env):
        print('  ', k, '=', env[k])
print('DIFFERING_KEYS', sorted(k for k in set(seven) | set(eight) if seven.get(k) != eight.get(k)))
print('CHECKPOINT_20261008', json.dumps(doc['checkpoints']['20261008'], sort_keys=True))
for name, keys in (('access_check.json', ('status', 'comparison', 'seed')), ('DELIVERY.json', ('seed', 'status'))):
    data = (COPIES / name).read_bytes()
    d = json.loads(data)
    print('COPY', name, sha256(data).hexdigest(), json.dumps({k: d.get(k) for k in keys}, sort_keys=True))
