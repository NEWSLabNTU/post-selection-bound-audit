nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 25s python3 -I -B -S - <<'PY'
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path

root = Path('/home/thsxw/cl417_exposure/cl799_train_20261130_01')
worker = root / 'ledger_worker.sh'
runner = root / 'ledger_pair_241.py'
runner_sha = 'cddcc67348db8c8f041a53b546d20fc0b8ad59e5a30e17caee0863f554414efe'
if root.resolve(strict=True) != root or root.stat().st_uid != os.getuid() or runner.resolve(strict=True) != runner:
    raise ValueError('not the reserved ledger root')
if hashlib.sha256(runner.read_bytes()).hexdigest() != runner_sha:
    raise ValueError('deployed ledger runner digest differs')
pid = int((root / 'ledger_worker.pid').read_text())
lines = (root / 'ledger_pair.stdout.txt').read_text().splitlines()
proc = Path('/proc') / str(pid)
alive = False
if proc.is_dir() and proc.stat().st_uid == os.getuid():
    try:
        cmd = (proc / 'cmdline').read_bytes().split(b'\0')
    except FileNotFoundError:
        pass
    else:
        alive = str(worker).encode() in cmd and f'pid={pid}' in lines[0] and ('boot=' +
                Path('/proc/sys/kernel/random/boot_id').read_text().strip()) in lines[0]
proof = None
passed = root / 'ledgers.pass.json'
if passed.is_file():
    raw = passed.read_bytes()
    proof = dict(receipt_sha256=hashlib.sha256(raw).hexdigest(), **json.loads(raw))
counts = {}
for arm in ('X', 'Y'):
    name = root / f'M_{arm}/ledger/LEDGER.jsonl'
    rows = [json.loads(line) for line in name.read_bytes().splitlines(keepends=True) if line.endswith(b'\n')] if name.is_file() else []
    counts[arm] = dict(windows=len(rows), actions=sum(r['n_actions'] for r in rows))
exits = [line for line in lines if line.startswith('EXIT ')]
print('CL799_LEDGER_STATUS', json.dumps({'at': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
      'root': str(root), 'pid': pid, 'alive_and_bound': alive, 'partial_counts': counts, 'ledgers': proof,
      'exits': exits}, sort_keys=True), flush=True)
for line in lines[-5:]:
    print(line, flush=True)
if not alive and (proof is None or proof['status'] != 'P4_P5_PASS' or len(exits) != 1 or not exits[0].startswith('EXIT 0 ')):
    print('LEDGER_PAIR_STDERR')
    print((root / 'ledger_pair.stderr.txt').read_text(errors='replace')[-6000:])
    for tag in ('M_X/ledger.stderr.txt','M_Y/ledger.stderr.txt','M_X/checks.stderr.txt','M_Y/checks.stderr.txt'):
        path = root / tag
        if path.is_file():
            print(tag)
            print(path.read_text(errors='replace')[-3000:])
    raise SystemExit(2)
PY
