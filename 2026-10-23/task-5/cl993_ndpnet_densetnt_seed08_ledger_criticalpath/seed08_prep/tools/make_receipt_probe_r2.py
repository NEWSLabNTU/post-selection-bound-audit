"""Build a read-only 118 probe that runs the waiter's own receipt, supervisor and GPU1 checks on the real DenseTNT 07
r2 of make_receipt_probe.py (58014ea1...): the only change is that nvidia-smi is the first command on 118, before the
PROBE_TIME line (standing rule: the first server command is nvidia-smi). The r1 probe receipt_probe118.sh was never run.

files (source taken from the waiter by AST, not retyped): check_receipt(), supervisor_alive() on
formal_supervisor.launch.json, gpu_index(GPU1) and gpu1_apps(). These are the checks the waiter makes right after
the deploy when the receipt is already there (rehearsal case c12).

Usage: python -B make_receipt_probe.py <waiter> <out probe script (new)>
The probe reads the receipt, the launch record and last.pt (hashed, about 6 MB) and runs nvidia-smi and ps.
It writes nothing on 118, starts nothing that lasts and signals nothing.
"""
import ast
import sys
from pathlib import Path

waiter, out = Path(sys.argv[1]), Path(sys.argv[2])
src = waiter.read_text(encoding='utf-8')
tree = ast.parse(src)
funcs = {n.name: ast.get_source_segment(src, n) for n in tree.body if isinstance(n, ast.FunctionDef)}
consts = {}
for n in tree.body:
    if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
        consts[n.targets[0].id] = ast.get_source_segment(src, n)
need_c = ['GPU1', 'R', 'D', 'RECEIPT', 'WEIGHT', 'SUPERVISOR', 'EXPECTED_RUN']
need_f = ['boot', 'start_ticks', 'sha', 'smi', 'gpu_index', 'gpu1_apps', 'supervisor_alive', 'check_receipt']
body = '\n'.join([
    'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader',
    'echo "PROBE_TIME $(date --iso-8601=seconds) boot $(cat /proc/sys/kernel/random/boot_id)"',
    'echo "=== compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader',
    'echo "=== ps supervisor 2493035 and worker 2011644"; ps -o pid,lstart,etime,args -p 2493035,2011644 | cut -c1-300',
    'D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007',
    'echo "=== receipt"; ls -l --time-style=full-iso "$D/formal_20261007.complete.json" "$D/formal_20261007/last.pt"; cat "$D/formal_20261007.complete.json"; echo',
    'echo "=== supervisor log tail"; tail -n 8 "$D/formal_supervisor.log"',
    "python3 -I -B - <<'PY'",
    'import datetime, hashlib, json, os, subprocess, time',
    'from pathlib import Path',
    *[consts[c] for c in need_c],
    *[funcs[f] for f in need_f],
    'rec, problems = check_receipt()',
    "print('CHECK_RECEIPT', json.dumps(dict(problems=problems, receipt=rec)))",
    'sup = json.loads(SUPERVISOR.read_text())',
    "print('SUPERVISOR', json.dumps(dict(launch=sup, alive=supervisor_alive(sup))))",
    "print('GPU1_INDEX', gpu_index(GPU1))",
    "print('GPU1_APPS', json.dumps(gpu1_apps()))",
    "print('PROBE_END', datetime.datetime.now().astimezone().isoformat())",
    'PY',
    ''])
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print('probe', out, 'constants', need_c, 'functions', need_f)
