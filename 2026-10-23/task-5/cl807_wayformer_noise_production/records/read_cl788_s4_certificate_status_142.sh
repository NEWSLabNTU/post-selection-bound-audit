#!/usr/bin/env bash
set -eu
exec /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re

seed = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006')
root = seed / 'certificate_r7_a02'
old = seed / 'certificate_r7_a01'
stamp = datetime.now().astimezone().isoformat(timespec='seconds')


def emit(tag, **value):
    print(tag, json.dumps(value, sort_keys=True), flush=True)


def read(path):
    data = path.read_bytes()
    return json.loads(data), sha256(data).hexdigest()


def ids(where):
    return {item.stem for item in where.glob('*.json') if re.fullmatch('[a-f0-9]{64}', item.stem)}


launch, launch_sha = read(root/'launch.json')
cmd = launch['command']
args = ['work','20261006','a02','e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4',
        '--workers','8','--previous','a01']
if cmd[3:] != args or launch['seed'] != 20261006:
    raise ValueError('resume process does not match the approved seed, attempt, digest and prior')
try:
    active = (Path('/proc')/str(launch['pid'])/'cmdline').read_bytes().split(b'\0')[:len(cmd)] == [s.encode() for s in cmd]
except FileNotFoundError:
    active = False
before, now = ids(old/'ledger'), ids(root/'ledger')
if len(before) != 818:
    raise ValueError('previous 818 windows count changed')
terminal, terminal_sha = (read(root/'terminal.json') if (root/'terminal.json').is_file() else (None,None))
emit('CL788_S4_STATUS', time=stamp, active=active, pid=launch['pid'], launch_sha256=launch_sha,
     terminal=terminal, terminal_sha256=terminal_sha, committed=len(now), planned=2915,
     reused=len(now&before), new=len(now-before))
if terminal is None:
    raise SystemExit(0)
if terminal['status'] != 'completed':
    log = root/'runner.stderr.txt'
    raw = log.read_bytes()
    emit('CL788_S4_STOP_STDERR', sha256=sha256(raw).hexdigest(), bytes=len(raw),
         tail=raw.decode('utf-8','replace').splitlines()[-28:])
    raise SystemExit(0)
paths = ('PRIOR.json','SERIAL_AUDIT.json','CERTIFICATE_RESULT.json','ledger/COMPLETE.json',
         'compare/RECEIPT.json','access_check.json')
docs = {}
for path in paths:
    doc, digest = read(root/path)
    docs[path] = doc
    if path == 'PRIOR.json':
        emit('CL788_S4_PRIOR', sha256=digest, windows=len(doc['windows']), previous_path=doc['path'])
    else:
        emit('CL788_S4_RESULT', relative_path=path, sha256=digest, data=doc)
audit = docs['SERIAL_AUDIT.json']
done = docs['ledger/COMPLETE.json']
verified = (len(now)==2915 and before<=now and len(docs['PRIOR.json']['windows'])==818 and
            (done['windows'],done['actions'])==(2915,2563170) and
            audit['all_identical'] and len(audit['windows'])==4 and
            docs['compare/RECEIPT.json']['status']=='ready' and docs['access_check.json']['status']=='settled')
if not verified:
    raise ValueError('completed attempt does not have complete coverage and the registered end receipts')
emit('CL788_S4_CERT_COMPLETE', time=stamp, windows=2915, actions=2563170, reused_windows=818,
     new_windows=2097, audit_windows=4, status='completed')
CL788_PY
