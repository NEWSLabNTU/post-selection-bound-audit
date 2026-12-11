set -eu
t=/mnt/evo/thsxw/cl436_a_dev35_02
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$py" -I -B - <<'PYEOF'
from pathlib import Path
import hashlib
import json
import os
import re
import sys

t = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
sys.path.insert(0, str(t / 'tools/exec'))
from cl888_rehearsal_capacity import RAM_FLOOR, site_observation

def ref(p):
    return {'path': str(p), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}

exit_file = t / 'source_stage.exit'
if not exit_file.is_file():
    print(json.dumps({'status': 'running', 'pid': 3192178, 'capture_bytes': (t / 'source_stage.out').stat().st_size}))
    raise SystemExit(0)
rc = int(exit_file.read_text().strip())
if rc != 0:
    for f in ('extract.err', 'extract_verify.err', 'generate.err', 'adapter_check.err'):
        p = t / 'stage' / f
        if p.is_file() and p.stat().st_size:
            tail = p.read_text(errors='replace').splitlines()[-1]
            m = re.fullmatch(r'([A-Za-z_]+Error): ([A-Za-z0-9 _/()-]{1,110})', tail)
            print(json.dumps({'status': 'failed', 'exit': rc, 'ref': ref(p),
                              'bounded_error': m[0] if m else 'original retained on 241'}, sort_keys=True))
    raise SystemExit(0)
stage = t / 'stage/STAGE_RECEIPT.json'
d = json.loads(stage.read_bytes())
launcher = json.loads((t / 'source_stage.out').read_text().splitlines()[-1])
if launcher != {'status': 'pass', 'receipt': ref(stage)} or d['purpose'] != 'CL436-A-staged-r5':
    raise SystemExit('stage terminal binding')
counts = json.loads(Path(d['adapter_check']['path']).read_text().splitlines()[-1])
if (counts['prenative'], counts['cached'], counts['exceptions']) != (5867, 5858, 9):
    raise SystemExit('stage census binding')
for key in ('adapter', 'extract', 'extract_verify', 'stage', 'adapter_check'):
    if ref(Path(d[key]['path'])) != d[key]:
        raise SystemExit('stage output binding')
site = {'host': 'newslab-server-241', 'budget': {'ram_bytes': RAM_FLOOR, 'disk_bytes': 8500000000},
        'pending_stage_bytes': 0}
print(json.dumps({'status': 'pass', 'stage_exit': rc, 'stage_receipt': launcher['receipt'],
                  'adapter': d['adapter'], 'extract': d['extract'], 'adapter_check': d['adapter_check'],
                  'counts': {k: counts[k] for k in ('prenative','cached','exceptions')},
                  'post_stage_resource': site_observation(site),
                  'reader_claimed': os.path.lexists(t / 'ADMISSION.jsonl') or os.path.lexists(t / 'run')}, sort_keys=True))
PYEOF
