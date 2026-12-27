"""One seed of the made-up set through the program's own seed_stage, by the rehearsal's direct41.one: eleven sealed records in judge/fit/out60. No seed41, no parent41."""
import os
import sys
import time
from pathlib import Path

for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[k] = '1'
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
sys.path[:0] = [str(R / 'code'), str(R / 'rehearsal')]
import direct41

here = Path(__file__).resolve().parent
t = time.time()
(here / 'out60').mkdir()
direct41.one(here / 'set60', here / 'run60', here / 'out60', 20261006, False)
print(sorted(p.name for p in (here / 'out60/20261006').iterdir()), '%.0f s' % (time.time() - t))
