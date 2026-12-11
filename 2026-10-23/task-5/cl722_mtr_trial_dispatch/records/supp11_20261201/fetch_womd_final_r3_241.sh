nvidia-smi -L
set -euo pipefail
date -Ins
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
test "$(cat trial_run03.exit)" = 0
test "$(cat full_run03.exit)" = 0
printf 'SUPP09_RUN trial exit 0\nSUPP09_RUN full exit 0\n'
/usr/bin/python3 -I -S -B - <<'PY'
import base64
import hashlib
import gzip
import json
from pathlib import Path


runtime = Path.cwd()
root = Path('/home/thsxw/labdrive_home/mtr_womd_lzf_v1')
certificate = 'MTR_WOMD_LZF_V1_LANDING_CERTIFICATE.json'
binding = 'da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1'
with open('/proc/self/mountinfo', encoding='utf8') as stream:
    match, = [line.split() for line in stream if line.split()[4] == str(root.parent)]
assert match[match.index('-')+1:match.index('-')+3] == ['fuse.sshfs', 'thsxw@140.112.28.100:/home']
assert root.resolve(strict=True) == root and root.stat().st_dev == root.parent.stat().st_dev
local = (runtime/certificate).read_bytes()
actual = (root/certificate).read_bytes()
assert actual == local
result = json.loads(local)
assert (result['file_count'], result['shards'], result['records'], result['total_bytes'], result['source_manifest_sha256']) == (
        300, 100, 486991, 207770522588, binding)
pilot, = [l for l in (runtime/'trial_run03.log').read_text().splitlines() if l.startswith('SUPP09_WOMD_TRIAL_COMPLETE ')]
terminal, = [l for l in (runtime/'full_run03.log').read_text().splitlines() if l.startswith('SUPP09_WOMD_COMPLETE ')]
assert hashlib.sha256(local).hexdigest() == json.loads(terminal.partition(' ')[2])['sha256']
log = (runtime/'verified.jsonl').read_bytes()
assert len(log.splitlines()) == 300
print(pilot)
print(terminal)
print('SUPP09_WOMD_LANDING_CERT_B64', base64.b64encode(actual).decode())
print('SUPP09_WOMD_VERIFIED_JOURNAL_B64', base64.b64encode(log).decode())
audit=(runtime/'job_classifications_r3.jsonl').read_bytes()
print('SUPP10_WOMD_GUARD_AUDIT_SHA', hashlib.sha256(audit).hexdigest())
print('SUPP10_WOMD_GUARD_AUDIT_GZ_B64', base64.b64encode(gzip.compress(audit, mtime=0)).decode())
PY
date -Ins
