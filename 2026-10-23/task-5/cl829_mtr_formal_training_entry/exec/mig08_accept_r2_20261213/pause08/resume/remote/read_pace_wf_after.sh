nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only (CL1107, CL1111 section 3 item 4): seconds per batch of Wayformer WOMD seed 08 before and after MTR seed 08 ended.  Windows relative to that end.
/usr/bin/python3 -I -S -B - <<'PY'
import datetime, glob, json, sys, time
t = json.load(open('/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001/terminal.json'))
end, now = datetime.datetime.fromisoformat(t['time']).timestamp(), time.time()
print('MTR 08 ended %s rc %s; %.1f minutes ago' % (datetime.datetime.fromtimestamp(end).strftime('%F %T'), t['rc'], (now - end) / 60))
if now - end < 20 * 60:
    sys.exit('TOO_EARLY: needs 15 minutes after the end and 5 minutes of batches')
p, = glob.glob('/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/*/timing_rank0.jsonl')
with open(p, 'rb') as f:
    f.seek(0, 2)
    f.seek(max(0, f.tell() - 6000000))
    lines = f.read().split(b'\n')[1:-1]
shift = now - time.perf_counter()
rows = [json.loads(x) for x in lines]
for r in rows:
    r['t'] = r['end_s'] + shift
print('log covers from %s' % datetime.datetime.fromtimestamp(rows[0]['t']).strftime('%F %T'))
for name, lo, hi in (('60-30 min before the end', end - 3600, end - 1800), ('30-0 min before the end', end - 1800, end), ('0-15 min after', end, end + 900), ('from 15 min after', end + 900, now)):
    e = [r['t'] for r in rows if lo <= r['t'] < hi]
    print('WF %s: batches %d, seconds per batch %s' % (name, len(e), '%.2f' % ((e[-1] - e[0]) / (len(e) - 1)) if len(e) > 2 else 'none'))
print('last: epoch %s batch %s' % (rows[-1]['epoch'], rows[-1]['batch_idx']))
PY
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
date -Is
echo READ_DONE
