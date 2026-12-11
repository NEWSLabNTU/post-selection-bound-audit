"""Read-only, local: print launch/<seed>/required_process_env for 20261006 and 20261007 from the bindings file
(PRODUCTION_BINDINGS_CL788.json, expected d23bf877...), and the keys whose values differ between the two seeds.
Basis for the seed-07 GPU chain environment (dispatch 46d78c38 section 5: "as seed 06's chain ran them").
usage: python -I -B show_required_env_s06_s07_local.py
"""
from hashlib import sha256
import json
from pathlib import Path

PATH = Path(__file__).resolve().parents[2] / 'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'
EXPECTED = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
raw = PATH.read_bytes()
actual = sha256(raw).hexdigest()
print('BINDINGS', PATH.name, actual, 'expected' if actual == EXPECTED else 'DIFFERS')
launch = json.loads(raw)['launch']
six, seven = launch['20261006']['required_process_env'], launch['20261007']['required_process_env']
for seed, env in (('20261006', six), ('20261007', seven)):
    print('SEED', seed)
    for k in sorted(env):
        print('  ', k, '=', env[k])
print('DIFFERING_KEYS', sorted(k for k in set(six) | set(seven) if six.get(k) != seven.get(k)))
