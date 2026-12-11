"""Read-only progress of NDPNet WOMD training on 118 (seeds 20261006 and 20261007), at the user's request (12-07 09:14).

Usage: python -B progress118_ndp.py <record name>

On 118: nvidia-smi first (list, per-card query, compute apps), then reads only: the NDPNet run folder
/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07 (listing with sizes and mtimes; supervisor.log tail;
per seed gpu_memory.jsonl and the tail of <seed>.log, as status_once_20261204.sh read them), and
/proc/<pid>/{cmdline,stat} of this account's train_seed.py processes. Writes nothing on 118, sends no signal.
The record keeps PC clocks, script digest, command and raw output; numbers are derived by eta118_ndp.py.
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

BODY = r'''nvidia-smi -L
nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader
python3 -B - <<'PY'
import datetime, json, os, re, subprocess
from pathlib import Path
N = Path('/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07')
def mt(p):
    return datetime.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat()
def listing(d):
    rows = []
    for p in sorted(d.iterdir(), key=lambda q: q.stat().st_mtime):
        rows.append([p.name, 'dir' if p.is_dir() else p.stat().st_size, mt(p)])
    return rows[-80:]
out = {'server_time': datetime.datetime.now().astimezone().isoformat(),
       'btime': [l for l in Path('/proc/stat').read_text().splitlines() if l.startswith('btime')][0],
       'clk_tck': os.sysconf('SC_CLK_TCK'), 'root_listing': listing(N)}
s = N / 'supervisor.log'
out['supervisor_tail'] = s.read_text(errors='replace')[-4000:] if s.exists() else 'ABSENT'
for seed in ('20261006', '20261007'):
    rec = {}
    d = N / seed
    rec['listing'] = listing(d) if d.is_dir() else 'ABSENT'
    g = d / 'gpu_memory.jsonl'
    if g.exists():
        rec['gpu_memory_mtime'] = mt(g)
        rec['gpu_memory'] = [json.loads(x) for x in g.read_text().splitlines() if x.strip()]
    lg = N / (seed + '.log')
    if lg.exists():
        with lg.open('rb') as f:
            f.seek(max(0, lg.stat().st_size - 131072))
            tail = f.read().decode('utf-8', 'replace')
        rec['log'] = {'mtime': mt(lg), 'bytes': lg.stat().st_size,
                      'last_update': re.findall(r'ADAMW_UPDATED ([^\r\n]+)', tail)[-1:], 'tail': tail[-2500:]}
    out[seed] = rec
procs = []
for pid in os.listdir('/proc'):
    if not pid.isdigit():
        continue
    try:
        if os.stat('/proc/' + pid).st_uid != os.getuid():
            continue
        cmd = Path('/proc/' + pid + '/cmdline').read_bytes().split(b'\0')
        if not any(b'train_seed.py' in c for c in cmd):
            continue
        st = Path('/proc/' + pid + '/stat').read_text()
        f = st[st.rindex(')') + 2:].split()
        procs.append({'pid': int(pid), 'ppid': int(f[1]), 'start_ticks': int(f[19]), 'utime': int(f[11]),
                      'stime': int(f[12]), 'argv': [c.decode('utf-8', 'replace') for c in cmd if c]})
    except (FileNotFoundError, ProcessLookupError, PermissionError):
        continue
out['processes'] = procs
print('PROGRESS ' + json.dumps(out))
PY
'''


def now():
    return datetime.datetime.now().astimezone()


name = sys.argv[1]
record = (HERE.parent / 'records' / name).open('x', encoding='utf-8', buffering=1)


def log(*parts):
    line = ' '.join(str(p) for p in parts)
    print(line, file=record)
    print(line, flush=True)


log('PC_START', now().isoformat(), 'script_sha256', hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
cmd = ssh('118', ['bash', '--noprofile', '--norc', '-s'])
log('COMMAND', json.dumps(cmd))
r = subprocess.run(cmd, input=BODY.encode(), capture_output=True, timeout=120)
log('STDOUT', r.stdout.decode('utf-8', 'replace'))
log('STDERR', r.stderr.decode('utf-8', 'replace'))
log('SSH_EXIT', r.returncode, 'PC_END', now().isoformat())
