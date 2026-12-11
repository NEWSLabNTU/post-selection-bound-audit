"""Print the exact saved request headers behind the first inventory refusal."""

import json
import re
from pathlib import Path

from inventory_recovery_traces import ROWS


records = Path(__file__).resolve().parent / 'records'
found, candidate = [], []
for path in sorted(records.glob('*/remote.txt')):
    text = path.read_text(encoding='utf-8')
    headers = [line for line in text.splitlines() if line.startswith('INPUT_SCRIPT=')]
    has_supervisor_name = bool(re.search(r'^INPUT_SCRIPT=supervise_\w+\.py SHA256=', text, re.MULTILINE))
    has_exit_marker = 'CL829_SMOKE_SEGMENT_EXIT' in text or 'REFERENCE_SMOKE_EXIT ' in text
    if has_supervisor_name or has_exit_marker or path.parent.name in {row[0] for row in ROWS}:
        print('RAW_DISCOVERY', json.dumps({'record': path.parent.name, 'headers': headers,
              'supervisor_filename_match': has_supervisor_name, 'exit_marker_match': has_exit_marker}, sort_keys=True))
    if has_supervisor_name:
        found.append(path.parent.name)
    if has_supervisor_name or has_exit_marker:
        candidate.append(path.parent.name)
print('RAW_INVENTORY_SETS', json.dumps({'expected': sorted(row[0] for row in ROWS), 'old_discovery': found,
      'candidate_discovery': candidate}, sort_keys=True))
