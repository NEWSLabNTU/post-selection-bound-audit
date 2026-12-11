nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader
# CL268 stage-2 trigger, section 0: read-only poll. Leaves nothing on 241.
# Seed-20261008 end (same items as the CL250 supplement-04 poll) + CL250 seed-3 ledger DONE / STOP by exact path
# (no listing of any directory under /mnt/evo/thsxw/womd_eval/).
python3 -B - <<'PY'
import datetime, json, os, re, shutil, subprocess
from pathlib import Path

R = Path('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2')
L = R/'runtime/womd-s20261008-v2'
B = '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/'


def cmdline(pid):
    try:
        return (Path('/proc')/str(pid)/'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace')
    except OSError:
        return ''


out = dict(remote_time=datetime.datetime.now().astimezone().isoformat(), evo_free_bytes=shutil.disk_usage('/mnt/evo').free)
out['pid_exists'] = subprocess.run(['ps', '-p', '588710', '-o', 'pid='], capture_output=True, text=True).stdout.strip() == '588710'
entry = cmdline(588710)
out['entry_alive'] = 'train_entry.py' in entry and 'womd-s20261008-v2' in entry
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
out['cl250_done_ledger_20261008'] = os.path.isfile(B + 'DONE_ledger_20261008')
out['cl250_stop_phase_b_s3'] = os.path.exists(B + 'STOP_phase_b_s3')
print('CL268S2_POLL ' + json.dumps(out, sort_keys=True))
PY
echo "=== end"
