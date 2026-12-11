"""Stream the bounded 241 census receipt to this local task directory."""
import datetime
import hashlib
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parent
request = (root / 'resume_training_mask_census_241.sh').read_bytes()
out = root / 'recovery_receipt'
out.mkdir()
clock = lambda: datetime.datetime.now().astimezone().isoformat(timespec='seconds')
start = clock()
command = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
           '-o', 'ConnectTimeout=15', '-o', 'ServerAliveInterval=15',
           '-o', 'ServerAliveCountMax=4', 'thsxw@10.4.42.241', 'bash --noprofile --norc -s']
with (out / 'stdout.txt').open('xb') as stdout, (out / 'stderr.txt').open('xb') as stderr:
    result = subprocess.run(command, input=request, stdout=stdout, stderr=stderr)
meta = dict(rc=result.returncode, start=start, end=clock(), request_sha256=hashlib.sha256(request).hexdigest())
for field in ['stdout', 'stderr']:
    meta[field+'_sha256'] = hashlib.sha256((out / (field+'.txt')).read_bytes()).hexdigest()
(out / 'meta.json').write_text(json.dumps(meta, indent=2)+'\n', encoding='utf-8')
print(json.dumps(meta), flush=True)
raise SystemExit(result.returncode)
