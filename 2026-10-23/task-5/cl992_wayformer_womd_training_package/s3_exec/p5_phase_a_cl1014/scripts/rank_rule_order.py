"""Rank of a scene in the RULE_P4_32_RECORDS order (sha256(scenario_id) hex ascending) over the shard-00008 identity
dump; prints the first 32 and the rank of the scene named on the command line."""
import hashlib, json, sys, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / 'records' / 'S2_IDENTITY00008_console.txt'
ids = [json.loads(l[3:]) for l in p.read_text(encoding='utf-8').splitlines() if l.startswith('ID ')]
ids = [r['scenario_id'] for r in ids if r['sdc_current_valid']]
order = sorted(ids, key=lambda s: hashlib.sha256(s.encode('ascii')).hexdigest())
print('SCENES', len(order))
print('FIRST32', ' '.join(order[:32]))
for k in sys.argv[1:]:
    print('RANK', k, order.index(k) + 1 if k in order else 'absent')
