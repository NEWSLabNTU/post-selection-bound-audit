nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
date -Is
/usr/bin/python3 -I -S -B - <<'PY'
# seed 08 production speed against seed 06, from the timing files the runs write (read only)
import glob, json, time
R = '/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s%s/runs/*/timing_rank0.jsonl'
def rows(tag):
    p, = glob.glob(R % tag)
    return [json.loads(x) for x in open(p) if x.endswith('\n')]
a, b = rows('20261006-a0002'), rows('20261008-a0001')
last = max(r['epoch'] for r in a)
n = {e: sum(r['epoch'] == e for r in a) for e in (1, 2, last)}
print('06 epochs', last, 'batches per epoch', n, 'rows', len(a))
ends = {}
for r in a:
    ends[r['epoch']] = r['end_s']
print('06 epoch seconds e2..e6', [round(ends[e] - ends[e - 1]) for e in range(2, 7)], 'mean e2..last', round((ends[last] - ends[1]) / (last - 1)))
k = [r for r in b if r['epoch'] == 1]
print('08 rows', len(b), 'last', b[-1])
for skip in (1, 20, 100):
    if len(k) > skip + 20:
        s = (k[-1]['end_s'] - k[skip]['end_s']) / (len(k) - 1 - skip)
        m = [r for r in a if r['epoch'] == 1 and skip <= r['batch_idx'] <= k[-1]['batch_idx']]
        s6 = (m[-1]['end_s'] - m[0]['end_s']) / (len(m) - 1)
        whole6 = (ends[1] - m[0]['end_s']) / (n[1] - 1 - skip)
        print('from batch %d: 08 %.4f s/batch, 06 same batches %.4f, 06 whole epoch 1 %.4f' % (skip, s, s6, whole6))
        print('  linear epoch time 08: %.0f s; all %d epochs: %.1f h (training batches only)' % (s * n[1], last, s * n[1] * last / 3600))
print('uptime', open('/proc/uptime').read().split()[0], 'unix', time.time())
PY
date -Is
