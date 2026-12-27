"""r2 (CL1017-09), supersedes transfer08.py: the 133 destination is under /var/tmp/thsxw_dense08_root_20261211.
Property 1 (seed 08): read the DenseTNT 20261008 weight and completion receipt on 118 (read-only), check them, relay to 133.

Usage:
  python -B transfer08.py check <record name>   ls -l of the two 118 files only (absent while training runs)
  python -B transfer08.py run <record name>     sha256sum + cat on 118, receipt checks, write to 133 if absent

Route as for 06 (dense06_terminal_sample/transfer.py): 118 through the pinned transport of cl820_labdrive_loader,
133 through the executor's key. On 118 only the two files are read; nothing is moved, renamed or locked.
On 133 the files go to checkpoints/densetnt/20261008/ (the entry's checkpoint path); an existing file is accepted
only if byte-identical. Local copies go to records/transfer08/ (never overwritten).
"""
import datetime
import hashlib
import json
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
sys.path.insert(0, str(T5 / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402
from receipt_check08 import check_receipt  # noqa: E402

BASE = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0'
FILES = {'last.pt': BASE + '/formal_20261008/last.pt',
         'formal_20261008.complete.json': BASE + '/formal_20261008.complete.json'}
DEST = '/var/tmp/thsxw_dense08_root_20261211/checkpoints/densetnt/20261008/'
SSH133 = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
          '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133']
mode, name = sys.argv[1], sys.argv[2]
record = (HERE.parent / 'records' / name).open('x', encoding='utf-8', buffering=1)


def log(*parts):
    line = ' '.join(str(p) for p in parts)
    print(line, file=record)
    print(line, flush=True)


def now():
    return datetime.datetime.now().astimezone().isoformat()


log('PC_START', now(), 'mode', mode, 'script_sha256', hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if mode == 'check':
    cmd = ssh('118', ['ls', '-l', '--time-style=full-iso'] + list(FILES.values()))
    log('COMMAND', json.dumps(cmd))
    r = subprocess.run(cmd, capture_output=True, timeout=60)
    log('STDOUT', r.stdout.decode('utf-8', 'replace'))
    log('STDERR', r.stderr.decode('utf-8', 'replace'))
    log('SSH_EXIT', r.returncode, 'PC_END', now())
    raise SystemExit(0)

assert mode == 'run'
local = HERE.parent / 'records/transfer08_root'
local.mkdir(exist_ok=True)
records = []
for fname, path in FILES.items():
    out = subprocess.run(ssh('118', ['sha256sum', path]), capture_output=True, timeout=60)
    log('118 sha256sum', path, 'exit', out.returncode, out.stdout.decode().strip(), out.stderr.decode().strip())
    assert out.returncode == 0
    digest = out.stdout.decode().split()[0]
    data = subprocess.run(ssh('118', ['cat', path]), capture_output=True, timeout=300)
    assert data.returncode == 0
    observed = hashlib.sha256(data.stdout).hexdigest()
    log('118 cat', path, 'bytes', len(data.stdout), 'sha256', observed, 'expected (118 sha256sum)', digest)
    assert observed == digest
    dest = local / fname
    if dest.exists():
        assert dest.read_bytes() == data.stdout, f'local copy differs: {dest}'
    else:
        with dest.open('xb') as f:
            f.write(data.stdout)
    records.append(dict(name=fname, source=path, bytes=len(data.stdout), sha256=digest, read_at=now()))
weight, receipt = records
checks = check_receipt((local / receipt['name']).read_bytes(), weight['bytes'], weight['sha256'])
for c in checks:
    log('CHECK', 'PASS' if c['ok'] else 'FAIL', c['name'], 'observed', json.dumps(c['observed']),
        'expected', json.dumps(c['expected']))
if not all(c['ok'] for c in checks):
    log('RESULT RECEIPT_FAIL: nothing sent to 133', now())
    raise SystemExit(1)
for rec in records:
    dest = DEST + rec['name']
    code = ('import pathlib,sys,hashlib; p=pathlib.Path(' + repr(dest) + '); d=sys.stdin.buffer.read(); '
            'assert hashlib.sha256(d).hexdigest()==' + repr(rec['sha256']) + '; p.parent.mkdir(exist_ok=True); '
            'assert not p.exists() or p.read_bytes()==d, "existing file differs"; '
            'p.write_bytes(d) if not p.exists() else None; '
            'print(p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest(),str(p))')
    r = subprocess.run(SSH133 + [shlex.join(['python3', '-B', '-c', code])],
                       input=(local / rec['name']).read_bytes(), capture_output=True, timeout=300)
    log('133 write', dest, 'exit', r.returncode, r.stdout.decode().strip(), r.stderr.decode().strip())
    assert r.returncode == 0
    size, sha, path = r.stdout.decode().split()
    assert int(size) == rec['bytes'] and sha == rec['sha256'] and path == dest
    rec['on_133'] = dict(path=dest, bytes=int(size), sha256=sha)
(local / 'source_transfer08.json').write_text(json.dumps(records, indent=2), encoding='utf-8')
log('TRANSFER_PASS', json.dumps(records), 'PC_END', now())
