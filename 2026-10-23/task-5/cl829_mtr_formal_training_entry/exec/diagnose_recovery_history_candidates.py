"""Print raw old-trace candidates; do not promote parser categories to new facts."""

import json
from pathlib import Path


source = Path(__file__).resolve().parent / 'records/recovery_trace_inventory_r2.json'
inventory = json.loads(source.read_bytes())
for row in inventory['invocations']:
    analysis = row['analysis']
    print('HISTORY_RAW_DETAIL', json.dumps({'invocation': row['invocation'],
          'outside_candidates': analysis['outside_success'], 'unparsed': analysis['unparsed'],
          'forbidden_calls': analysis['forbidden_calls']}, sort_keys=True))
