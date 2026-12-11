set -eu
date "+NOW %F %T"
pgrep -u thsxw -af "scoring_entries.py f3" | grep -v pgrep || echo "NO_F3_PROCESS"
ls -la --time-style=full-iso /home/thsxw/cl812_s07_rehearsal_01/real_f3_07_01 /home/thsxw/cl812_s07_rehearsal_01/real_f3_07_01/primary /home/thsxw/cl812_s07_rehearsal_01/real_f3_07_01/backup 2>&1 || true
/usr/bin/python3 - <<'PY'
from pathlib import Path
import base64, hashlib, json
d = Path('/home/thsxw/cl812_s07_rehearsal_01/real_f3_07_01')
sha = lambda b: hashlib.sha256(b).hexdigest()
b = (d / 'ACCESS_LOG.md').read_bytes()
split = 378269
assert sha(b[:split]) == '023464df1e1e227e2fe407958fa63294f8c60663546be90913a60599391e02c1', 'remote log prefix differs'
def record(n):
    p = d / n
    if not p.is_file():
        return None
    raw = p.read_bytes()
    return {'sha256': sha(raw), 'bytes': base64.b64encode(raw).decode()}
print('COLLECT_JSON ' + json.dumps({'prefix_sha256': sha(b[:split]), 'log_sha256': sha(b), 'suffix': base64.b64encode(b[split:]).decode(),
      'files': {n: record(n) for n in ['primary/F3.json', 'backup/F3.json', 'primary/ACCESS.json', 'primary/READ_COUNTS.json', 'f3.out', 'f3.rc']}}))
PY
echo COLLECT_END
