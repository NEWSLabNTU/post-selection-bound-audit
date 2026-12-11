nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477: read-only check of the wave-2 ROSTER receipt and identity map against the wave-1 archive (reader receipts.py:338-344).
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
W=/home/thsxw/cl131/cl308_womd_noise_w1/work
sha256sum $W/gates/GATE_ROSTER.json $W/gates/IDENTITY_MAP.jsonl $W/gates_wave1/IDENTITY_MAP.jsonl
$P -I - <<'PY'
import json
W = '/home/thsxw/cl131/cl308_womd_noise_w1/work'
r = json.load(open(W + '/gates/GATE_ROSTER.json'))
print('passed', r['passed'], 'failures', r['failures'], 'fail_samples', r['fail_samples'][:3])
print('per_seed', json.dumps(r['per_seed'], sort_keys=True))
print('totals_ok', all(r['totals'][k] == v for k, v in r['expected_totals'].items()), 'lexical', r['lexical_independent_equal'], 'npz', r['cache_npz_verified'])
print('ledger digests bound', sorted(r['bindings']['formal_ledger_sha256']))
a = [json.loads(l) for l in open(W + '/gates_wave1/IDENTITY_MAP.jsonl')]
b = [json.loads(l) for l in open(W + '/gates/IDENTITY_MAP.jsonl')]
same_keys = [x['scenario_id'] for x in a] == [x['scenario_id'] for x in b]
bad = 0
for x, y in zip(a, b):
    fx, fy = x.get('formal_shards') or {}, y.get('formal_shards') or {}
    ok = ({k: v for k, v in x.items() if k != 'formal_shards'} == {k: v for k, v in y.items() if k != 'formal_shards'}
          and all(fy.get(s) == fx[s] for s in fx) and fy.get('20261008') is not None)
    bad += not ok
print('identity map: rows', len(a), len(b), 'same keys', same_keys, 'rows failing the wave rule', bad)
PY
echo === end
