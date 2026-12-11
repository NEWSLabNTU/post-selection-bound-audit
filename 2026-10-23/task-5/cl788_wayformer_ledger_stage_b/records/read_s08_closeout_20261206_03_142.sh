#!/usr/bin/env bash
# CL462 successor, 2026-12-06 evening: read-only check of the 08 certificate closeout files named by the owner,
# and whether the registered MIG instance is free. Writes nothing on 142.
# Run with --timeout 300: hashes INDEX.json and DIFFERENCES.jsonl once (tens of MB at most); 300 s is a wide margin.
set -u
echo "=== date"; date -Iseconds
echo "=== nvidia-smi (full table, read-only)"; nvidia-smi
echo "=== gpu compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
echo "=== thsxw processes naming 20261008 or cl788"; ps -u thsxw -o pid,ppid,stat,etimes,args | grep -E '20261008|cl788' | grep -v -F 'grep' | cut -c1-260
/usr/bin/python3 -I -S -B - <<'PY'
from hashlib import sha256
import json, os
from pathlib import Path

def sha(p):
    h = sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def small(p, limit=20000):
    if not p.is_file():
        return dict(path=str(p), present=False)
    raw = p.read_bytes()
    row = dict(path=str(p), present=True, sha256=sha256(raw).hexdigest(), bytes=len(raw),
               mtime=os.stat(p).st_mtime)
    if len(raw) <= limit:
        try:
            row['content'] = json.loads(raw)
        except ValueError:
            row['text'] = raw.decode(errors='replace')
    else:
        row['note'] = 'larger than limit, content not printed'
    return row

def big(p):
    if not p.is_file():
        return dict(path=str(p), present=False)
    st = p.stat()
    lines = 0
    with open(p, 'rb') as f:
        for _ in f:
            lines += 1
    return dict(path=str(p), present=True, sha256=sha(p), bytes=st.st_size, lines=lines, mtime=st.st_mtime)

def alive(path):
    if not path.is_file():
        return dict(path=str(path), present=False)
    rec = json.loads(path.read_bytes())
    try:
        cmd = [v.decode() for v in (Path('/proc') / str(rec['pid']) / 'cmdline').read_bytes().split(b'\0') if v]
        live = cmd[:len(rec['command'])] == rec['command']
    except FileNotFoundError:
        live = False
    return dict(path=str(path), present=True, pid=rec.get('pid'), alive=live)

def tail(p, n=3000):
    if not p.is_file():
        return None
    with open(p, 'rb') as f:
        f.seek(max(0, p.stat().st_size - n))
        return f.read().decode(errors='replace')

R = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
C = R / 'continuation_20261206_01'
A = R / 'seed_20261008/certificate_r7_a01'
names = os.listdir(A / 'ledger')
js = {n[:-5] for n in names if len(n) == 69 and n.endswith('.json')}
nz = {n[:-4] for n in names if len(n) == 68 and n.endswith('.npz')}
index = A / 'ledger/INDEX.json'
idx = None
if index.is_file():
    doc = json.loads(index.read_bytes())
    idx = dict(path=str(index), sha256=sha(index), bytes=index.stat().st_size,
               top_keys=sorted(doc) if isinstance(doc, dict) else None,
               windows=len(doc.get('windows', [])) if isinstance(doc, dict) else None)
out = dict(
    certificate_terminal=small(A / 'terminal.json'),
    continuation_terminal=small(C / 'S08_CERTIFICATE_CONTINUATION.terminal.json'),
    ledger_index=idx or dict(path=str(index), present=False),
    ledger_complete=small(A / 'ledger/COMPLETE.json'),
    ledger_header=small(A / 'ledger/HEADER.json'),
    ledger_pairs=dict(pairs=len(js & nz), json=len(js), npz=len(nz), expected=2915),
    certificate_result=small(A / 'CERTIFICATE_RESULT.json'),
    serial_audit=small(A / 'SERIAL_AUDIT.json'),
    audit_gpu=small(A / 'audit.gpu.json'),
    parallel_gpu=small(A / 'parallel.gpu.json'),
    compare_receipt=small(A / 'compare/RECEIPT.json'),
    differences=big(A / 'compare/DIFFERENCES.jsonl'),
    access_check=small(A / 'access_check.json'),
    delivery=small(R / 'seed_20261008/DELIVERY.json'),
    attempt_top=sorted(os.listdir(A)),
    seed_top=sorted(os.listdir(R / 'seed_20261008')),
    continuation_top=sorted(os.listdir(C)),
    launches={s: dict(certificate=alive(R / f'seed_{s}/certificate_r7_a01/launch.json'),
                      serial=alive(R / f'seed_{s}/serial.launch.json')) for s in (20261006, 20261007, 20261008)},
    continuation_launch=alive(C / 'S08_CERTIFICATE_CONTINUATION.launch.json'),
    tails={str(p): tail(p) for p in (C / 'S08_CERTIFICATE_CONTINUATION.stderr.txt', C / 'S08_CERTIFICATE_CONTINUATION.stdout.txt',
                                    A / 'runner.stdout.txt', A / 'runner.stderr.txt')})
print('CL788_S08_CLOSEOUT', json.dumps(out, sort_keys=True), flush=True)
PY
echo "=== date end"; date -Iseconds
