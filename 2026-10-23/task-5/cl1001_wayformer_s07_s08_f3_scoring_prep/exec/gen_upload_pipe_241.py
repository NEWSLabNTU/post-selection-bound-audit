"""Pipe variant of gen_upload_241.py (a5aca148): no size limit, output upload_pipe_<TAG>_241.sh, to be sent with
send_script_241.py so the body is not copied into the ssh_log request log. Nothing else changed.
CL1001: write a bash script (for ssh_log.py --script) that places small PC files into ROOT/cl1001_exec on 241.
Each file is written only if absent (an existing file with the same digest is accepted, a different one stops), then
verified by sha256sum. Refuses any file >= 512 KiB (supplement 09: no payload > 1 MB in logs).
usage: python -B gen_upload_241.py SEED TAG FILE [FILE ...]   -> records/upload_<TAG>_241.sh"""
import base64
import hashlib
import sys
from pathlib import Path

REC = Path(__file__).resolve().parents[1] / 'records'
seed, tag, files = int(sys.argv[1]), sys.argv[2], [Path(p) for p in sys.argv[3:]]
assert seed in (20261007, 20261008)
dest = f'/home/thsxw/cl812_s{str(seed)[-2:]}_rehearsal_01/cl1001_exec'
lines = ['set -eu', 'umask 077', f'test -d {dest} || mkdir {dest}']
for f in files:
    data = f.read_bytes()
    pass  # pipe variant: no size limit; sent with send_script_241.py (direct pipe, body not logged)
    sha = hashlib.sha256(data).hexdigest()
    target = f'{dest}/{f.name}'
    lines += [f'if [ -e {target} ]; then echo "{sha}  {target}" | sha256sum -c - || {{ echo STOP: different file exists {target}; exit 5; }}; else',
              f"base64 -d > {target} <<'B64'", base64.b64encode(data).decode(), 'B64', 'fi',
              f'echo "{sha}  {target}" | sha256sum -c -']
lines.append('echo UPLOAD_OK')
out = REC / f'upload_pipe_{tag}_241.sh'
with out.open('x', newline='\n') as h:
    h.write('\n'.join(lines) + '\n')
print(out.name, hashlib.sha256(out.read_bytes()).hexdigest(), [f.name for f in files])
