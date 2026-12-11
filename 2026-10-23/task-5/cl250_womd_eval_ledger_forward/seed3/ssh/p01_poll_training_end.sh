nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader
# CL250 supplement 04 section 0: read-only poll of the seed-20261008 training end. Leaves nothing on 241.
python3 -B - <<'PY'
import datetime, json, re, shutil, subprocess
from pathlib import Path

R = Path('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2')
L = R/'runtime/womd-s20261008-v2'


def cmdline(pid):
    try:
        return (Path('/proc')/str(pid)/'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace')
    except OSError:
        return ''


out = dict(remote_time=datetime.datetime.now().astimezone().isoformat(), evo_free_bytes=shutil.disk_usage('/mnt/evo').free)
out['pid_exists'] = subprocess.run(['ps', '-p', '588710', '-o', 'pid='], capture_output=True, text=True).stdout.strip() == '588710'
entry = cmdline(588710)
out['entry_alive'] = 'train_entry.py' in entry and 'womd-s20261008-v2' in entry
job = json.loads((R/'launch.json').read_text())['job_pid']
wrapper = cmdline(job)
out['job_pid'] = job
out['job_alive'] = 'job_formal_local.py' in wrapper and 'womd-s20261008-v2' in wrapper
terminal = R/'job/terminal.json'
out['terminal_exists'] = terminal.exists()
out['terminal_state'] = None
if terminal.exists():
    try:
        out['terminal_state'] = json.loads(terminal.read_text()).get('state')
    except ValueError:
        out['terminal_state'] = 'UNPARSEABLE'
names = sorted(p.name for p in (L/'checkpoints').iterdir() if re.match(r'epoch=\d{3}-', p.name))
out['latest_ckpt'] = names[-1] if names else ''
out['epoch100_ckpts'] = [n for n in names if re.match(r'epoch=100-.*\.ckpt$', n)]
with (L/'RUN_LINEAGE.jsonl').open() as stream:
    rows = [r for r in map(json.loads, stream) if r.get('kind') == 'checkpoint_complete']
out['checkpoint_complete'] = len(rows)
out['last_ckpt_epoch'] = rows[-1]['epoch'] if rows else -1
out['last_ckpt_path'] = rows[-1].get('checkpoint_path', '') if rows else ''
counts = {'oom': 'out of memory', 'traceback': 'Traceback', 'nan': r'\bnan\b', 'killed': r'\bkilled\b'}
console = dict.fromkeys(counts, 0)
with (R/'job/console.log').open(errors='replace') as stream:
    for line in stream:
        for key, pattern in counts.items():
            console[key] += len(re.findall(pattern, line, flags=re.IGNORECASE))
out['console'] = console
print('CL250_S3_POLL ' + json.dumps(out, sort_keys=True))
PY
echo "=== end"
