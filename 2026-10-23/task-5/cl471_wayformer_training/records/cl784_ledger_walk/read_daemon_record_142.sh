#!/usr/bin/env bash
set -eu
nvidia-smi -L >/dev/null
date -Iseconds
exec /usr/bin/python3 -I -S -B - <<'CL784_PY'
import json
import re
from pathlib import Path

state_file = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
log_file = Path('/tmp3/thsxw_wf/formal_logs/formal_daemon_v3_2.log')
state = json.loads(state_file.read_bytes())
print('STATE_FILE', state_file)
for run, entry in sorted(state['runs'].items()):
    if re.fullmatch(r'formal-s2026100[678]-v[0-9]+', run):
        record = {key: entry[key] for key in ('seed', 'version', 'state', 'started', 'ended', 'result') if key in entry}
        record['reported_epoch'] = state.get('reported', {}).get(run)
        print('RUN', run, json.dumps(record, sort_keys=True))
print('LOG_FILE', log_file)
lines = log_file.read_text(encoding='utf-8').splitlines()
for number, line in enumerate(lines, 1):
    if re.search(r' finished formal-s2026100[678]-v[0-9]+$| status .* formal-s2026100[678]-v[0-9]+ .* epoch 150 ', line):
        print('LOG_LINE', number, line)
last = [(number, line) for number, line in enumerate(lines, 1)
        if re.search(r' status .* formal-s20261008-v[0-9]+ ', line)]
if last:
    print('LATEST_08_PERIODIC_STATUS', *last[-1])
CL784_PY
