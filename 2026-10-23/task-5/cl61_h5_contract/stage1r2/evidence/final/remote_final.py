"""CL65 r2 final read-only retrieval (stdin to python -B -I -S -). Writes no server file.
Copies back the control-dir files and the product's small files (base64), lists every file the run left
(product / control / code dirs) with sizes, records loginctl at the end and the ledger reservation (RPC status)."""
import base64
import hashlib
import json
import os
import subprocess
import sys
import time

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
C = P + '/runtime/task_CL65_h5_batch0006_r2'
O = P + '/data/h5/train-s02-batch-0006-autobot-full-r2'
RET = P + '/data/h5/train-s02-batch-0006-autobot-full'
K = P + '/code/task_CL65_h5_batch0006_r2'
SMALL = 64 * 1024 * 1024


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, default=str) + '\n')
    sys.stdout.flush()


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


emit('nvidia_smi', stdout=subprocess.run(['nvidia-smi'], capture_output=True, text=True).stdout)
user = subprocess.run(['id', '-un'], capture_output=True, text=True).stdout.strip()
show = subprocess.run(['loginctl', 'show-user', user], capture_output=True, text=True).stdout.splitlines()
emit('loginctl_at_end', fields=[l for l in show if not l.startswith('Sessions=')],
     session_count=len(next((l for l in show if l.startswith('Sessions=')), 'Sessions=').split('=', 1)[1].split()),
     user_manager=subprocess.run(['systemctl', '--user', 'is-system-running'], capture_output=True, text=True).stdout.strip())
for root, label in ((O, 'product'), (C, 'control'), (K, 'code'), (RET, 'retained')):
    rows = []
    if os.path.isdir(root):
        for base, dirs, files in os.walk(root):
            for name in sorted(dirs) + sorted(files):
                full = os.path.join(base, name)
                s = os.lstat(full)
                is_file = os.path.isfile(full) and not os.path.islink(full)
                rows.append({'rel': os.path.relpath(full, root), 'type': 'file' if is_file else 'dir' if os.path.isdir(full) else 'other',
                             'size': s.st_size, 'allocated': s.st_blocks * 512, 'mode': oct(s.st_mode), 'mtime_ns': s.st_mtime_ns,
                             'sha256': sha(full) if is_file and s.st_size <= SMALL and label != 'retained' else None})
        root_alloc = os.lstat(root).st_blocks * 512
    else:
        root_alloc = None
    emit('listing', label=label, root=root, exists=os.path.isdir(root), root_allocated=root_alloc, entries=rows,
         files=sum(r['type'] == 'file' for r in rows), logical=sum(r['size'] for r in rows if r['type'] == 'file'),
         allocated=(root_alloc or 0) + sum(r['allocated'] for r in rows))
fetch = [(C, n) for n in sorted(os.listdir(C))] if os.path.isdir(C) else []
fetch += [(O, n) for n in ('supervisor_receipt.json', 'supervisor_receipt_verify.json', 'gate_report.json', 'verification.json',
                           'writer_identity.json', 'native.log', 'checker_plan.json', 'checker.stderr', 'checker.stdout.json',
                           'identities.json', 'full_sample.json')]
for root, name in fetch:
    path = os.path.join(root, name)
    if os.path.isfile(path) and os.path.getsize(path) <= SMALL:
        data = open(path, 'rb').read()
        emit('file', root=root, name=name, bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
             b64=base64.b64encode(data).decode())
prov = O + '/provenance.jsonl'
if os.path.isfile(prov):
    with open(prov, 'rb') as handle:
        head = [handle.readline().decode('utf-8', 'replace') for _ in range(3)]
    emit('provenance_head', bytes=os.path.getsize(prov), sha256=sha(prov), head=head)
sys.path.insert(0, P + '/code/task_D_batch6_recovery_v0_5/E')
from ledger_client import LedgerClient
cfg = json.load(open(P + '/configs/task_C_cross_stage_ledger_v1_0/production.json'))
status = LedgerClient(cfg['endpoint']).status()
emit('ledger', ours=[r for r in status['reservations'] if r['task_id'] in ('cl62-train-s02-batch-0006-autobot-full', 'cl65-train-s02-batch-0006-autobot-full-r2')],
     non_terminal=[r for r in status['reservations'] if r['state'] not in ('COMMITTED', 'CLOSED_RESIDUAL')],
     stages=status['stages'], inflight=status['inflight_unwritten_bytes'], free=status['current_free_bytes'])
emit('done')
