nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only, CPU only, on 118: two readings from the files the 12-11 DenseTNT job left in dense_x118_20261211.
# (1) CROSS_PROCESS: the smoke run and the main run are two processes on GPU1; their rows for the two smoke windows are
#     compared bitwise (key, top_index, xy30, scores), per arm.
# (2) KINDS: 118 main arm against the 06 main-ledger rows of 133, 95 windows: rows over 1e-3 m by action kind, with the
#     row count of each kind, and the S0 rows on their own (gate R compares with S0).
# Writes nothing; SQLite files are opened mode=ro.
set -u
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
echo "NOW $(date -Is)"
nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import collections, sqlite3
from pathlib import Path
import numpy as np
J = Path('/home/thsxw/dense_x118_20261211')


def ro(p):
    return sqlite3.connect(f'file:{p}?mode=ro', uri=True)


smoke = (J / 'code/smoke_windows.txt').read_text().split()
Q = 'SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?'
for arm in ('main_0', 'N1_0', 'N2_0'):
    a, b = ro(J / 'smoke' / f'{arm}.sqlite'), ro(J / 'run' / f'{arm}.sqlite')
    n = same = 0; worst = 0.0
    for w in smoke:
        A, B = ({r[0]: r[1:] for r in db.execute(Q, (w,))} for db in (a, b))
        assert set(A) == set(B), (arm, w)
        for k in A:
            n += 1; same += A[k] == B[k]
            worst = max(worst, float(np.abs(np.frombuffer(A[k][1], '<f8') - np.frombuffer(B[k][1], '<f8')).max()))
    print('CROSS_PROCESS', arm, 'windows', len(smoke), 'rows', n, 'bitwise_equal', same, 'max_abs_m', worst)
    if arm == 'main_0':
        k = sorted(A)[0]; x = bytearray(A[k][1]); x[0] ^= 1
        print('CROSS_PROCESS_NEGATIVE', 'fails as required' if (A[k][0], bytes(x), A[k][2]) != B[k] else 'DID NOT FAIL')
wins = (J / 'code/first_hour_windows.txt').read_text().split()
ref, run = ro(J / 'ref/ledger06_fh95.sqlite'), ro(J / 'run/main_0.sqlite')
rows, over, flips, worst = collections.Counter(), collections.Counter(), collections.Counter(), collections.defaultdict(float)
over_windows = set(); s0 = []
for w in wins:
    led = {k: (t, xy) for k, t, xy in ref.execute('SELECT action, top_index, xy60 FROM predictions WHERE window_id=?', (w,))}
    for key, top, xy, _ in run.execute(Q, (w,)):
        rt, rxy = led[key]
        d = float(np.abs(np.frombuffer(xy, '<f8').reshape(6, 30, 2) - np.frombuffer(rxy, '<f8').reshape(6, 60, 2)[:, :30]).max())
        kind = key.split(':')[0]
        rows[kind] += 1; over[kind] += d > 1e-3; flips[kind] += top != rt; worst[kind] = max(worst[kind], d)
        if d > 1e-3:
            over_windows.add(w)
        if key == 'S0':
            s0.append(d)
for kind in sorted(rows):
    print('KIND', kind, 'rows', rows[kind], 'over_1e-3_m', over[kind], 'top_flips', flips[kind], 'max_abs_m', worst[kind])
total, n_over = sum(rows.values()), sum(over.values())
print('ALL rows', total, 'over_1e-3_m', n_over, 'share', n_over / total, 'windows_with_any', len(over_windows), 'of', len(wins))
print('S0 rows', len(s0), 'max_abs_m', max(s0), 'over_1e-3_m', sum(d > 1e-3 for d in s0))
PY
echo "PY_EXIT $?"
echo "END $(date -Is)"
