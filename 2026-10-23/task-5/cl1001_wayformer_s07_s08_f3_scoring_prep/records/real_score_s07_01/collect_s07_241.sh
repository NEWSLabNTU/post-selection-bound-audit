set -eu
date "+NOW %F %T"
pgrep -u thsxw -af "driver.sh|scoring_entries.py score" | grep -v pgrep && { echo "STOP: driver still running"; exit 7; } || echo "NO_SCORING_PROCESS"
cat /home/thsxw/cl812_s07_rehearsal_01/real_score_07_01/SCORE.log; cat /home/thsxw/cl812_s07_rehearsal_01/real_score_07_01/BWRAP_CMD.txt
/usr/bin/python3 - <<'PY'
from pathlib import Path
import base64, hashlib, json
r = Path('/home/thsxw/cl812_s07_rehearsal_01/real_score_07_01')
sha = lambda b: hashlib.sha256(b).hexdigest()
b = (r / 'ACCESS_LOG.md').read_bytes()
split = 378776
assert sha(b[:split]) == 'f1ed53d7c373ac4f0ee2a76dd5f77ee998b5acb32fb3d099ef5ccae39dd622ac', 'remote log prefix differs'
allowed = ['primary/ACCESS.json', 'primary/READ_COUNTS.json', 'primary/FORMAL_RADII_RECEIPT.json', 'primary/CERTIFICATE_RADII_RECEIPT.json',
           'primary/ORDER.jsonl', 'score.rc', 'score.out', 'SCORE.log', 'BWRAP_CMD.txt', 'disposition_before.out', 'disposition_after.out', 'driver.out']
for side in ('primary', 'backup'):
    for role in ('formal', 'certificate'):
        allowed.extend(side + '/' + role + '/' + f for f in ('RECEIPT.json', 'INVALID_WINDOWS.json'))
files = {}
for name in allowed:
    p = r / name
    if p.is_file():
        raw = p.read_bytes()
        files[name] = {'sha256': sha(raw), 'bytes': base64.b64encode(raw).decode()}
print('COLLECT_JSON ' + json.dumps({'prefix_sha256': sha(b[:split]), 'log_sha256': sha(b), 'suffix': base64.b64encode(b[split:]).decode(), 'files': files,
      'failure_files': sorted(p.name for p in (r / 'primary').glob('*FAILURE*.json'))}))
PY
echo COLLECT_END
