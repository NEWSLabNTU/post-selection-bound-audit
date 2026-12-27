"""A made-up set of 60 windows for toy16c, made by the rehearsal's own generator; one seed. Writes below judge/fit/set60 only."""
import json
import os
import sys
import time
from pathlib import Path

for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[k] = '1'
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
sys.path[:0] = [str(R / 'code'), str(R / 'rehearsal')]
import generated41

here = Path(__file__).resolve().parent
data, run = here / 'set60', here / 'run60'
data.mkdir()
(run / 'admin').mkdir(parents=True)
t = time.time()
args = dict(root=str(data / 'set'), n=60, seeds=[20261006])
g = generated41.Generated(**args)
g.prepare('shared')
g.prepare('20261006')
print('counts', g.counts, '%.0f s' % (time.time() - t))
(data / 'generated.json').write_text(json.dumps(args))
(run / 'admin/RELEASE.json').write_text(json.dumps(dict(science=dict(cv_rule='latest_consecutive_pair', tolerance=[1e-7, 1e-10]))))
