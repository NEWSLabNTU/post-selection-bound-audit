nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read-only: results of the CL1076 CPU checks P T U K D
K=/home/thsxw/dense_s0pre118_20261213/checks
echo "NOW $(date -Is)"; ls "$K"; cat "$K/steps.txt"
grep -v WINDOW_DONE "$K/../checks.log" | cut -c1-1500
grep WINDOW_DONE "$K/../checks.log" | cut -c1-300
/home/thsxw/cl820/cl823/venv/bin/python -B - "$K" <<'P'
import hashlib, json, sys
from pathlib import Path
K = Path(sys.argv[1])
for n in ('ptu.json', 'k.json', 'd.json'):
    p = K / n
    if not p.exists():
        print('FILE', n, 'absent'); continue
    d = json.loads(p.read_text()); print('FILE', n, hashlib.sha256(p.read_bytes()).hexdigest(), 'result', d.get('result'), 'keys', sorted(d))
P
