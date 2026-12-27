# read-only, seed 08 (CL1100 item 3): warm-up program of the other line present or not, config keys about time limits, page-cache share of cache_lzf (fincore, no data read), own timing log tail, memory
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
echo "WARM_PROCESSES"; ps -eo pid,lstart,etimes,args | grep -F warm_cache08 | grep -v grep | cut -c1-300
echo "FINCORE_TOOL $(command -v fincore)"
grep -E '^(MemTotal|MemFree|MemAvailable|Cached|Active\(file\)|Inactive\(file\)):' /proc/meminfo
awk '/^Pid|^PPid|^State/' /proc/778564/status; cat /proc/778564/io
cd /tmp3/thsxw_wf/womd_v1
echo "FINCORE res size file (bytes)"; find cache_lzf -type f -name '*.h5' -print0 | xargs -0 nice -n 10 fincore -b -n -r -o RES,SIZE,FILE
echo "OTHER_FILES"; find cache_lzf -type f ! -name '*.h5' | head -5
nice -n 10 /usr/bin/python3 -B -I -S - train/womd-s20261008-v1 configs/womd-s20261008-v1-application-corrected.json <<'PY'
import base64, json, sys, zlib
from pathlib import Path
print('CONFIG', json.dumps(json.loads(Path(sys.argv[2]).read_text()), sort_keys=True)[:12000])
f = next((Path(sys.argv[1]) / 'runs').glob('*/timing_rank0.jsonl'))
n = f.stat().st_size
with f.open('rb') as h:
    h.seek(max(0, n - 2600000))
    rows = h.read().split(b'\n')[1:-1]
print('LAST', rows[-1].decode(), 'mtime', f.stat().st_mtime)
print('BEGIN64'); print(base64.b64encode(zlib.compress(b'\n'.join(rows), 9)).decode()); print('END64')
PY
date -Is
