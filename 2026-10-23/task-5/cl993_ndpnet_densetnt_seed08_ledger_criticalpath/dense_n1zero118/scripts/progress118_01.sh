nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read-only: draws done in the running shards, free space, who builds
J=/home/thsxw/dense_n1zero118_20261213
echo "NOW $(date -Is)"; echo "FREE $(df -B1 --output=avail / | tail -1)"; ls "$J/done"
/home/thsxw/cl820/cl823/venv/bin/python -B - "$J" <<'P'
import datetime, json, sys
from pathlib import Path
J = Path(sys.argv[1]); w = {}
for x in open('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/windows.jsonl'):
    r = json.loads(x); w[r['window_id']] = r
for d in sorted(J.glob('runs/2026100*')):
    t = [json.loads(x) for x in (d / 'timing.jsonl').read_text().splitlines() if x.strip()]
    ids = [x['window_id'] for x in t if 'window_id' in x]
    print('RUN', d.name, 'lines', len(t), 'windows', len(set(ids)), 'first_keys', sorted(t[0])[:8] if t else None, 'rows', sum(x.get('rows', x.get('actions', 0)) or 0 for x in t))
P
tail -2 "$J/job.log" | cut -c1-200
