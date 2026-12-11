"""Print each SEGMENT_RESULT.json of a throughput run directory (host snapshots omitted) and the S4 check."""
import json
import sys
from pathlib import Path

run = Path(sys.argv[1])
s4 = run / 'S4_FUTURE_CHECK.json'
print('S4', s4.read_text(encoding='utf-8').strip() if s4.is_file() else 'absent')
for p in sorted(run.glob('*/SEGMENT_RESULT.json')):
    d = json.loads(p.read_text(encoding='utf-8'))
    d.pop('host_start', None)
    d.pop('host_end', None)
    d.pop('ledger_dir', None)
    print(p.parent.name, json.dumps(d, sort_keys=True))
