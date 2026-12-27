nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
date -Is
/usr/bin/python3 -I -S -B - <<'PY'
# CL1102 section 3 after the resume: seconds per batch of seed 08 (attempt a0002, epoch 2 on) over seed 06, same batches of epoch 2.  Read-only.
import glob, json
B = '/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s%s/runs/*/timing_rank0.jsonl'
S = [0, 246, 829, 1410, 1939, 2475, 3125, 3720, 4245, 4799, 5349, 5894, 6441, 6972, 7525, 8209, 8701, 9366, 9956, 10537, 11029]
def ends(tag):  # epoch 2 only, by the epoch and batch written in the line itself
    p, = glob.glob(B % tag)
    out = []
    for x in open(p):
        if x.endswith('\n'):
            r = json.loads(x)
            if r['epoch'] == 2:
                out.append((r['batch_idx'], r['end_s']))
            elif r['epoch'] > 2:
                break
    assert [i for i, t in out] == list(range(len(out))), 'batch numbers of epoch 2 are not 0, 1, 2, ...'
    return [t for i, t in out]
b, a = ends('20261008-a0002'), ends('20261006-a0002')
def pace(r, i, j):  # mean seconds of batches i+1 .. j-1: the first batch after a start is left out
    return (r[j - 1] - r[i]) / (j - 1 - i)
print('epoch 2 batches: 08', len(b), '06', len(a))
for k in range(20):
    i, j = S[k], S[k + 1]
    if min(len(a), len(b)) >= j:
        x, y = pace(b, i, j), pace(a, i, j)
        print('epoch 2 file %2d batches %5d-%5d: 08 %.3f 06 %.3f ratio %.2f%s' % (k + 1, i, j, x, y, x / y, '  >= 1.8' if x / y >= 1.8 else ''))
if len(b) >= 200:
    x, y = pace(b, 0, 200), pace(a, 0, 200)
    print('epoch 2 first 200 batches: 08 %.3f 06 %.3f ratio %.2f  above 1.3: %s' % (x, y, x / y, x / y > 1.3))
else:
    print('epoch 2 first 200 batches: not there yet,', 200 - len(b), 'batches to go')
PY
date -Is
echo READ_DONE
