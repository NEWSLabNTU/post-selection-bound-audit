"""Run one saved script on 118 through the pinned transport of cl820_labdrive_loader and keep the record.

Usage: python -B remote118.py <script> <record name in seed08_prep/records/> [timeout seconds, default 300]
The record (never overwritten) holds PC clocks, script path, SHA-256, the ssh command, raw stdout and stderr, exit code.
The script goes on stdin to 'bash --noprofile --norc -s' with CRLF turned into LF.
"""
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
sys.path.insert(0, str(T5 / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402

script = Path(sys.argv[1]).resolve()
record = HERE.parent / 'records' / sys.argv[2]
timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 300
raw = script.read_bytes()
body = raw.replace(b'\r\n', b'\n')
cmd = ssh('118', ['bash', '--noprofile', '--norc', '-s'])
with record.open('x', encoding='utf-8') as f:
    f.write(f'PC_START {datetime.datetime.now().astimezone().isoformat()}\nSCRIPT {script}\n'
            f'SCRIPT_SHA256 {hashlib.sha256(raw).hexdigest()}\nSSH {json.dumps(cmd)}\n')
    f.flush()
    r = subprocess.run(cmd, input=body, capture_output=True, timeout=timeout)
    f.write('--- stdout ---\n' + r.stdout.decode('utf-8', 'replace') + '\n--- stderr ---\n'
            + r.stderr.decode('utf-8', 'replace') + f'\n--- end ---\nPC_END {datetime.datetime.now().astimezone().isoformat()}\n'
            f'SSH_EXIT {r.returncode}\n')
print('record', record, 'exit', r.returncode)
raise SystemExit(r.returncode)
