nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only: seconds per batch of the Wayformer WOMD seed-08 training around the CL1103 rehearsal (20:16-20:23) and the digest reading (20:27-20:33).
date -Is
tail -n 1 /tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/*/timing_rank0.jsonl | cut -c1-250
tail -c 6000000 /tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/*/timing_rank0.jsonl > /dev/null && /usr/bin/python3 -I -S -B - <<'PY'
import datetime, glob, json, time
p, = glob.glob('/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/*/timing_rank0.jsonl')
with open(p, 'rb') as f:
    f.seek(0, 2)
    f.seek(max(0, f.tell() - 6000000))
    lines = f.read().split(b'\n')[1:-1]
shift = time.time() - time.perf_counter()
ends = [json.loads(x)['end_s'] + shift for x in lines]
for a, b in (('19:46', '19:56'), ('19:56', '20:06'), ('20:06', '20:16'), ('20:17', '20:23'), ('20:23', '20:27'), ('20:27', '20:33'), ('20:33', '20:59')):
    lo, hi = (datetime.datetime.fromisoformat('2026-12-13 ' + x).timestamp() for x in (a, b))
    e = [t for t in ends if lo <= t < hi]
    if len(e) > 2:
        print('WF %s-%s batches %d seconds per batch %.2f' % (a, b, len(e), (e[-1] - e[0]) / (len(e) - 1)))
PY
date -Is
echo READ_DONE
