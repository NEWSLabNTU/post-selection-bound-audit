"""Made-up set only: 06 and 08 pass the gate, 07 does not (prp). Second set: 06 alone passes (prr)."""
import json, os, sys, time
from pathlib import Path
for t in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[t] = '1'
HERE = Path(__file__).resolve().parent
Q = HERE.parents[3] / 'first_read_final'
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import varied41
t = time.time()
g = sys.argv[1]
p = varied41.build(HERE / ('set_' + g), g)
run = HERE / 'fake_run' / 'admin'
run.mkdir(parents=True, exist_ok=True)
f = run / 'RELEASE.json'
if not f.exists():
    f.write_text(json.dumps(dict(science=dict(tolerance=[1e-8, 1e-9], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'))), 'utf-8')
print(g, p['counts'], round(time.time() - t, 1), 's')
