nvidia-smi --query-gpu=uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# CL1092 section 3: read-only readback of the first window of the finished 06 or 07 ledger, opened read-only and immutable.
# Built by tools/make_script.py from the 08 final readback; CPU only, no label, no file made or changed.
set -eu
case "$1" in 20261006|20261007) ;; *) exit 2;; esac
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
D=$W/ledger_densetnt_$1
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$W/runtime/dense06_np1264" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
cd "$W/entry"
echo "NOW $(date -Is) HOST $(hostname) SEED $1"
ls -la --time-style=full-iso "$D" | sed 's/^/BEFORE_LS /'
echo "BEFORE $(stat -c '%s %y %n' "$D/predictions.sqlite")"
nice -n 19 "$W/venv/bin/python" -B -c 'import datetime, json, sqlite3, sys, time
from pathlib import Path
import numpy as np
from shared_actions import actions

SEED = int(sys.argv[1])
W = Path('"'"'/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'"'"')
N = Path('"'"'/var/tmp/thsxw_dense08_root_20261211'"'"')
db = W / ('"'"'ledger_densetnt_%d'"'"' % SEED) / '"'"'predictions.sqlite'"'"'
row = json.loads((W / '"'"'native_v1/windows.jsonl'"'"').read_text().splitlines()[0])
expected = {k: (ids, o, i) for k, ids, o, i in actions(row, False)}
out = dict(script='"'"'readback0607_final_01.sh'"'"', seed=SEED, time=datetime.datetime.now().astimezone().isoformat(),
           numpy=np.__version__, numpy_file=np.__file__, window_id=row['"'"'window_id'"'"'], expected_actions=len(expected),
           window_actions_field=row['"'"'actions'"'"'])
c = sqlite3.connect(db.as_uri() + '"'"'?mode=ro&immutable=1'"'"', uri=True, timeout=30)
c.row_factory = sqlite3.Row
t = time.monotonic()
meta = {k: json.loads(v) for k, v in c.execute('"'"'select key,value from metadata'"'"').fetchall()}
rows = c.execute('"'"'select * from predictions where window_id=?'"'"', (row['"'"'window_id'"'"'],)).fetchall()
out['"'"'query_seconds'"'"'] = time.monotonic() - t
c.close()
out['"'"'metadata'"'"'] = meta
out['"'"'rows_found'"'"'] = len(rows)
checks = []


def check(name, observed, wanted):
    checks.append(dict(name=name, observed=observed, expected=wanted, ok=observed == wanted))


check('"'"'rows for the first window'"'"', len(rows), len(expected))
check('"'"'window actions field'"'"', row['"'"'actions'"'"'], len(expected))
bad = []
keys = set()
for x in rows:
    k = x['"'"'action'"'"']
    keys.add(k)
    problems = []
    if k not in expected:
        problems.append('"'"'action not in shared action code'"'"')
    else:
        ids, o, i = expected[k]
        if json.loads(x['"'"'consumed_ids'"'"']) != ids:
            problems.append('"'"'consumed ids'"'"')
        if x['"'"'outgoing'"'"'] != o or x['"'"'incoming'"'"'] != i:
            problems.append('"'"'outgoing/incoming'"'"')
    if x['"'"'model'"'"'] != '"'"'densetnt'"'"' or x['"'"'seed'"'"'] != SEED:
        problems.append('"'"'model/seed'"'"')
    if x['"'"'checkpoint_sha256'"'"'] != meta.get('"'"'checkpoint_sha256'"'"'):
        problems.append('"'"'row checkpoint digest differs from metadata'"'"')
    if x['"'"'window_id'"'"'] != row['"'"'window_id'"'"'] or x['"'"'sdc_id'"'"'] != row['"'"'sdc_id'"'"'] or x['"'"'anchor'"'"'] != 20:
        problems.append('"'"'window/sdc/anchor'"'"')
    if len(x['"'"'xy60'"'"']) != 6 * 60 * 2 * 8 or len(x['"'"'scores'"'"']) != 6 * 8:
        problems.append('"'"'blob length'"'"')
    else:
        xy = np.frombuffer(x['"'"'xy60'"'"'], dtype='"'"'<f8'"'"').reshape(6, 60, 2)
        sc = np.frombuffer(x['"'"'scores'"'"'], dtype='"'"'<f8'"'"')
        if not (np.isfinite(xy).all() and np.isfinite(sc).all()):
            problems.append('"'"'non-finite'"'"')
        if x['"'"'top_index'"'"'] != int(sc.argmax()):
            problems.append('"'"'top_index != argmax'"'"')
    if problems:
        bad.append(dict(action=k, problems=problems))
check('"'"'rows with a problem'"'"', len(bad), 0)
check('"'"'actions missing from the ledger'"'"', sorted(set(expected) - keys), [])
check('"'"'row checkpoint digests (distinct)'"'"', sorted({x['"'"'checkpoint_sha256'"'"'] for x in rows}), [meta.get('"'"'checkpoint_sha256'"'"')])
out['"'"'bad_rows_first_20'"'"'] = bad[:20]
out['"'"'checks'"'"'] = checks
out['"'"'example_rows'"'"'] = [dict(action=x['"'"'action'"'"'], top_index=x['"'"'top_index'"'"'],
                            scores=np.frombuffer(x['"'"'scores'"'"'], dtype='"'"'<f8'"'"').tolist()) for x in rows[:3]]
out['"'"'result'"'"'] = '"'"'PASS'"'"' if all(ch['"'"'ok'"'"'] for ch in checks) else '"'"'FAIL'"'"'
print(json.dumps(out))
' "$1"
echo "AFTER $(stat -c '%s %y %n' "$D/predictions.sqlite")"
ls -la --time-style=full-iso "$D" | sed 's/^/AFTER_LS /'
echo "END $(date -Is)"
