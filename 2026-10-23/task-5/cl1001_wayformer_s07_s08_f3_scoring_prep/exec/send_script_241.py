"""CL1001: send one script larger than 1 MB to 241 over a direct ssh pipe (supplement 09 item 2, "another transfer
method"), so its body is not copied into the ssh_log request log. Records only: script path, size, SHA-256, rc, clock,
and stdout/stderr (each kept only if under 1 MB, else its size and SHA-256).
usage: python -B send_script_241.py SCRIPT EXPECT_SHA256 TAG    -> records/SEND_<TAG>.json (new file, never overwritten)"""
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

script, expect, tag = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
out = Path(__file__).resolve().parents[1] / 'records' / f'SEND_{tag}.json'
data = script.read_bytes()
assert hashlib.sha256(data).hexdigest() == expect, 'script digest differs'
assert not out.exists(), 'record exists'
ssh = ['ssh', '-oBatchMode=yes', '-oStrictHostKeyChecking=yes', '-oConnectTimeout=15', 'thsxw@10.4.42.241',
       'bash --noprofile --norc -s']
start = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
p = subprocess.run(ssh, input=data, capture_output=True, timeout=1800)
end = datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def keep(b):
    if len(b) < 1_000_000:
        return b.decode('utf-8', 'backslashreplace')
    return dict(size=len(b), sha256=hashlib.sha256(b).hexdigest())


rec = dict(script=str(script), size=len(data), sha256=expect, start=start, end=end, rc=p.returncode,
           stdout=keep(p.stdout), stderr=keep(p.stderr))
with out.open('x', encoding='utf-8') as f:
    json.dump(rec, f, ensure_ascii=False, indent=1)
print('SEND', tag, 'rc', p.returncode, 'stdout', json.dumps(rec['stdout'])[-400:], 'stderr', json.dumps(rec['stderr'])[-400:])
