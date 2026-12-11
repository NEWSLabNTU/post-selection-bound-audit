"""Run one saved script on 133 through the executor's route (remote.py: same ssh options and key) and keep the record.

Usage: python -B remote133.py <script> <record name> [script args ...]
The record (records/<name>, never overwritten) holds: PC clock before and after, the script path, its SHA-256 and
arguments, the raw stdout and stderr of the remote run, and the ssh exit code. The script goes on stdin to
'bash --noprofile --norc -s -- <args>' with CRLF turned into LF, as remote.py does.
"""
import datetime
import hashlib
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORDS = HERE.parent / 'records'
script = Path(sys.argv[1]).resolve()
record = RECORDS / sys.argv[2]
args = sys.argv[3:]
timeout = 4000 if (args and args[0] in ('solo', 'both')) else 900
raw = script.read_bytes()
body = raw.replace(b'\r\n', b'\n')
remote = 'bash --noprofile --norc -s' + (' -- ' + shlex.join(args) if args else '')
cmd = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
       '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133', remote]


def now():
    return datetime.datetime.now().astimezone().isoformat()


with record.open('xb') as f:
    f.write(f'PC_START {now()}\nSCRIPT {script}\nSCRIPT_SHA256 {hashlib.sha256(raw).hexdigest()}\n'
            f'ARGS {args}\nSSH {cmd}\n--- remote output ---\n'.encode('utf-8'))
    f.flush()
    try:
        r = subprocess.run(cmd, input=body, stdout=f, stderr=subprocess.STDOUT, timeout=timeout)
        code = r.returncode
    except subprocess.TimeoutExpired:
        code = f'timeout after {timeout} s'
    f.write(f'\n--- end ---\nPC_END {now()}\nSSH_EXIT {code}\n'.encode('utf-8'))
print('record', record, 'ssh exit', code)
raise SystemExit(0 if code == 0 else 1)
