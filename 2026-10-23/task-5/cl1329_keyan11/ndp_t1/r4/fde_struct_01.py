"""Structure of the endpoint-aggregate files of one SYNTHETIC walk output (research 11, 2026-12-23, PC only): per seed
file the status, gate, cell names and whether replicates are present; for the joint file the status, passing, label,
reason, pooled cell names and each seed entry's gate.  Prints no value.  Refuses an output whose seed rows are not the
invented 'fixture' windows.  usage: fde_struct_01.py <out folder>"""
import json, sys
from pathlib import Path

out = Path(sys.argv[1])
with open(out / '20261006' / 'actions.jsonl', 'rb') as f:
    assert json.loads(f.readline())['id'].startswith('fixture'), 'not a synthetic output'
folder = out / 'endpoint_aggregates'
for s in ('20261006', '20261007', '20261008'):
    d = json.loads((folder / (s + '.json')).read_bytes())
    print('SEED', s, 'status', d.get('status'), 'gate', d.get('gate'), 'cells', sorted(d.get('cells', {})),
          'replicates', len(d.get('replicates', [])), 'failure', d.get('failure'))
j = json.loads((folder / 'joint.json').read_bytes())
print('JOINT status', j.get('status'), 'passing', j.get('passing'), 'label', j.get('label'), 'reason', j.get('reason'),
      'failure', j.get('failure'))
print('JOINT pooled cells', sorted(j['pooled']) if j.get('pooled') else None,
      'pooled keys', sorted(next(iter(j['pooled'].values()))) if j.get('pooled') else None)
for s, d in sorted(j.get('seeds', {}).items()):
    print('JOINT seed', s, 'gate', d.get('gate'), 'cells', sorted(d.get('cells', {})), 'has replicates', 'replicates' in d)
rs = json.loads((out / 'restricted_summary.json').read_bytes())
print('SUMMARY status', rs.get('status'), 'n_passing', rs.get('n_passing'), 'label', rs.get('label'),
      'per_seed', sorted(rs.get('per_seed', {})))
