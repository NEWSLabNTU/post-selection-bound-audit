set -eu
date "+NOW %F %T"
pgrep -u thsxw -af "driver.sh|scoring_entries.py score" | grep -v pgrep && { echo "STOP: driver still running"; exit 7; } || echo "NO_SCORING_PROCESS"
cat /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01/SCORE.log; cat /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01/BWRAP_CMD.txt
/usr/bin/python3 - <<'PY'
from pathlib import Path
import base64, hashlib, json
r = Path('/home/thsxw/cl812_s08_rehearsal_01/real_score_08_01')
sha = lambda b: hashlib.sha256(b).hexdigest()
b = (r / 'ACCESS_LOG.md').read_bytes()
split = 379925
assert sha(b[:split]) == '29966cc337040e095f0756f7726215ed8f7ca63cd21b9f7465cef07d0d89630f', 'remote log prefix differs'
allowed = ['primary/ACCESS.json', 'primary/READ_COUNTS.json',
           'primary/ORDER.jsonl', 'score.rc', 'score.out', 'SCORE.log', 'BWRAP_CMD.txt', 'disposition_before.out', 'disposition_after.out', 'driver.out']
digest_only = ['primary/FORMAL_RADII_RECEIPT.json', 'primary/CERTIFICATE_RADII_RECEIPT.json']  # release 2.3: digests only
for side in ('primary', 'backup'):
    for role in ('formal', 'certificate'):
        allowed.append(side + '/' + role + '/RECEIPT.json')
        digest_only.append(side + '/' + role + '/INVALID_WINDOWS.json')
files = {}
for name in allowed:
    p = r / name
    if p.is_file():
        raw = p.read_bytes()
        files[name] = {'sha256': sha(raw), 'bytes': base64.b64encode(raw).decode()}
for name in digest_only:
    p = r / name
    if p.is_file():
        files[name] = {'sha256': sha(p.read_bytes()), 'digest_only': True}
print('COLLECT_JSON ' + json.dumps({'prefix_sha256': sha(b[:split]), 'log_sha256': sha(b), 'suffix': base64.b64encode(b[split:]).decode(), 'files': files,
      'failure_files': sorted(p.name for p in (r / 'primary').glob('*FAILURE*.json'))}))
PY
echo COLLECT_END
