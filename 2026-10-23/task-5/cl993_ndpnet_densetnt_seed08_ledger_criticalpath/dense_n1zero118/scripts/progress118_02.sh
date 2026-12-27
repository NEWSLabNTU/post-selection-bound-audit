nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read-only: forwards done in the running shards and their rate since the shard started (12:20:26), free space
J=/home/thsxw/dense_n1zero118_20261213
echo "NOW $(date -Is)"; echo "FREE $(df -B1 --output=avail / | tail -1)"
/home/thsxw/cl820/cl823/venv/bin/python -B - "$J" <<'P'
import datetime, json, re, sys
from pathlib import Path
J = Path(sys.argv[1]); now = datetime.datetime.now().astimezone()
start = {m[2]: datetime.datetime.fromisoformat(m[1]) for m in re.finditer(r'^(\S+) SHARD_START (\S+) ', (J / 'job.log').read_text(), re.M)}
for d in sorted(p for p in J.glob('runs/2026100*') if p.is_dir()):
    t = [json.loads(x) for x in (d / 'timing.jsonl').read_text().splitlines() if x.strip()]
    n = sum(x.get('forwards') or 0 for x in t); tag = '_'.join(d.name.split('_')[:2]); s = (now - start[tag]).total_seconds()
    print('RATE', tag, 'forwards', n, 'seconds', round(s), 'per_s', round(n / s, 1), 'hours_for_2996460_draws', round(2996460 / (n / s) / 3600, 2))
P
