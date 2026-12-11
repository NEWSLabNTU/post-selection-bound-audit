set -euo pipefail
nvidia-smi
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
/usr/bin/python3 -I -S -B - <<'CL829_S1_ARTIFACTS'
import base64
import hashlib
import json
from pathlib import Path

root = Path('/home/thsxw/mtr_formal_241/womd_accept_20261202_01')
names = ('summary.json','sample_manifest.jsonl','initial_model_digests.json','comparisons.jsonl')
artifacts = {}
for name in names:
    path = root/'s1_minimal'/name
    raw = path.read_bytes()
    artifacts[name] = {'path':str(path),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
    if name == 'sample_manifest.jsonl':
        assert len(raw.splitlines()) == 64
        print('CL829_S1_SAMPLES_BASE64',base64.b64encode(raw).decode())
    elif name == 'summary.json':
        print('CL829_S1_FINAL_SUMMARY',raw.decode().strip())
print('CL829_S1_ARTIFACTS',json.dumps(artifacts,sort_keys=True))
CL829_S1_ARTIFACTS
set -euo pipefail
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'CL829_WOMD_CLOSE'
import json
import os
from pathlib import Path

root = '/home/thsxw/mtr_formal_241/womd_accept_20261202_01'
matching = []
for proc in Path('/proc').iterdir():
    if not proc.name.isdecimal() or int(proc.name) == os.getpid():
        continue
    try:
        if proc.stat().st_uid != os.getuid():
            continue
        arguments = (proc / 'cmdline').read_bytes().split(b'\0')
        cwd = os.readlink(proc / 'cwd')
    except (FileNotFoundError, PermissionError, ProcessLookupError):
        continue
    if cwd == root or cwd.startswith(root + '/') or any(arg.startswith((root+'/').encode()) for arg in arguments):
        matching.append({'pid': proc.name, 'cwd': cwd})
task = Path(root)
requests = sorted(p.name for p in (task/'archive_requests').glob('*.archive_request.json'))
received = sorted(p.name for p in (task/'archive_acks').glob('*.archive_ack.json'))
missing = [name for name in requests if name.replace('.archive_request.','.archive_ack.') not in received]
print('CL829_WOMD_241_CLOSEOUT',json.dumps({'own_processes':matching,'pending_archive_requests':missing,'requests':len(requests),'acknowledgements':len(received)},sort_keys=True))
raise SystemExit(int(bool(matching or missing)))
CL829_WOMD_CLOSE
