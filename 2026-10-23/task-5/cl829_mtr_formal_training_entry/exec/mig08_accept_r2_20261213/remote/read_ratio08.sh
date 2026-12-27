nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
date -Is
/usr/bin/python3 -I -S -B - <<'PY'
# CL1102 section 3: seconds per batch of seed 08 over seed 06, same batches, per training file, and the first 200 batches of epoch 2.  Read-only.
import glob, json
B = '/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s%s/runs/*/timing_rank0.jsonl'
S = [0, 246, 829, 1410, 1939, 2475, 3125, 3720, 4245, 4799, 5349, 5894, 6441, 6972, 7525, 8209, 8701, 9366, 9956, 10537, 11029]
N = 11029
def ends(tag, limit):
    p, = glob.glob(B % tag)
    out = []
    for x in open(p):
        if x.endswith('\n'):
            r = json.loads(x)
            out.append((r['epoch'], r['end_s']))
        if len(out) >= limit:
            break
    return out
b = ends('20261008-a0001', 10 ** 9)
a = ends('20261006-a0002', max(len(b), N + 200))
def pace(r, i, j):  # mean seconds of batches i+1 .. j-1, so a start-up or an epoch change before batch i is left out
    return (r[j - 1][1] - r[i][1]) / (j - 1 - i)
print('08 batches done', len(b), 'epoch', b[-1][0], '06 rows read', len(a), 'epoch of row 11029', a[N][0])
for e in range((len(b) - 1) // N + 1):
    for k in range(20):
        i, j = e * N + S[k], e * N + S[k + 1]
        if len(b) >= j and len(a) >= j:
            x, y = pace(b, i, j), pace(a, i, j)
            print('epoch %d file %2d batches %5d-%5d: 08 %.3f 06 %.3f ratio %.2f%s' % (e + 1, k + 1, i, j, x, y, x / y, '  >= 1.8' if x / y >= 1.8 else ''))
if len(b) >= N + 200:
    x, y = pace(b, N, N + 200), pace(a, N, N + 200)
    print('epoch 2 first 200 batches: 08 %.3f 06 %.3f ratio %.2f  above 1.3: %s' % (x, y, x / y, x / y > 1.3))
    print('epoch 1 seconds, first to last batch end: 08 %.0f 06 %.0f' % (b[N - 1][1] - b[0][1], a[N - 1][1] - a[0][1]))
else:
    print('epoch 2 first 200 batches: not there yet,', N + 200 - len(b), 'batches to go')
PY
date -Is
