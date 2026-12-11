#!/usr/bin/env bash
set -eu
nvidia-smi --query-gpu=uuid,memory.used,memory.free --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
import json
from pathlib import Path
import re
from hashlib import sha256

attempt = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006/certificate_r7_a02')
launch = json.loads((attempt/'launch.json').read_bytes())
try:
    actual = (Path('/proc')/str(launch['pid'])/'cmdline').read_bytes().split(b'\0')[:len(launch['command'])]
except FileNotFoundError:
    actual = []
status = attempt/'terminal.json'
terminal = json.loads(status.read_bytes()) if status.is_file() else None
out = (attempt/'runner.stdout.txt').read_text()
err = (attempt/'runner.stderr.txt').read_text()
events = out.splitlines()
children = [int(match[1]) for line in events if (match:=re.match(r'R7_CHILD role=parallel pid=(\d+)',line))]
live_children = []
for pid in children:
    try:
        cmd = (Path('/proc')/str(pid)/'cmdline').read_bytes()
    except FileNotFoundError:
        continue
    if b'run_full_ledger02_r7.py' in cmd and b'worker' in cmd:
        live_children.append(pid)
ledger = attempt/'ledger'
receipts = [p for p in ledger.glob('*.json') if re.fullmatch('[a-f0-9]{64}',p.stem)]
plan_path = attempt/'PLAN.json'
prior_path = attempt/'PRIOR.json'
plan = json.loads(plan_path.read_bytes()) if plan_path.is_file() else None
prior = json.loads(prior_path.read_bytes()) if prior_path.is_file() else None
print('CL788_SHARED_STATUS',json.dumps(dict(
    time=datetime.now().astimezone().isoformat(timespec='seconds'),pid=launch['pid'],
    parent_matches=actual==[x.encode() for x in launch['command']],terminal=terminal,
    wrapper_sha256=launch['wrapper']['sha256'],parallel_children=children,
    live_parallel_children=live_children,prior_windows=len(prior['windows']) if prior else None,
    planned_worker_groups=len(plan['assignments']) if plan else None,committed_windows=len(receipts),
    stdout_tail=events[-5:],stderr_tail=err.splitlines()[-8:]),sort_keys=True),flush=True)
CL788_PY
