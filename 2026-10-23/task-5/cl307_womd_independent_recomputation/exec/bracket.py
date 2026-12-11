"""CL307: run one logged ssh_log call and bracket it with local microsecond timestamps (appends to records/clock.jsonl)."""
import datetime, json, subprocess, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
SSH = r'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log.py'
def now(): return datetime.datetime.now().astimezone().isoformat(timespec='microseconds')
script = sys.argv[1]; tag = sys.argv[2]
t0 = now()
p = subprocess.run([sys.executable, SSH, '10.4.42.241', '--script', script] + sys.argv[3:], capture_output=True)
t1 = now()
out = p.stdout.decode('utf-8', 'replace')
sys.stdout.buffer.write(out.encode('utf-8', 'replace')); sys.stdout.flush(); sys.stderr.buffer.write(p.stderr[-3000:])
with open(HERE / 'records' / 'clock.jsonl', 'a', encoding='utf-8') as f:
    f.write(json.dumps({'tag': tag, 'local_before': t0, 'local_after': t1, 'ssh_log_tail': out.strip().splitlines()[-1] if out.strip() else ''}) + '\n')
print('[bracket] %s .. %s' % (t0, t1))
